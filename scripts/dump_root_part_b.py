import docx

doc = docx.Document(r'c:\PRJ-530\PART-B_KRISHIAI_FINAL.docx')

print(f'Total paragraphs: {len(doc.paragraphs)}')
print(f'Total tables: {len(doc.tables)}')

for i, p in enumerate(doc.paragraphs):
    if p.text.strip():
        print(f'P{i:2d}: {repr(p.text)}')

for ti, t in enumerate(doc.tables):
    print(f'\n=== TABLE {ti} ({len(t.rows)} rows, {len(t.columns)} cols) ===')
    for ri, r in enumerate(t.rows):
        print(f'  r{ri:2d}: {[repr(c.text) for c in r.cells]}')
