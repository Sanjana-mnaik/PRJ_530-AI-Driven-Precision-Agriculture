import psutil
import os

found = False
for proc in psutil.process_iter(['pid', 'name']):
    try:
        # Check WINWORD specifically
        if 'word' in proc.info['name'].lower():
            print(f"Killing Word process: PID {proc.info['pid']} ({proc.info['name']})")
            proc.kill()
            found = True
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

if not found:
    print("No Word process found. Checking open files...")
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            for f in proc.open_files():
                if 'PART-C_KRISHIAI_FINAL.docx' in f.path:
                    print(f"Killing process holding file: PID {proc.info['pid']} ({proc.info['name']})")
                    proc.kill()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

print("Done. Testing file write...")
try:
    with open('FINALREPORT/PART-C_KRISHIAI_FINAL.docx', 'a') as f:
        print("Success! File is writable.")
except Exception as e:
    print("Still locked:", e)
