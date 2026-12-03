import docx

ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)

print("--- SECTION INFO ---")
for idx, sec in enumerate(doc.sections):
    print(f"Section {idx}: start_type={sec.start_type}, top={sec.top_margin.pt}, bottom={sec.bottom_margin.pt}, left={sec.left_margin.pt}, right={sec.right_margin.pt}, diff_first={sec.different_first_page_header_footer}")
    header_text = [p.text for p in sec.header.paragraphs if p.text.strip()]
    footer_text = [p.text for p in sec.footer.paragraphs if p.text.strip()]
    print(f"  Header: {header_text}")
    print(f"  Footer: {footer_text}")

print("\n--- SCANNING PARAGRAPHS FOR HEADINGS / CHAPTERS ---")
for idx, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if not txt:
        continue
    style = p.style.name if p.style else "NoStyle"
    # check if heading or chapter or all caps
    if any(k in txt.upper() for k in ["CHAPTER", "PART", "CONTENTS", "ABSTRACT", "INTRODUCTION", "LITERATURE", "METHODOLOGY", "SYSTEM DESIGN", "RESULT", "CONCLUSION", "REFERENCE", "APPENDIX"]):
        print(f"P{idx:03d} [{style}]: {txt[:80]}")
