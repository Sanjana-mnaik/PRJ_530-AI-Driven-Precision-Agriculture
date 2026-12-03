import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx')
body = doc._body._body

with open(r'c:\PRJ-530\scripts\full_dump_ch8_ch9_conclusion.txt', 'w', encoding='utf-8') as f:
    for idx in range(137, 179):
        el = body[idx]
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            p = docx.text.paragraph.Paragraph(el, doc)
            f.write(f"--- EL[{idx}] Paragraph (style={p.style.name if p.style else 'None'}): ---\n{p.text}\n\n")
        elif tag == 'tbl':
            tbl = docx.table.Table(el, doc)
            f.write(f"--- EL[{idx}] Table (rows={len(tbl.rows)}, cols={len(tbl.columns)}): ---\n")
            for r_i, row in enumerate(tbl.rows):
                row_txt = [c.text.strip().replace('\n', ' ') for c in row.cells]
                f.write(f"  Row {r_i}: {row_txt}\n")
            f.write("\n")

print("Dumped complete text and tables.")
