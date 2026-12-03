import docx
doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx')
t0 = doc.tables[0]
for idx, row in enumerate(t0.rows):
    cells = [c.text.strip().replace('\n', ' -- ') for c in row.cells]
    print(f'T0 Row {idx}: {cells}')
