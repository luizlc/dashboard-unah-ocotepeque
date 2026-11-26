/**
 * =====================================================================
 * CÓDIGO GOOGLE APPS SCRIPT PARA GOOGLE SHEETS - UNAH TELECENTRO OCOTEPEQUE
 * =====================================================================
 * Versión 4.5 - Ampliada con:
 * 1. Consulta general y por estudiante individual seguro.
 * 2. Actualización de datos personales y laborales (empresa, puesto, sector).
 * 3. Bitácora de Auditoría automática en la pestaña 'Bitacora_Auditoria'.
 * 4. Endpoint action=getAuditLog para consultar el historial de cambios.
 * 5. Control de apertura/cierre del portal de estudiantes.
 * 6. NUEVO: Conciliación automática de matrícula por período (action=reconcileEnrollment)
 *    - Inactiva a quienes no se matricularon este período.
 *    - Respeta al 100% el estado 'Graduado' (no se tocan).
 *    - Agrega nuevos estudiantes con estado 'Activo'.
 *    - Mantiene intactos todos los teléfonos, correos y residencias actualizados por los alumnos.
 *
 * INSTRUCCIONES DE ACTUALIZACIÓN EN GOOGLE APPS SCRIPT:
 * 1. Abre tu hoja de cálculo en Google Sheets.
 * 2. Ve a: Extensiones > Apps Script.
 * 3. Reemplaza todo el código por este archivo completo.
 * 4. Guarda (Ctrl+S).
 * 5. Clic en "Implementar" (Deploy) > "Administrar implementaciones".
 * 6. Clic en el icono de lápiz (Editar) de tu implementación activa.
 * 7. En "Versión", selecciona: "Nueva versión" (New version).
 * 8. En "Quién tiene acceso", asegúrate que esté en "Cualquier usuario" (Anyone).
 * 9. Clic en "Implementar" (Deploy).
 * =====================================================================
 */

