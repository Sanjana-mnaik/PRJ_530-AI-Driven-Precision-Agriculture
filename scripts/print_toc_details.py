import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

print("--- PART-B.docx (Original Faculty Template) ---")
d1 = docx.Document('c:/PRJ-530/FINALREPORT/PART-B.docx')
t1 = d1.tables[0]
for r in range(len(t1.rows)):
    txt = " | ".join([c.text.strip().replace('\n', ' // ') for c in t1.rows[r].cells])
    if any(k in txt.upper() for k in ['4.', '5.', 'CHAPTER 4', 'CHAPTER 5', 'PROPOSED METHODOLOGY', 'OBJECTIVE']):
        print(f"Row {r:02d}: {txt}")

print("\n--- PART-B_KRISHIAI_FINAL.docx ---")
d2 = docx.Document('c:/PRJ-530/FINALREPORT/PART-B_KRISHIAI_FINAL.docx')
t2 = d2.tables[0]
for r in range(len(t2.rows)):
    txt = " | ".join([c.text.strip().replace('\n', ' // ') for c in t2.rows[r].cells])
    if any(k in txt.upper() for k in ['4.', '5.', 'CHAPTER 4', 'CHAPTER 5', 'PROPOSED METHODOLOGY', 'OBJECTIVE']):
        print(f"Row {r:02d}: {txt}")
