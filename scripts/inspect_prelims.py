import docx

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

print("=== PART-B_VERIFICATION_REPORT.txt (first 50 lines) ===")
with open('FINALREPORT/PART-B_VERIFICATION_REPORT.txt', 'r', encoding='utf-8', errors='ignore') as f:
    for _ in range(50):
        line = f.readline()
        if not line: break
        print(line.rstrip())

print("\n=== Combined_Project_Report_Part_A_B_C (1).docx: P000 - P095 ===")
doc = docx.Document('FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx')
for i in range(95):
    txt = doc.paragraphs[i].text.strip()
    if txt:
        print(f"P{i:03d} [{doc.paragraphs[i].style.name}]: {safe(txt[:90])}")
