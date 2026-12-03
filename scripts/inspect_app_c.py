import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_REFERENCES_APPENDIX_A_CORRECTED.docx')
body = doc._body._body

with open(r'c:\PRJ-530\scripts\dump_current_app_c.txt', 'w', encoding='utf-8') as f:
    for idx in range(235, len(body)):
        el = body[idx]
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            p = docx.text.paragraph.Paragraph(el, doc)
            f.write(f"EL[{idx}] <p> (style={p.style.name if p.style else 'None'}):\n{p.text}\n")
            drawings = el.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')
            if drawings:
                f.write(f"   [Contains {len(drawings)} drawing(s)]\n")
            f.write("\n")
        elif tag == 'tbl':
            tbl = docx.table.Table(el, doc)
            f.write(f"EL[{idx}] <tbl> rows={len(tbl.rows)} cols={len(tbl.columns)}:\n")
            for r_i, row in enumerate(tbl.rows):
                r_txt = [c.text.strip().replace('\n', ' ') for c in row.cells]
                f.write(f"  Row {r_i}: {r_txt}\n")
            f.write("\n")

print("Dumped elements 235 to end.")
