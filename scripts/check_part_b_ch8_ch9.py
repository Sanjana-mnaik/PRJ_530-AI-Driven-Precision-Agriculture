import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

print("--- PART-B.docx ---")
d1 = docx.Document('c:/PRJ-530/FINALREPORT/PART-B.docx')
t1 = d1.tables[0]
for r in [12, 13, 14]:
    print(f"Row {r}: {[c.text.strip().replace(chr(10), ' // ') for c in t1.rows[r].cells]}")

print("\n--- PART-B_KRISHIAI_FINAL.docx ---")
d2 = docx.Document('c:/PRJ-530/FINALREPORT/PART-B_KRISHIAI_FINAL.docx')
t2 = d2.tables[0]
for r in range(len(t2.rows)):
    txt = ' '.join([c.text.strip() for c in t2.rows[r].cells])
    if any(k in txt.upper() for k in ['OUTCOMES', 'RESULTS', 'CONCLUSION', 'CHAPTER 8', 'CHAPTER 9', 'CHAPTER 7']):
        print(f"Row {r:02d}: {[c.text.strip().replace(chr(10), ' // ') for c in t2.rows[r].cells]}")