function doGet(e) {
  try {
    var params = (e && e.parameter) ? e.parameter : {};

    // 1. Consultar estado del portal de estudiantes
    if (params.action === "getPortalStatus") {
      var props = PropertiesService.getScriptProperties();
      var activeProp = props.getProperty("portal_estudiantes_activo");
      var isActive = (activeProp === null || activeProp === "" || activeProp === "true");
      var customMsg = props.getProperty("portal_estudiantes_mensaje") || "";
      return ContentService.createTextOutput(JSON.stringify({
        status: "success",
        active: isActive,
        message: customMsg
      })).setMimeType(ContentService.MimeType.JSON);
    }

    // 2. Activar o desactivar el portal de estudiantes
    if (params.action === "setPortalStatus") {
      var props = PropertiesService.getScriptProperties();
      var newActive = (params.active === "true" || params.active === true) ? "true" : "false";
      props.setProperty("portal_estudiantes_activo", newActive);
      if (params.message !== undefined) {
        props.setProperty("portal_estudiantes_mensaje", String(params.message).trim());
      }
      return ContentService.createTextOutput(JSON.stringify({
        status: "success",
        active: newActive === "true",
        message: "Estado del portal actualizado correctamente"
      })).setMimeType(ContentService.MimeType.JSON);
    }

    // 3. Consultar Bitácora de Auditoría (Historial de actualizaciones)
    if (params.action === "getAuditLog") {
      var ss = SpreadsheetApp.getActiveSpreadsheet();
      var auditSheet = ss.getSheetByName("Bitacora_Auditoria");
      if (!auditSheet) {
        return ContentService.createTextOutput(JSON.stringify({
          status: "success",
          count: 0,
          logs: []
        })).setMimeType(ContentService.MimeType.JSON);
      }
      var aData = auditSheet.getDataRange().getValues();
      var logs = [];
      if (aData && aData.length > 1) {
        var maxRows = Math.min(aData.length - 1, 100);
        for (var i = aData.length - 1; i >= aData.length - maxRows; i--) {
          var row = aData[i];
          var dateVal = row[0];
          var dateStr = "";
          if (dateVal instanceof Date) {
            dateStr = Utilities.formatDate(dateVal, Session.getScriptTimeZone() || "GMT-6", "yyyy-MM-dd HH:mm:ss");
          } else {
            dateStr = String(dateVal || "");
          }
          logs.push({
            fecha: dateStr,
            cuenta: String(row[1] || ""),
            nombre: String(row[2] || ""),
            campo: String(row[3] || ""),
            valorAnterior: String(row[4] || ""),
            valorNuevo: String(row[5] || ""),
            origen: String(row[6] || "Portal Estudiantil")
          });
        }
      }
      return ContentService.createTextOutput(JSON.stringify({
        status: "success",
        count: logs.length,
        logs: logs
      })).setMimeType(ContentService.MimeType.JSON);
    }

    // 4. Si la petición es para ACTUALIZAR datos (vía GET con parámetros)
    if (params.action === "update" && params.cuenta) {
      return handleStudentUpdate(params);
    }

    // 5. Conciliación de matrícula del período vía GET con payload codificado
    if (params.action === "reconcileEnrollment" && params.payload) {
      try {
        var parsedPayload = JSON.parse(params.payload);
        return handleEnrollmentReconciliation(parsedPayload);
      } catch(parseErr) {
        return ContentService.createTextOutput(JSON.stringify({
          status: "error",
          message: "Error al interpretar datos de conciliación: " + parseErr.toString()
        })).setMimeType(ContentService.MimeType.JSON);
      }
    }

    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = ss.getActiveSheet();
    var data = sheet.getDataRange().getValues();
    
    if (!data || data.length < 2) {
      return ContentService.createTextOutput(JSON.stringify({ 
        status: "success", 
        total: 0, 
        data: [] 
      })).setMimeType(ContentService.MimeType.JSON);
    }
    
    // Normalizar encabezados
    var headers = data[0].map(function(h) {
      return String(h || "").trim().toLowerCase()
        .normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    });
    
    function findColIndex(possibleNames) {
      for (var i = 0; i < headers.length; i++) {
        for (var j = 0; j < possibleNames.length; j++) {
          if (headers[i] === possibleNames[j] || headers[i].indexOf(possibleNames[j]) !== -1) {
            return i;
          }
        }
      }
      return -1;
    }
    
    var idxCuenta     = findColIndex(["cuenta", "no. cuenta", "num cuenta", "n cuenta", "codigo"]);
    var idxNombre     = findColIndex(["nombre", "alumno", "estudiante", "nombre completo"]);
    var idxIngreso    = findColIndex(["ingreso", "ano ingreso", "anio ingreso", "ano de ingreso", "fecha ingreso"]);
    var idxCarrera    = findColIndex(["carrera", "programa", "oferta"]);
    var idxTrabaja    = findColIndex(["trabaja", "labora", "empleo", "condicion laboral"]);
    var idxResidencia = findColIndex(["residencia", "municipio", "lugar", "direccion", "vivienda", "procedencia"]);
    var idxEstado     = findColIndex(["estado", "situacion", "estado academico"]);
    var idxCorreo     = findColIndex(["correo", "email", "correo electronico", "correo institucional"]);
    var idxGenero     = findColIndex(["genero", "sexo"]);
    var idxGraduacion = findColIndex(["graduacion", "ano graduacion", "egreso", "anio graduacion", "fecha graduacion"]);
    var idxCelular    = findColIndex(["celular", "telefono", "movil", "whatsapp", "tel", "contacto"]);
    var idxEmpresa    = findColIndex(["empresa", "lugar de trabajo", "institucion"]);
    var idxPuesto     = findColIndex(["puesto", "cargo", "ocupacion"]);
    var idxSector     = findColIndex(["sector", "area laboral", "rubro"]);
    
    // Posiciones de respaldo
    if (idxCuenta === -1) idxCuenta = 0;
    if (idxNombre === -1) idxNombre = 1;
    if (idxIngreso === -1) idxIngreso = 2;
    if (idxCarrera === -1) idxCarrera = 3;
    if (idxTrabaja === -1) idxTrabaja = 4;
    if (idxResidencia === -1) idxResidencia = 5;
    if (idxEstado === -1) idxEstado = 6;
    if (idxCorreo === -1) idxCorreo = 7;
    if (idxGenero === -1) idxGenero = 8;
    if (idxGraduacion === -1) idxGraduacion = 9;
    if (idxCelular === -1 && headers.length > 10) idxCelular = 10;
    
    var rows = data.slice(1);

    // 6. Si se solicita UN SOLO estudiante por cuenta
    var targetCuenta = (params.action === "getStudent" || params.cuenta) ? String(params.cuenta).trim() : "";
    if (targetCuenta) {
      var props = PropertiesService.getScriptProperties();
      var activeProp = props.getProperty("portal_estudiantes_activo");
      if (activeProp === "false") {
        var closedMsg = props.getProperty("portal_estudiantes_mensaje") || 
          "El período de consulta y actualización de datos se encuentra cerrado por la administración.";
        return ContentService.createTextOutput(JSON.stringify({
          status: "portal_closed",
          message: closedMsg
        })).setMimeType(ContentService.MimeType.JSON);
      }

      for (var r = 0; r < rows.length; r++) {
        var row = rows[r];
        var cuenta = idxCuenta !== -1 && row[idxCuenta] !== undefined ? String(row[idxCuenta]).trim() : "";
        if (cuenta === targetCuenta) {
          var formatVal = function(idx) {
            if (idx === -1 || row[idx] === undefined || row[idx] === null) return "";
            return String(row[idx]).trim();
          };
          var studentObj = {
            cuenta: cuenta,
            nombre: idxNombre !== -1 && row[idxNombre] !== undefined ? String(row[idxNombre]).trim() : "",
            ingreso: formatVal(idxIngreso),
            carrera: formatVal(idxCarrera),
            trabaja: formatVal(idxTrabaja),
            residencia: formatVal(idxResidencia),
            estado: formatVal(idxEstado),
            correo: formatVal(idxCorreo),
            genero: formatVal(idxGenero),
            graduacion: formatVal(idxGraduacion),
            celular: formatVal(idxCelular),
            empresa: formatVal(idxEmpresa),
            puesto: formatVal(idxPuesto),
            sector: formatVal(idxSector)
          };
          return ContentService.createTextOutput(JSON.stringify({
            status: "success",
            student: studentObj
          })).setMimeType(ContentService.MimeType.JSON);
        }
      }
      return ContentService.createTextOutput(JSON.stringify({
        status: "not_found",
        message: "No se encontró ningún estudiante con el número de cuenta: " + targetCuenta
      })).setMimeType(ContentService.MimeType.JSON);
    }

    // 7. Petición general para el Dashboard Administrativo
    var students = [];
    for (var r = 0; r < rows.length; r++) {
      var row = rows[r];
      var cuenta = idxCuenta !== -1 && row[idxCuenta] !== undefined ? String(row[idxCuenta]).trim() : "";
      var nombre = idxNombre !== -1 && row[idxNombre] !== undefined ? String(row[idxNombre]).trim() : "";
      
      if (!cuenta && !nombre) continue;
      
      var formatVal = function(idx) {
        if (idx === -1 || row[idx] === undefined || row[idx] === null) return "";
        return String(row[idx]).trim();
      };
      
      students.push({
        cuenta: cuenta,
        nombre: nombre,
        ingreso: formatVal(idxIngreso),
        carrera: formatVal(idxCarrera),
        trabaja: formatVal(idxTrabaja),
        residencia: formatVal(idxResidencia),
        estado: formatVal(idxEstado),
        correo: formatVal(idxCorreo),
        genero: formatVal(idxGenero),
        graduacion: formatVal(idxGraduacion),
        celular: formatVal(idxCelular),
        empresa: formatVal(idxEmpresa),
        puesto: formatVal(idxPuesto),
        sector: formatVal(idxSector)
      });
    }
    
    var output = JSON.stringify({
      status: "success",
      total: students.length,
      data: students
    });
    
    return ContentService.createTextOutput(output)
      .setMimeType(ContentService.MimeType.JSON);
      
  } catch (error) {
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: error.toString()
    })).setMimeType(ContentService.MimeType.JSON);
  }
}

