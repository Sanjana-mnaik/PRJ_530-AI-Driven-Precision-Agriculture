import psutil
import os

target = os.path.abspath('FINALREPORT/PART-B_KRISHIAI_FINAL.docx').lower()
print('Target:', target)

for p in psutil.process_iter(['pid', 'name']):
    try:
        for f in p.open_files():
            if f.path.lower() == target:
                print(f"FOUND LOCKING PROCESS: PID {p.pid} ({p.name()})")
                p.terminate()
                print("Terminated process!")
    except (psutil.AccessDenied, psutil.NoSuchProcess):
        pass
