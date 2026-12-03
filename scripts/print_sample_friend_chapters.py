import docx

doc = docx.Document('FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx')

print("=== CHAPTER 1 IN FRIEND'S REPORT ===")
for i in range(94, 112):
    p = doc.paragraphs[i]
    print(f"P{i:03d} [{p.style.name if p.style else ''}]: {p.text}")

print("\n=== CHAPTER 5 IN FRIEND'S REPORT ===")
for i in range(163, 177):
    p = doc.paragraphs[i]
    print(f"P{i:03d} [{p.style.name if p.style else ''}]: {p.text}")