function doPost(e) {
  try {
    var payload = {};
    if (e && e.postData && e.postData.contents) {
      try {
        payload = JSON.parse(e.postData.contents);
      } catch (parseErr) {
        payload = e.parameter || {};
      }
    } else if (e && e.parameter) {
      payload = e.parameter;
    }
    
    // Activar o desactivar portal
    if (payload.action === "setPortalStatus") {
      var props = PropertiesService.getScriptProperties();
      var newActive = (payload.active === "true" || payload.active === true) ? "true" : "false";
      props.setProperty("portal_estudiantes_activo", newActive);
      if (payload.message !== undefined) {
        props.setProperty("portal_estudiantes_mensaje", String(payload.message).trim());
      }
      return ContentService.createTextOutput(JSON.stringify({
        status: "success",
        active: newActive === "true",
        message: "Estado del portal actualizado correctamente"
      })).setMimeType(ContentService.MimeType.JSON);
    }

    // Conciliación masiva de matrícula del período
    if (payload.action === "reconcileEnrollment") {
      return handleEnrollmentReconciliation(payload);
    }

    return handleStudentUpdate(payload);
  } catch (error) {
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: error.toString()
    })).setMimeType(ContentService.MimeType.JSON);
  }
}

/**
 * Función central para actualizar datos individuales del estudiante
 */
