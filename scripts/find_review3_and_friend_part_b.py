import os
import docx

print("--- SEARCHING FOR REVIEW 3 / BASELINE REPORTS ---")
for root, dirs, files in os.walk('.'):
    if '.venv' in root or '.git' in root:
        continue
    for f in files:
        fl = f.lower()
        if 'review' in fl or 'rev' in fl or 'report' in fl:
            p = os.path.join(root, f)
            print(f"{p}: {os.path.getsize(p)} bytes")

print("\n--- FRIEND'S REPORT PART B (P070 to P095) ---")
ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)
for i in range(70, 96):
    p = doc.paragraphs[i]
    st = p.style.name if p.style else ""
    print(f"P{i:03d} [{st}]: {repr(p.text[:70])}")
