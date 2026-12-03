import docx

doc = docx.Document('FINALREPORT/PART-B.docx')
print("=== PAGINATION MARKERS IN PART-B.docx ===")
for i, p in enumerate(doc.paragraphs):
    xml = p._element.xml
    breaks = []
    if 'w:type="page"' in xml:
        breaks.append('PAGE BREAK (w:br type=page)')
    if 'lastRenderedPageBreak' in xml:
        breaks.append('LAST RENDERED PAGE BREAK')
    if p.paragraph_format.page_break_before:
        breaks.append('page_break_before=True')
    if breaks:
        print(f"P{i:02d} ({repr(p.text[:40])}): {', '.join(breaks)}")

for t_idx, tbl in enumerate(doc.tables):
    for r_idx, row in enumerate(tbl.rows):
        r_xml = row._tr.xml
        breaks = []
        if 'w:type="page"' in r_xml:
            breaks.append('PAGE BREAK in row')
        if 'lastRenderedPageBreak' in r_xml:
            breaks.append('LAST RENDERED PAGE BREAK in row')
        if breaks:
            print(f"Table {t_idx} Row {r_idx}: {', '.join(breaks)}")