function handleStudentUpdate(payload) {
  var props = PropertiesService.getScriptProperties();
  var activeProp = props.getProperty("portal_estudiantes_activo");
  if (activeProp === "false") {
    var closedMsg = props.getProperty("portal_estudiantes_mensaje") || 
      "El período de actualización de datos se encuentra cerrado por la administración.";
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: closedMsg
    })).setMimeType(ContentService.MimeType.JSON);
  }

  var cuenta = String(payload.cuenta || "").trim();
  if (!cuenta) {
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: "Número de cuenta estudiantil requerido"
    })).setMimeType(ContentService.MimeType.JSON);
  }
  
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getActiveSheet();
  var data = sheet.getDataRange().getValues();
  
  if (!data || data.length < 2) {
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: "La hoja de cálculo no contiene filas de datos"
    })).setMimeType(ContentService.MimeType.JSON);
  }
  
  var headers = data[0].map(function(h) {
    return String(h || "").trim().toLowerCase()
      .normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  });
  
  function findColIndex(possibleNames) {
    for (var i = 0; i < headers.length; i++) {
      for (var j = 0; j < possibleNames.length; j++) {
        if (headers[i] === possibleNames[j] || headers[i].indexOf(possibleNames[j]) !== -1) {
          return i;
        }
      }
    }
    return -1;
  }
  
  var idxCuenta     = findColIndex(["cuenta", "no. cuenta", "num cuenta", "n cuenta", "codigo"]);
  var idxNombre     = findColIndex(["nombre", "alumno", "estudiante", "nombre completo"]);
  var idxTrabaja    = findColIndex(["trabaja", "labora", "empleo", "condicion laboral"]);
  var idxResidencia = findColIndex(["residencia", "municipio", "lugar", "direccion", "vivienda", "procedencia"]);
  var idxCorreo     = findColIndex(["correo", "email", "correo electronico", "correo institucional"]);
  var idxCelular    = findColIndex(["celular", "telefono", "movil", "whatsapp", "tel", "contacto"]);
  var idxEmpresa    = findColIndex(["empresa", "lugar de trabajo", "institucion"]);
  var idxPuesto     = findColIndex(["puesto", "cargo", "ocupacion"]);
  var idxSector     = findColIndex(["sector", "area laboral", "rubro"]);
  
  if (idxCuenta === -1) idxCuenta = 0;
  
  var lastCol = sheet.getLastColumn();
  if (payload.empresa !== undefined && idxEmpresa === -1) {
    sheet.getRange(1, lastCol + 1).setValue("Empresa");
    idxEmpresa = lastCol;
    lastCol++;
  }
  if (payload.puesto !== undefined && idxPuesto === -1) {
    sheet.getRange(1, lastCol + 1).setValue("Puesto");
    idxPuesto = lastCol;
    lastCol++;
  }
  if (payload.sector !== undefined && idxSector === -1) {
    sheet.getRange(1, lastCol + 1).setValue("Sector");
    idxSector = lastCol;
    lastCol++;
  }
  
  var targetRow = -1;
  var studentName = "";
  for (var r = 1; r < data.length; r++) {
    var rowCuenta = String(data[r][idxCuenta] || "").trim();
    if (rowCuenta === cuenta) {
      targetRow = r + 1;
      studentName = idxNombre !== -1 && data[r][idxNombre] ? String(data[r][idxNombre]).trim() : "";
      break;
    }
  }
  
  if (targetRow === -1) {
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: "No se encontró el estudiante con cuenta " + cuenta
    })).setMimeType(ContentService.MimeType.JSON);
  }
  
  var updatedFields = [];
  var auditChanges = [];
  var rowIndex0 = targetRow - 1;
  
  function applyChange(colIdx, fieldName, newVal) {
    if (colIdx === -1 || newVal === undefined) return;
    var prevVal = String(data[rowIndex0][colIdx] || "").trim();
    var strNewVal = String(newVal).trim();
    if (prevVal !== strNewVal) {
      sheet.getRange(targetRow, colIdx + 1).setValue(strNewVal);
      updatedFields.push(fieldName);
      auditChanges.push({
        campo: fieldName,
        anterior: prevVal,
        nuevo: strNewVal
      });
    }
  }

  if (payload.trabaja !== undefined && idxTrabaja !== -1) {
    var trabajaVal = String(payload.trabaja).trim().toUpperCase();
    if (trabajaVal === "SÍ") trabajaVal = "SI";
    applyChange(idxTrabaja, "trabaja", trabajaVal);
  }
  
  if (payload.residencia !== undefined && idxResidencia !== -1) {
    applyChange(idxResidencia, "residencia", payload.residencia);
  }
  
  if (payload.celular !== undefined && idxCelular !== -1) {
    applyChange(idxCelular, "celular", payload.celular);
  }
  
  if (payload.correo !== undefined && idxCorreo !== -1) {
    applyChange(idxCorreo, "correo", payload.correo);
  }

  if (payload.empresa !== undefined && idxEmpresa !== -1) {
    applyChange(idxEmpresa, "empresa", payload.empresa);
  }

  if (payload.puesto !== undefined && idxPuesto !== -1) {
    applyChange(idxPuesto, "puesto", payload.puesto);
  }

  if (payload.sector !== undefined && idxSector !== -1) {
    applyChange(idxSector, "sector", payload.sector);
  }

  if (auditChanges.length > 0) {
    try {
      var auditSheet = ss.getSheetByName("Bitacora_Auditoria");
      if (!auditSheet) {
        auditSheet = ss.insertSheet("Bitacora_Auditoria");
        auditSheet.appendRow(["Fecha/Hora", "Cuenta", "Nombre", "Campo Modificado", "Valor Anterior", "Valor Nuevo", "Origen"]);
        auditSheet.getRange(1, 1, 1, 7).setFontWeight("bold").setBackground("#001F5B").setFontColor("#FFFFFF");
      }
      var now = new Date();
      var origin = payload.origen || "Portal Estudiantil";
      for (var a = 0; a < auditChanges.length; a++) {
        var chg = auditChanges[a];
        auditSheet.appendRow([now, cuenta, studentName, chg.campo, chg.anterior, chg.nuevo, origin]);
      }
    } catch(auditErr) {
      console.warn("Error registrando auditoría: " + auditErr.toString());
    }
  }
  
  return ContentService.createTextOutput(JSON.stringify({
    status: "success",
    message: "Expediente de " + cuenta + " actualizado con éxito en Google Sheets",
    cuenta: cuenta,
    updatedFields: updatedFields
  })).setMimeType(ContentService.MimeType.JSON);
}

