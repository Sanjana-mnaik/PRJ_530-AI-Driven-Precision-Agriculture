import docx

ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)

print("=== FRIEND'S REPORT: CHAPTER & SECTION OUTLINE (PART C) ===")
in_part_c = False
current_chapter = None

for idx in range(78, len(doc.paragraphs)):
    p = doc.paragraphs[idx]
    txt = p.text.strip()
    if not txt:
        continue
    
    # Identify headings
    if txt.startswith("CHAPTER") or txt.startswith("APPENDIX") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK"]:
        print(f"\n[MAIN HEADING] P{idx:03d}: {txt}")
        if idx >= 94:
            in_part_c = True
    elif in_part_c:
        # Check if it looks like a section heading: e.g. "1.1 ...", "1.2 ...", "Table ...", "Figure ..."
        if any(txt.startswith(f"{i}.") for i in range(1, 15)) or any(txt.startswith(f"Figure {c}") or txt.startswith(f"Table {c}") for c in "123456789ABC"):
            print(f"   P{idx:03d}: {txt}")
        elif len(txt) < 60 and p.runs and p.runs[0].bold:
            print(f"   [BOLD SUB] P{idx:03d}: {txt}")

print("\n=== TABLES IN PART C ===")
# Tables in docx are in doc.tables. Let's see which tables are in Part C
# We can find table positions relative to paragraphs by inspecting the document body XML elements
body_elements = doc._element.body
t_idx = 0
p_idx = 0
for elem in body_elements:
    tag = elem.tag.split('}')[-1]
    if tag == 'p':
        p_idx += 1
    elif tag == 'tbl':
        # print table index, rows x cols, and preceding paragraph
        pre_p = doc.paragraphs[p_idx - 1].text.strip() if p_idx > 0 else "None"
        tbl = doc.tables[t_idx]
        first_cell = tbl.rows[0].cells[0].text.strip().replace('\n', ' ') if tbl.rows else ""
        print(f"Table {t_idx} (after P{p_idx-1:03d}: '{pre_p[:40]}'): {len(tbl.rows)}x{len(tbl.columns)} | Header: '{first_cell[:40]}'")
        t_idx += 1
