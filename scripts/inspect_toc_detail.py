import docx

doc = docx.Document(r'FINALREPORT\PART-B_KRISHIAI_FINAL.docx')
t0 = doc.tables[0]

for idx, r in enumerate(t0.rows):
    c0 = r.cells[0].text.strip()
    c1 = r.cells[1].text.strip()
    c2 = r.cells[2].text.strip()
    print(f'Row {idx:2d} | Col0: {repr(c0):15s} | Col1: {repr(c1[:40]):45s} | Col2: {repr(c2)}')
    # Also inspect paragraphs in cell 2
    cell2 = r.cells[2]
    print(f'         Col2 paras count: {len(cell2.paragraphs)}')
    for pi, p in enumerate(cell2.paragraphs):
        print(f'           p{pi}: text={repr(p.text)}, runs={[repr(rn.text) for rn in p.runs]}')
