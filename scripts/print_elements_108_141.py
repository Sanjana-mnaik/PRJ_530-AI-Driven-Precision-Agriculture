import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx')
body = d._body._body

for idx in range(108, 141):
    child = body[idx]
    tag = child.tag.split('}')[-1]
    has_dwg = 'w:drawing' in child.xml
    text = ""
    if tag == 'p':
        p = docx.text.paragraph.Paragraph(child, d)
        text = repr(p.text[:60])
    elif tag == 'tbl':
        tbl = docx.table.Table(child, d)
        text = f"TABLE {len(tbl.rows)}x{len(tbl.columns)} - {repr(tbl.cell(0, 0).text.strip().replace(chr(10), ' ')[:30])}"
    print(f"[{idx}] <{tag}> (dwg={has_dwg}): {text}")
