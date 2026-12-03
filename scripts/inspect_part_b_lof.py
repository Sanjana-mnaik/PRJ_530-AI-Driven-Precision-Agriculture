import docx

for path in [
    r'c:\PRJ-530\FINALREPORT\PART-B.docx',
    r'c:\PRJ-530\FINALREPORT\PART-B_KRISHIAI_FINAL.docx',
    r'c:\PRJ-530\PART-B_KRISHIAI_FINAL.docx',
    r'c:\PRJ-530\report\PART-B.docx'
]:
    doc = docx.Document(path)
    print(f"=== {path} ===")
    print(f"Paragraphs: {len(doc.paragraphs)}, Tables: {len(doc.tables)}")
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if 'LIST OF' in txt.upper() or 'FIGURE' in txt.upper():
            print(f"  P{i}: {txt[:80]}")
    for i, tbl in enumerate(doc.tables):
        h = [c.text.strip().replace('\n', ' ') for c in tbl.rows[0].cells] if tbl.rows else []
        print(f"  Table {i}: rows={len(tbl.rows)} cols={len(tbl.columns)} header={h}")
