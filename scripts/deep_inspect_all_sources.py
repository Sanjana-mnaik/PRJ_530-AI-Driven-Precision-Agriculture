import docx
import os
import sys

def safe_str(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

def inspect_docx(filepath):
    print("=" * 80)
    print(f"FILE: {filepath}")
    print("=" * 80)
    if not os.path.exists(filepath):
        print(f"DOES NOT EXIST: {filepath}")
        return

    doc = docx.Document(filepath)
    print(f"Total Paragraphs: {len(doc.paragraphs)}")
    print(f"Total Tables: {len(doc.tables)}")
    print(f"Total Sections: {len(doc.sections)}")

    # Sections & Margins
    for s_idx, sec in enumerate(doc.sections):
        print(f"\nSection {s_idx}:")
        print(f"  Page Width: {sec.page_width.inches:.2f} in, Height: {sec.page_height.inches:.2f} in, Orientation: {sec.orientation}")
        print(f"  Margins: Top={sec.top_margin.inches:.2f}\", Bottom={sec.bottom_margin.inches:.2f}\", Left={sec.left_margin.inches:.2f}\", Right={sec.right_margin.inches:.2f}\"")
        print(f"  Header distance={sec.header_distance.inches:.2f}\", Footer distance={sec.footer_distance.inches:.2f}\"")
        header_text = " ".join([p.text.strip() for p in sec.header.paragraphs if p.text.strip()])
        footer_text = " ".join([p.text.strip() for p in sec.footer.paragraphs if p.text.strip()])
        print(f"  Header text: {safe_str(repr(header_text))}")
        print(f"  Footer text: {safe_str(repr(footer_text))}")

    print("\n--- ALL PARAGRAPHS ---")
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        runs_info = []
        for r in p.runs[:3]:
            font_name = r.font.name or "inherited"
            font_size = f"{r.font.size.pt}pt" if r.font.size else "inherited"
            runs_info.append(f"{font_name}/{font_size}/b={r.bold}/i={r.italic}")
        runs_str = ", ".join(runs_info)
        p_fmt = f"align={p.alignment}/sb={p.paragraph_format.space_before}/sa={p.paragraph_format.space_after}/ls={p.paragraph_format.line_spacing}"
        if txt:
            print(f"P{i:03d} [{p.style.name} | {runs_str} | {p_fmt}]: {safe_str(txt[:100])}")
        else:
            print(f"P{i:03d} [EMPTY | {p.style.name}]")

    print("\n--- ALL TABLES ---")
    for t_idx, tbl in enumerate(doc.tables):
        print(f"\nTable {t_idx}: {len(tbl.rows)} rows x {len(tbl.columns)} cols")
        for r_idx, row in enumerate(tbl.rows[:5]):
            cells = [safe_str(c.text.strip().replace('\n', ' '))[:30] for c in row.cells]
            print(f"  R{r_idx}: " + " | ".join(cells))
        if len(tbl.rows) > 5:
            print(f"  ... and {len(tbl.rows) - 5} more rows")

if __name__ == '__main__':
    inspect_docx('FINALREPORT/PART-B.docx')
    inspect_docx('FINALREPORT/Project Report Instructions.docx')
