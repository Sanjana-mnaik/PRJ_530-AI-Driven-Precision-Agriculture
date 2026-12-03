import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx')
body = doc._body._body

with open(r'c:\PRJ-530\scripts\dump_ref_app_a.txt', 'w', encoding='utf-8') as f:
    for idx in range(199, 235):
        if idx >= len(body):
            break
        el = body[idx]
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            p = docx.text.paragraph.Paragraph(el, doc)
            f.write(f"EL[{idx}] <p> (style={p.style.name}):\n{p.text}\n\n")
        elif tag == 'tbl':
            tbl = docx.table.Table(el, doc)
            f.write(f"EL[{idx}] <tbl> rows={len(tbl.rows)} cols={len(tbl.columns)}\n\n")

print("Dumped elements 199 to 234")
