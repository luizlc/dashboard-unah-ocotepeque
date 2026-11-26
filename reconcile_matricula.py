#!/usr/bin/env python3
"""
=============================================================================
CONCILIACIÓN AUTOMÁTICA DE MATRÍCULA TRIMESTRAL - UNAH TELECENTRO OCOTEPEQUE
=============================================================================
Este script procesa el archivo de matrícula que envía Registro cada período
y aplica las 4 reglas institucionales directamente en Google Sheets:

1. Estudiantes que NO aparecen en matrícula -> Cambian a 'Inactivo'.
2. Estudiantes con estado 'Graduado' -> NO se tocan (protección absoluta).
3. Nuevos estudiantes que aparecen en matrícula -> Se agregan con estado 'Activo'.
4. Estudiantes que continúan matriculados -> Mantienen/aseguran estado 'Activo'.
5. PROTECCIÓN DE DATOS: Números de celular/WhatsApp, correos y residencias
   actualizados por los alumnos en el portal NO se tocan ni sobreescriben.

Uso:
    python reconcile_matricula.py "Reporte_Matricula_I_PAC_2026.xlsx"
    python reconcile_matricula.py "Matricula.csv" --periodo "II PAC 2026" --apply
"""

import os
import sys
import json
import csv
import zipfile
import xml.etree.ElementTree as ET
import urllib.request
import urllib.parse
import argparse

APPS_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbwCRveyuB-jwdF5y1YyzNeRfMbJH4SD4MDxbtcT28NoDnP2dMStnMIymRriCbFv6b4c/exec"

