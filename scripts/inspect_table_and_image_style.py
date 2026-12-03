import docx

ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)

print("=== TABLE STYLING IN PART C ===")
# Tables 6 to 21 are in Part C
for t_idx in [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 21]:
    tbl = doc.tables[t_idx]
    first_row = tbl.rows[0]
    cell0 = first_row.cells[0]
    shading = cell0._tc.get_or_add_tcPr().find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}shd')
    shd_val = shading.attrib if shading is not None else "None"
    print(f"Table {t_idx} ({len(tbl.rows)}x{len(tbl.columns)}) | Header Shading: {shd_val}")
    # Inspect first cell run font
    if cell0.paragraphs[0].runs:
        r = cell0.paragraphs[0].runs[0]
        print(f"   Header font: {r.font.name}, {r.font.size.pt if r.font.size else None}pt, bold={r.bold}")
    # Inspect second row cell 0
    if len(tbl.rows) > 1 and tbl.rows[1].cells[0].paragraphs[0].runs:
        r = tbl.rows[1].cells[0].paragraphs[0].runs[0]
        print(f"   Body font: {r.font.name}, {r.font.size.pt if r.font.size else None}pt, bold={r.bold}")

print("\n=== IMAGES IN PART C ===")
for i, p in enumerate(doc.paragraphs[94:], start=94):
    for r in p.runs:
        # Check if run has drawing or blip
        blips = r._element.xpath('.//a:blip')
        if blips:
            print(f"P{i:03d} has image! Blip: {[b.attrib for b in blips]}")
            # check previous and next paragraphs
            print(f"   Caption/Text: {p.text} | Next: {doc.paragraphs[i+1].text[:60] if i+1 < len(doc.paragraphs) else ''}")
