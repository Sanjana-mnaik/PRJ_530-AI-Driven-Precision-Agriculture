import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

print("=== PART-B_KRISHIAI_FINAL.docx TOC ===")
d_krishi = docx.Document('c:/PRJ-530/FINALREPORT/PART-B_KRISHIAI_FINAL.docx')
t_k = d_krishi.tables[0]
for r in [6, 7, 8]:
    print(f"Row {r}: {[c.text.strip().replace(chr(10), ' ') for c in t_k.rows[r].cells]}")

print("\n=== FRIEND.docx TOC ===")
d_friend = docx.Document('c:/PRJ-530/FINALREPORT/FRIEND.docx')
t_f = d_friend.tables[0]
for r in range(len(t_f.rows)):
    txt = ' '.join([c.text.strip() for c in t_f.rows[r].cells])
    if any(k in txt.upper() for k in ['CHAPTER 2', 'CHAPTER 3', 'LITERATURE', 'GAPS']):
        print(f"Row {r}: {[c.text.strip().replace(chr(10), ' ') for c in t_f.rows[r].cells]}")
