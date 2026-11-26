import urllib.request
import json
import sys
import os

def main():
    url = 'https://script.google.com/macros/s/AKfycbwCRveyuB-jwdF5y1YyzNeRfMbJH4SD4MDxbtcT28NoDnP2dMStnMIymRriCbFv6b4c/exec'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    print('Connecting to Google Apps Script...')
    with urllib.request.urlopen(req, timeout=20) as resp:
        res = json.loads(resp.read().decode('utf-8'))
        records = res.get('data', [])

    print(f'Total records received from Google Sheets: {len(records)}')

    # Normalize fields
    for r in records:
        if 'celular' not in r or not r['celular']:
            r['celular'] = r.get('celular') or r.get('Celular') or r.get('telefono') or r.get('Telefono') or r.get('tel') or ''

    # Write data.json
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print('Saved data.json successfully.')

    target_file = 'admin.html' if os.path.exists('admin.html') else 'index.html'

    # Update admin.html
    with open(target_file, 'r', encoding='utf-8') as f:
        content = f.read()

    start_marker = 'let allStudents = ['
    end_marker = '];\n        let filteredStudents = [...allStudents];'

    start_pos = content.find(start_marker)
    end_pos = content.find(end_marker)

    if start_pos != -1 and end_pos != -1:
        new_data_str = json.dumps(records, ensure_ascii=False, indent=2)
        new_content = content[:start_pos] + 'let allStudents = ' + new_data_str + ';\n        let filteredStudents = [...allStudents];' + content[end_pos + len(end_marker):]
        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'Updated {target_file} allStudents array successfully.')
    else:
        print(f'Could not find exact markers in {target_file}, start: {start_pos}, end: {end_pos}')

if __name__ == '__main__':
    main()
