import docx

doc_b = docx.Document(r'c:\PRJ-530\FINALREPORT\PART-B_KRISHIAI_FINAL.docx')
t0 = doc_b.tables[0]
print(f'TOC Rows: {len(t0.rows)}')
for idx, r in enumerate(t0.rows):
    row_text = [repr(c.text) for c in r.cells]
    print(f'Row {idx:2d}: {row_text}')