/**
 * Función para Conciliación Masiva de Matrícula por Período
 * - Regla 1: Quien no aparece en matrícula pasa a 'Inactivo'
 * - Regla 2: Quien esté como 'Graduado' NO se modifica bajo ninguna circunstancia
 * - Regla 3: Nuevos estudiantes se insertan como 'Activo'
 * - Regla 4: Estudiantes que continúan matriculados aseguran estado 'Activo' sin tocar sus teléfonos/correos
 */
function handleEnrollmentReconciliation(payload) {
  var enrolledList = payload.enrolledCuentas || [];
  var newStudents = payload.newStudents || [];
  var periodo = String(payload.periodo || "Período Académico").trim();

  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getActiveSheet();
  var data = sheet.getDataRange().getValues();

  if (!data || data.length < 2) {
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: "La hoja de cálculo no contiene filas de datos"
    })).setMimeType(ContentService.MimeType.JSON);
  }

  var headers = data[0].map(function(h) {
    return String(h || "").trim().toLowerCase()
      .normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  });

  function findColIndex(possibleNames) {
    for (var i = 0; i < headers.length; i++) {
      for (var j = 0; j < possibleNames.length; j++) {
        if (headers[i] === possibleNames[j] || headers[i].indexOf(possibleNames[j]) !== -1) {
          return i;
        }
      }
    }
    return -1;
  }

  var idxCuenta     = findColIndex(["cuenta", "no. cuenta", "num cuenta", "n cuenta", "codigo"]);
  var idxEstado     = findColIndex(["estado", "situacion", "estado academico"]);
  var idxNombre     = findColIndex(["nombre", "alumno", "estudiante", "nombre completo"]);
  var idxIngreso    = findColIndex(["ingreso", "ano ingreso", "anio ingreso"]);
  var idxCarrera    = findColIndex(["carrera", "programa", "oferta"]);
  var idxTrabaja    = findColIndex(["trabaja", "labora", "empleo"]);
  var idxResidencia = findColIndex(["residencia", "municipio", "lugar", "direccion", "procedencia"]);
  var idxCorreo     = findColIndex(["correo", "email"]);
  var idxGenero     = findColIndex(["genero", "sexo"]);
  var idxGraduacion = findColIndex(["graduacion", "ano graduacion", "egreso"]);
  var idxCelular    = findColIndex(["celular", "telefono", "movil", "whatsapp"]);

  if (idxCuenta === -1) idxCuenta = 0;
  if (idxEstado === -1) idxEstado = 6;

  // Mapa de cuentas matriculadas en este período
  var enrolledMap = {};
  for (var k = 0; k < enrolledList.length; k++) {
    var cClean = String(enrolledList[k]).replace(/[^0-9]/g, "");
    if (cClean) enrolledMap[cClean] = true;
  }

  var remainedActive = 0;
  var reactivatedToActive = 0;
  var changedToInactive = 0;
  var alreadyInactive = 0;
  var protectedGraduates = 0;
  var auditLogs = [];

  // Evaluar cada estudiante existente en la base de datos
  for (var r = 1; r < data.length; r++) {
    var row = data[r];
    var cuentaRaw = String(row[idxCuenta] || "").trim();
    var cuentaClean = cuentaRaw.replace(/[^0-9]/g, "");
    if (!cuentaClean) continue;

    var sNombre = idxNombre !== -1 ? String(row[idxNombre] || "").trim() : "";
    var currentEstado = idxEstado !== -1 ? String(row[idxEstado] || "").trim() : "";
    var estadoNorm = currentEstado.toLowerCase();

    // REGLA 2: Los graduados no se modifican bajo ninguna circunstancia
    if (estadoNorm === "graduado") {
      protectedGraduates++;
      continue;
    }

    var rowNum = r + 1;

    // Si aparece en el reporte de matrícula del nuevo período
    if (enrolledMap[cuentaClean]) {
      if (estadoNorm !== "activo") {
        sheet.getRange(rowNum, idxEstado + 1).setValue("Activo");
        reactivatedToActive++;
        auditLogs.push({
          cuenta: cuentaRaw,
          nombre: sNombre,
          campo: "estado",
          anterior: currentEstado,
          nuevo: "Activo"
        });
      } else {
        remainedActive++;
      }
    } else {
      // REGLA 1: No aparece en el reporte de matrícula -> pasa a Inactivo
      if (estadoNorm !== "inactivo") {
        sheet.getRange(rowNum, idxEstado + 1).setValue("Inactivo");
        changedToInactive++;
        auditLogs.push({
          cuenta: cuentaRaw,
          nombre: sNombre,
          campo: "estado",
          anterior: currentEstado,
          nuevo: "Inactivo"
        });
      } else {
        alreadyInactive++;
      }
    }
  }

  // REGLA 3: Agregar nuevos estudiantes como 'Activo'
  var newAdded = 0;
  var lastCol = sheet.getLastColumn();
  for (var n = 0; n < newStudents.length; n++) {
    var ns = newStudents[n];
    var newRow = [];
    for (var c = 0; c < lastCol; c++) newRow.push("");

    if (idxCuenta !== -1) newRow[idxCuenta] = ns.cuenta || "";
    if (idxNombre !== -1) newRow[idxNombre] = ns.nombre || "";
    if (idxIngreso !== -1) newRow[idxIngreso] = ns.ingreso || "";
    if (idxCarrera !== -1) newRow[idxCarrera] = ns.carrera || "";
    if (idxTrabaja !== -1) newRow[idxTrabaja] = ns.trabaja || "NO";
    if (idxResidencia !== -1) newRow[idxResidencia] = ns.residencia || "Ocotepeque";
    if (idxEstado !== -1) newRow[idxEstado] = "Activo"; // Siempre Activo
    if (idxCorreo !== -1) newRow[idxCorreo] = ns.correo || "";
    if (idxGenero !== -1) newRow[idxGenero] = ns.genero || "";
    if (idxGraduacion !== -1) newRow[idxGraduacion] = ns.graduacion || "";
    if (idxCelular !== -1) newRow[idxCelular] = ns.celular || "";

    sheet.appendRow(newRow);
    newAdded++;
    auditLogs.push({
      cuenta: ns.cuenta || "",
      nombre: ns.nombre || "",
      campo: "nuevo_ingreso",
      anterior: "(sin registro previo)",
      nuevo: "Activo"
    });
  }

  // Registrar resumen en Bitacora_Auditoria
  try {
    var auditSheet = ss.getSheetByName("Bitacora_Auditoria");
    if (!auditSheet) {
      auditSheet = ss.insertSheet("Bitacora_Auditoria");
      auditSheet.appendRow(["Fecha/Hora", "Cuenta", "Nombre", "Campo Modificado", "Valor Anterior", "Valor Nuevo", "Origen"]);
      auditSheet.getRange(1, 1, 1, 7).setFontWeight("bold").setBackground("#001F5B").setFontColor("#FFFFFF");
    }
    var now = new Date();
    auditSheet.appendRow([
      now, 
      "SISTEMA", 
      "Conciliación " + periodo, 
      "Censo de Matrícula", 
      "-", 
      "Activos: " + (remainedActive + reactivatedToActive) + " | Inactivos: " + (changedToInactive + alreadyInactive) + " | Nuevos: " + newAdded + " | Graduados: " + protectedGraduates,
      "Matrícula " + periodo
    ]);
  } catch(e) {
    console.warn("Error en bitácora de conciliación: " + e.toString());
  }

  return ContentService.createTextOutput(JSON.stringify({
    status: "success",
    message: "Conciliación de matrícula del período " + periodo + " procesada con éxito en Google Sheets",
    periodo: periodo,
    stats: {
      totalActive: remainedActive + reactivatedToActive,
      remainedActive: remainedActive,
      reactivatedToActive: reactivatedToActive,
      totalInactive: changedToInactive + alreadyInactive,
      changedToInactive: changedToInactive,
      alreadyInactive: alreadyInactive,
      protectedGraduates: protectedGraduates,
      newAdded: newAdded,
      totalChanges: auditLogs.length
    }
  })).setMimeType(ContentService.MimeType.JSON);
}
