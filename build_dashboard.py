import subprocess
import sys

print("Running generate_siete_html.py...")
res = subprocess.run([sys.executable, "generate_siete_html.py"], capture_output=True, text=True)
print(res.stdout)
if res.stderr:
    print("Errors:", res.stderr)
