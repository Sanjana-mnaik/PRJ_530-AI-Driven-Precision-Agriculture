import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx')
body = doc._body._body

with open(r'c:\PRJ-530\scripts\dump_ch8_ch9.txt', 'w', encoding='utf-8') as f:
    for i in range(137, 180):
        if i >= len(body):
            break
        el = body[i]
        tag = el.tag.split('}')[-1]
        text = ''.join(el.itertext()).strip()
        f.write(f"[{i}] <{tag}>: {text[:120]}\n")
        # Check if table
        if tag == 'tbl':
            tbl = docx.table.Table(el, doc)
            f.write(f"    Table rows={len(tbl.rows)}, cols={len(tbl.columns)}\n")
            if len(tbl.rows) > 0:
                header = [c.text.strip().replace('\n', ' ') for c in tbl.rows[0].cells]
                f.write(f"    Header: {header}\n")
        # Check if drawing/images
        drawings = el.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')
        if drawings:
            f.write(f"    Contains {len(drawings)} drawing(s)\n")

print("Dumped 137 to 179 to c:\\PRJ-530\\scripts\\dump_ch8_ch9.txt")
