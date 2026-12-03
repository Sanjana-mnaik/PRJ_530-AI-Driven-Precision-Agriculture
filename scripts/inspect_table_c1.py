import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
t = doc.tables[15]
print(f'Table 15 rows: {len(t.rows)}, cols: {len(t.columns)}')
for r in t.rows:
    cells = [c.text.strip().replace('\n', ' ') for c in r.cells]
    print(' | '.join(cells[:3]))

for i in range(195, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    if 'Table C.1' in p.text or 'Appendix C' in p.text or 'Table' in p.text:
        print(f'P{i}: {p.text}')
