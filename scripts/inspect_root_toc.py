import docx

doc = docx.Document(r'c:\PRJ-530\PART-B_KRISHIAI_FINAL.docx')
t0 = doc.tables[0]
print(f'Root Part B TOC rows: {len(t0.rows)}')
for idx, r in enumerate(t0.rows):
    print(f'Row {idx:2d}: c0={repr(r.cells[0].text[:15])} | c1={repr(r.cells[1].text[:30])} | c2={repr(r.cells[2].text)}')
