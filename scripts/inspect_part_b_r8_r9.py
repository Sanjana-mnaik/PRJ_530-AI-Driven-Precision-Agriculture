import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/PART-B.docx')
t = d.tables[0]

for r in [8, 9]:
    row = t.rows[r]
    print(f"=== ROW {r} ===")
    print("Col 0 (Chapter No):", repr(row.cells[0].text))
    print("Col 1 (Title/Sections):")
    for line in row.cells[1].text.split('\n'):
        if line.strip():
            print("   ", repr(line))
    print("Col 2 (Page No):", repr(row.cells[2].text))
