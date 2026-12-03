import docx
from docx.oxml.ns import qn

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

doc = docx.Document('FINALREPORT/PART-B.docx')
print("=== PART-B.docx DETAILED INSPECTION ===")
print("Paragraphs count:", len(doc.paragraphs))
print("Tables count:", len(doc.tables))
print("Sections count:", len(doc.sections))

for i, p in enumerate(doc.paragraphs):
    xml = p._element.xml
    txt = p.text
    align = p.alignment
    style = p.style.name
    sb = p.paragraph_format.space_before.pt if p.paragraph_format.space_before else None
    sa = p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None
    ls = p.paragraph_format.line_spacing
    runs_d = []
    for r in p.runs:
        font = r.font.name
        sz = r.font.size.pt if r.font.size else None
        b = r.bold
        it = r.italic
        col = r.font.color.rgb if r.font.color else None
        runs_d.append(f"{repr(r.text)} (font={font}, sz={sz}, b={b}, i={it}, col={col})")
    print(f"\n--- P{i:02d} | Style: {style} | Align: {align} | sb: {sb} | sa: {sa} | ls: {ls} ---")
    if runs_d:
        for rd in runs_d:
            print(f"   Run: {safe(rd)}")
    else:
        print("   (No runs)")

print("\n" + "="*80)
print("TABLES IN PART-B.docx")
print("="*80)
for t_idx, tbl in enumerate(doc.tables):
    print(f"\n>>> TABLE {t_idx} (rows={len(tbl.rows)}, cols={len(tbl.columns)}) <<<")
    # check table alignment, borders, widths
    tblPr = tbl._element.xpath('w:tblPr')
    if tblPr:
        print("tblPr XML snippet:", safe(tblPr[0].xml[:300]))
    for r_idx, row in enumerate(tbl.rows):
        cells = [c.text.strip().replace('\n', ' [LF] ') for c in row.cells]
        print(f"Row {r_idx:02d} ({len(row.cells)} cells): {safe(' || '.join(cells))}")
