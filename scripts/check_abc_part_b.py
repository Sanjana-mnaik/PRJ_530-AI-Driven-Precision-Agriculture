import docx

doc = docx.Document(r'FINALREPORT\ABC\PART-B.docx')
print(f'Paragraphs: {len(doc.paragraphs)}, Tables: {len(doc.tables)}')
for i, p in enumerate(doc.paragraphs[:10]):
    print(f'p{i}: {p.text[:80]}')

for i, t in enumerate(doc.tables):
    print(f'Table {i}: rows={len(t.rows)}, cols={len(t.columns)}')
    for r_idx in range(min(3, len(t.rows))):
        print(f'  r{r_idx}: {[c.text.replace(chr(10), " ")[:40] for c in t.rows[r_idx].cells]}')
