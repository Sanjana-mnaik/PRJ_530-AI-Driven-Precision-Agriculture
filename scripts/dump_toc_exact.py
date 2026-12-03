import docx

doc = docx.Document('FINALREPORT/PART-B.docx')
t = doc.tables[0]
for r_idx, row in enumerate(t.rows):
    c0 = row.cells[0].text.strip()
    c1 = row.cells[1].text.strip()
    c2 = row.cells[2].text.strip()
    print(f"=== ROW {r_idx} ===")
    print(f"Col 0 (Chapter No): {repr(c0)}")
    print(f"Col 1 (Title):\n{c1}")
    print(f"Col 2 (Page No):\n{c2}")
