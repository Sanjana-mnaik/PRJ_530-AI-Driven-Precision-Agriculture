# -*- coding: utf-8 -*-
"""
inspect_friend_formatting.py
Extracts detailed formatting parameters from FRIEND.docx (Part C portion)
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn

def main():
    doc = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")

    print("=== SECTIONS & MARGINS ===")
    for i, s in enumerate(doc.sections):
        print(f"Section {i}:")
        print(f"  top={s.top_margin.inches:.2f}\", bottom={s.bottom_margin.inches:.2f}\", left={s.left_margin.inches:.2f}\", right={s.right_margin.inches:.2f}\"")
        print(f"  page_w={s.page_width.inches:.2f}\", page_h={s.page_height.inches:.2f}\"")
        print(f"  header_dist={s.header_distance.inches:.2f}\", footer_dist={s.footer_distance.inches:.2f}\"")
        
        # Header text
        if s.header and s.header.paragraphs:
            for hp in s.header.paragraphs:
                if hp.text.strip():
                    print(f"  Header: {hp.text.strip()} | align={hp.alignment}")
                    for r in hp.runs:
                        print(f"    run: '{r.text}' font={r.font.name} size={r.font.size} bold={r.bold}")
        # Footer text
        if s.footer and s.footer.paragraphs:
            for fp in s.footer.paragraphs:
                if fp.text.strip():
                    print(f"  Footer: {fp.text.strip()} | align={fp.alignment}")
                    for r in fp.runs:
                        print(f"    run: '{r.text}' font={r.font.name} size={r.font.size} bold={r.bold}")

    print("\n=== SAMPLE PARAGRAPHS FROM PART C (P94+) ===")
    for idx in range(94, min(140, len(doc.paragraphs))):
        p = doc.paragraphs[idx]
        txt = p.text.strip()
        if not txt:
            continue
        
        first_run = p.runs[0] if p.runs else None
        font_name = first_run.font.name if first_run else None
        font_size = first_run.font.size.pt if (first_run and first_run.font.size) else None
        bold = first_run.bold if first_run else None
        italic = first_run.italic if first_run else None
        
        align = str(p.alignment)
        sa = p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None
        sb = p.paragraph_format.space_before.pt if p.paragraph_format.space_before else None
        ls = p.paragraph_format.line_spacing
        pb = p.paragraph_format.page_break_before
        kwn = p.paragraph_format.keep_with_next
        
        print(f"P{idx:03d} | {txt[:40]} | Style:{p.style.name} | Font:{font_name} {font_size}pt B:{bold} I:{italic} | Align:{align} | SB:{sb} SA:{sa} LS:{ls} PB:{pb} KWN:{kwn}")

    print("\n=== TABLES IN FRIEND.DOCX PART C ===")
    for i, t in enumerate(doc.tables):
        c00 = t.cell(0, 0).text.strip().replace("\n", " ")
        print(f"Table {i} (rows={len(t.rows)}, cols={len(t.columns)}): '{c00[:30]}' | align={t.alignment}")
        # inspect first row
        row0 = t.rows[0]
        c0 = row0.cells[0]
        p0 = c0.paragraphs[0] if c0.paragraphs else None
        r0 = p0.runs[0] if (p0 and p0.runs) else None
        fsize = r0.font.size.pt if (r0 and r0.font.size) else None
        bold = r0.bold if r0 else None
        print(f"   Header Cell 0: font_size={fsize} bold={bold} text='{p0.text.strip()[:20] if p0 else ''}'")
        # inspect data row 1 if available
        if len(t.rows) > 1:
            row1 = t.rows[1]
            c1 = row1.cells[0]
            p1 = c1.paragraphs[0] if c1.paragraphs else None
            r1 = p1.runs[0] if (p1 and p1.runs) else None
            fsize1 = r1.font.size.pt if (r1 and r1.font.size) else None
            bold1 = r1.bold if r1 else None
            print(f"   Data Cell 0: font_size={fsize1} bold={bold1} text='{p1.text.strip()[:20] if p1 else ''}'")

if __name__ == "__main__":
    main()
