import docx

ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)

# Let's inspect Section 2 & 3
for s_idx in [2, 3]:
    sec = doc.sections[s_idx]
    print(f"--- Section {s_idx} ---")
    print(f"Margins (pt): Top={sec.top_margin.pt}, Bottom={sec.bottom_margin.pt}, Left={sec.left_margin.pt}, Right={sec.right_margin.pt}")
    print(f"Page width={sec.page_width.pt}, Page height={sec.page_height.pt}")
    for p in sec.header.paragraphs:
        print(f"Header P: '{p.text}' | align={p.alignment} | runs={[r.text for r in p.runs]}")
        for r in p.runs:
            print(f"   Header Run font: {r.font.name}, size={r.font.size.pt if r.font.size else None}, bold={r.font.bold}, italic={r.font.italic}")
    for p in sec.footer.paragraphs:
        print(f"Footer P: '{p.text}' | align={p.alignment} | runs={[r.text for r in p.runs]}")
        for r in p.runs:
            print(f"   Footer Run font: {r.font.name}, size={r.font.size.pt if r.font.size else None}, bold={r.font.bold}, italic={r.font.italic}")

print("\n--- Inspecting Specific Paragraph Types ---")
samples = {
    "Chapter Heading": 94,
    "Chapter Name": 95,
    "Section 1.1": 96,
    "Body Text": 97,
    "Table Caption": 109,
    "Figure Caption": 150,
}

for name, p_idx in samples.items():
    p = doc.paragraphs[p_idx]
    r0 = p.runs[0] if p.runs else None
    print(f"[{name}] (P{p_idx:03d}): '{p.text[:50]}'")
    print(f"   Align: {p.alignment}, LineSpacing: {p.paragraph_format.line_spacing}, SpaceBefore: {p.paragraph_format.space_before.pt if p.paragraph_format.space_before else None}, SpaceAfter: {p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None}")
    if r0:
        print(f"   Font: {r0.font.name}, Size: {r0.font.size.pt if r0.font.size else None}, Bold: {r0.font.bold}, Italic: {r0.font.italic}")
