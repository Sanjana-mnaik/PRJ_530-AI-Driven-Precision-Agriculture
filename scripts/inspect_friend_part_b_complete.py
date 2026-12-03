import docx

ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)

print("--- SECTION 2 (PART B) PROPERTIES ---")
sec2 = doc.sections[2]
print(f"Start Type: {sec2.start_type}")
print(f"Margins (pt): Top={sec2.top_margin.pt}, Bottom={sec2.bottom_margin.pt}, Left={sec2.left_margin.pt}, Right={sec2.right_margin.pt}")
print(f"Page width={sec2.page_width.pt}, Page height={sec2.page_height.pt}")

print("\n--- SECTION 2 HEADER & FOOTER ---")
for p in sec2.header.paragraphs:
    print(f"Header: {repr(p.text)} | XML: {p._p.xml[:200]}")
for p in sec2.footer.paragraphs:
    print(f"Footer: {repr(p.text)} | XML: {p._p.xml[:200]}")

print("\n--- SECTION 2 PARAGRAPHS (P078 to P093) ---")
for i in range(78, 94):
    p = doc.paragraphs[i]
    st = p.style.name if p.style else ""
    r0 = p.runs[0] if p.runs else None
    font_name = r0.font.name if r0 else None
    font_size = r0.font.size.pt if r0 and r0.font.size else None
    bold = r0.bold if r0 else None
    print(f"P{i:03d} [{st}] Align:{p.alignment} LS:{p.paragraph_format.line_spacing} SA:{p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None} | Font:{font_name} {font_size}pt B:{bold} :: {repr(p.text[:70])}")

print("\n--- SECTION 2 TABLES ---")
# Let's find tables in Section 2 (Tables 2, 3, 4, 5)
for t_idx in [2, 3, 4, 5]:
    tbl = doc.tables[t_idx]
    print(f"\nTable {t_idx}: {len(tbl.rows)} rows x {len(tbl.columns)} cols")
    hdr = [c.text.strip().replace('\n', ' ') for c in tbl.rows[0].cells]
    print(f"   Header: {hdr}")
    for r_idx in range(1, min(5, len(tbl.rows))):
        row_txt = [c.text.strip().replace('\n', ' ') for c in tbl.rows[r_idx].cells]
        print(f"   Row {r_idx}: {row_txt}")
    if len(tbl.rows) > 5:
        last_row = [c.text.strip().replace('\n', ' ') for c in tbl.rows[-1].cells]
        print(f"   Last Row ({len(tbl.rows)-1}): {last_row}")