def normalize_text(text):
    if not text:
        return ""
    import unicodedata
    s = unicodedata.normalize('NFD', str(text).strip().lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')

def clean_digits(text):
    if not text:
        return ""
    return ''.join(c for c in str(text) if c.isdigit())

def read_xlsx_native(filepath):
    """Lector nativo de archivos XLSX basado en zipfile y XML (sin librerías externas)"""
    rows = []
    with zipfile.ZipFile(filepath, 'r') as z:
        # 1. Leer shared strings
        shared_strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            tree = ET.fromstring(z.read('xl/sharedStrings.xml'))
            ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            for si in tree.findall('.//ns:si', ns):
                text_parts = [t.text for t in si.findall('.//ns:t', ns) if t.text]
                shared_strings.append(''.join(text_parts))

        # 2. Leer hoja 1
        sheet_xml = None
        for name in z.namelist():
            if name.startswith('xl/worksheets/sheet1') and name.endswith('.xml'):
                sheet_xml = z.read(name)
                break
        if not sheet_xml:
            sheet_xml = z.read('xl/worksheets/sheet1.xml')

        sheet_tree = ET.fromstring(sheet_xml)
        ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

        for row_el in sheet_tree.findall('.//ns:row', ns):
            current_row = []
            for c_el in row_el.findall('ns:c', ns):
                cell_type = c_el.get('t')
                v_el = c_el.find('ns:v', ns)
                val = ""
                if v_el is not None and v_el.text:
                    raw_val = v_el.text
                    if cell_type == 's':
                        idx = int(raw_val)
                        val = shared_strings[idx] if idx < len(shared_strings) else raw_val
                    else:
                        val = raw_val
                elif cell_type == 'inlineStr':
                    t_el = c_el.find('.//ns:t', ns)
                    if t_el is not None and t_el.text:
                        val = t_el.text
                current_row.append(val.strip())
            if any(current_row):
                rows.append(current_row)
    return rows

def read_csv_native(filepath):
    rows = []
    # Detectar delimitador
    for enc in ['utf-8', 'latin-1', 'cp1252']:
        try:
            with open(filepath, 'r', encoding=enc) as f:
                sample = f.read(4096)
                dialect = csv.Sniffer().sniff(sample, delimiters=',;\t|')
                f.seek(0)
                reader = csv.reader(f, dialect)
                for r in reader:
                    rows.append([c.strip() for c in r])
            break
        except Exception:
            continue
    return rows

def load_matricula_file(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    if ext in ['.xlsx', '.xlsm']:
        return read_xlsx_native(filepath)
    elif ext in ['.csv', '.tsv', '.txt']:
        return read_csv_native(filepath)
    else:
        raise ValueError(f"Formato no soportado: {ext}. Utiliza .xlsx o .csv")

def find_column(headers, possible_names):
    for i, h in enumerate(headers):
        clean_h = normalize_text(h)
        for name in possible_names:
            if clean_h == name or name in clean_h:
                return i
    return -1

def fetch_current_google_sheets_data():
    print("📡 Consultando base de datos en tiempo real de Google Sheets...")
    req = urllib.request.Request(APPS_SCRIPT_URL, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        return data.get('data', [])

def main():
    parser = argparse.ArgumentParser(description="Conciliación de Matrícula Trimestral UNAH")
    parser.add_argument("archivo", help="Ruta del archivo de matrícula (.xlsx o .csv)")
    parser.add_argument("--periodo", default="Período Académico 2026", help="Nombre del período (ej. I PAC 2026)")
    parser.add_argument("--apply", action="store_true", help="Aplica los cambios directamente sin pedir confirmación")
    args = parser.parse_args()

    if not os.path.exists(args.archivo):
        print(f"❌ Error: El archivo '{args.archivo}' no existe.")
        sys.exit(1)

    print(f"\n📂 Leyendo archivo de matrícula: {os.path.basename(args.archivo)}...")
    rows = load_matricula_file(args.archivo)
    if not rows or len(rows) < 2:
        print("❌ Error: El archivo está vacío o no contiene suficientes filas.")
        sys.exit(1)

    headers = rows[0]
    idx_cuenta = find_column(headers, ['cuenta', 'no. cuenta', 'num cuenta', 'codigo'])
    idx_nombre = find_column(headers, ['nombre', 'alumno', 'estudiante'])
    idx_carrera = find_column(headers, ['carrera', 'programa'])
    idx_ingreso = find_column(headers, ['ingreso', 'ano ingreso', 'anio ingreso'])
    idx_residencia = find_column(headers, ['residencia', 'municipio', 'lugar', 'procedencia'])
    idx_genero = find_column(headers, ['genero', 'sexo'])

    if idx_cuenta == -1:
        print("❌ No se encontró la columna de 'Número de Cuenta' en el archivo.")
        print("Encabezados encontrados:", headers)
        sys.exit(1)

    # Extraer estudiantes del archivo de matrícula
    enrolled_map = {}
    enrolled_students = []
    for r in rows[1:]:
        if len(r) <= idx_cuenta:
            continue
        c_raw = r[idx_cuenta]
        c_clean = clean_digits(c_raw)
        if not c_clean:
            continue
        s_obj = {
            'cuenta': c_clean,
            'nombre': r[idx_nombre] if idx_nombre != -1 and idx_nombre < len(r) else "",
            'carrera': r[idx_carrera] if idx_carrera != -1 and idx_carrera < len(r) else "Pedagogía",
            'ingreso': r[idx_ingreso] if idx_ingreso != -1 and idx_ingreso < len(r) else "",
            'residencia': r[idx_residencia] if idx_residencia != -1 and idx_residencia < len(r) else "Ocotepeque",
            'genero': r[idx_genero] if idx_genero != -1 and idx_genero < len(r) else "",
            'estado': 'Activo'
        }
        enrolled_map[c_clean] = s_obj
        enrolled_students.append(s_obj)

    print(f"✅ Se leyeron {len(enrolled_students)} registros de matrícula válidos.")

    # Consultar base de Google Sheets
    current_students = fetch_current_google_sheets_data()
    print(f"✅ Base actual en Google Sheets: {len(current_students)} estudiantes registrados.")

    current_dict = {}
    for s in current_students:
        c_clean = clean_digits(s.get('cuenta', ''))
        if c_clean:
            current_dict[c_clean] = s

    # Análisis bajo las 4 Reglas Institucionales
    continuan_activos = []
    reactivados = []
    pasan_a_inactivos = []
    ya_inactivos = []
    graduados_protegidos = []
    nuevos_ingresos = []

    # 1. Evaluar estudiantes existentes en la base
    for c_clean, s in current_dict.items():
        st_clean = str(s.get('estado', '')).strip().lower()

        # REGLA 2: Graduados protegidos (no se tocan jamás)
        if st_clean == 'graduado':
            graduados_protegidos.append(s)
            continue

        if c_clean in enrolled_map:
            # Estudiante matriculado en este período
            if st_clean == 'activo':
                continuan_activos.append(s)
            else:
                reactivados.append(s)
        else:
            # REGLA 1: No aparece en matrícula -> Inactivo
            if st_clean != 'inactivo':
                pasan_a_inactivos.append(s)
            else:
                ya_inactivos.append(s)

    # 2. Evaluar nuevos estudiantes en la matrícula
    for c_clean, s in enrolled_map.items():
        if c_clean not in current_dict:
            nuevos_ingresos.append(s)

    total_activos = len(continuan_activos) + len(reactivados) + len(nuevos_ingresos)

    # 3. Presentar resumen formal
    print("\n" + "=" * 74)
    print("   INFORME PREVIO DE CONCILIACIÓN DE MATRÍCULA - UNAH TELECENTRO OCOTEPEQUE")
    print("=" * 74)
    print(f"📌 Período académico:               {args.periodo}")
    print(f"📋 Total alumnos en matrícula nueva: {len(enrolled_students)}")
    print(f"🏢 Total alumnos en base general:    {len(current_students)}")
    print("-" * 74)
    print("DESGLOSE DE ACCIONES APLICABLES:")
    print(f"  🟢 Continúan Activos:              {len(continuan_activos)}")
    if reactivados:
        print(f"  🔄 Reactivados a Activos:          {len(reactivados)} (Estaban inactivos y regresaron)")
    print(f"  🟡 Nuevos Ingresos a insertar:     {len(nuevos_ingresos)} (Estado inicial: Activo)")
    print(f"  🔴 No matriculados este período:   {len(pasan_a_inactivos)} (Cambiarán de Activo a INACTIVO)")
    print(f"  ⚪ Permanecen Inactivos:           {len(ya_inactivos)}")
    print(f"  🎓 Graduados protegidos:           {len(graduados_protegidos)} (NO se modifican)")
    print("-" * 74)
    print(f"📊 RESULTADO FINAL ESPERADO:        {total_activos} Activos | {len(pasan_a_inactivos) + len(ya_inactivos)} Inactivos | {len(graduados_protegidos)} Graduados")
    print("-" * 74)
    print("🛡️  GARANTÍA DE SEGURIDAD Y PRIVACIDAD:")
    print("   ¡Los números de celular/WhatsApp, correos, residencias y datos laborales")
    print("   actualizados por los estudiantes en el portal NO serán modificados!")
    print("=" * 74 + "\n")

    if not args.apply:
        confirm = input("¿Deseas enviar y aplicar esta conciliación en Google Sheets? (s/n): ").strip().lower()
        if confirm not in ['s', 'si', 'y', 'yes']:
            print("⛔ Operación cancelada por el usuario. No se realizó ningún cambio.")
            return

    # Enviar payload a Google Apps Script
    payload = {
        'action': 'reconcileEnrollment',
        'periodo': args.periodo,
        'enrolledCuentas': list(enrolled_map.keys()),
        'newStudents': nuevos_ingresos
    }

    print("🚀 Enviando conciliación a Google Sheets en la nube...")
    req_post = urllib.request.Request(
        APPS_SCRIPT_URL,
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0'}
    )

    try:
        with urllib.request.urlopen(req_post, timeout=60) as resp:
            result = json.loads(resp.read().decode('utf-8'))
            if result.get('status') == 'success':
                print("🎉 ¡Google Sheets actualizado con éxito!")
                print(f"   Mensaje del servidor: {result.get('message')}")
            else:
                print(f"⚠️ Aviso del servidor: {result.get('message')}")
    except Exception as e:
        print(f"❌ Error comunicando con Google Apps Script: {e}")
        sys.exit(1)

    # Sincronizar datos locales en data.json y admin.html
    print("🔄 Sincronizando datos con el Dashboard local...")
    sync_script = os.path.join(os.path.dirname(__file__), "sync_data.py")
    if os.path.exists(sync_script):
        os.system(f'python "{sync_script}"')

    print("\n✅ Proceso de conciliación de matrícula concluido exitosamente.")
    print("👉 Puedes desplegar a producción con: netlify deploy --prod --dir=.\n")

if __name__ == '__main__':
    main()
