import docx

doc = docx.Document('c:/PRJ-530/FINALREPORT/PART-B.docx')
t = doc.tables[0]
for r_idx, row in enumerate(t.rows):
    cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
    print(f"Row {r_idx:02d}: {cells}")
