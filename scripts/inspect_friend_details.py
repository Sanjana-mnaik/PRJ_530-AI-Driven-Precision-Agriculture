# -*- coding: utf-8 -*-
"""
inspect_friend_details.py
"""

import docx

def main():
    doc = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")

    print("=== INSPECTING PART C CHAPTER OPENINGS ===")
    for idx in range(90, len(doc.paragraphs)):
        p = doc.paragraphs[idx]
        txt = p.text.strip()
        if txt.startswith("CHAPTER") or txt.startswith("APPENDIX") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK"]:
            print(f"\nIndex P{idx:03d} | Style: {p.style.name} | Align: {p.alignment} | PB: {p.paragraph_format.page_break_before}")
            print(f"  Text: {repr(txt)}")
            for r in p.runs:
                print(f"    Run: {repr(r.text)} | font: {r.font.name} | size: {r.font.size.pt if r.font.size else None} | bold: {r.bold}")

    print("\n=== INSPECTING HEADINGS 2 & 3 IN CHAPTER 1 & 2 ===")
    for idx in range(94, 130):
        p = doc.paragraphs[idx]
        if p.style.name.startswith("Heading"):
            print(f"P{idx:03d} | Style: {p.style.name} | Text: '{p.text}' | Align: {p.alignment} | SB: {p.paragraph_format.space_before.pt if p.paragraph_format.space_before else None} | SA: {p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None}")
            for r in p.runs:
                print(f"   Run: '{r.text}' | font: {r.font.name} | size: {r.font.size.pt if r.font.size else None} | bold: {r.bold}")

    print("\n=== INSPECTING CAPTIONS IN PART C ===")
    for idx in range(94, len(doc.paragraphs)):
        p = doc.paragraphs[idx]
        txt = p.text.strip()
        if txt.startswith("Table ") or txt.startswith("Figure "):
            print(f"P{idx:03d} | Style: {p.style.name} | Text: '{txt[:60]}' | Align: {p.alignment} | SB: {p.paragraph_format.space_before.pt if p.paragraph_format.space_before else None} | SA: {p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None} | KWN: {p.paragraph_format.keep_with_next}")
            for r in p.runs:
                print(f"   Run: '{r.text}' | size: {r.font.size.pt if r.font.size else None} | bold: {r.bold}")

    print("\n=== INSPECTING TABLES IN PART C ===")
    # Find tables that belong to Part C (from Table 7 to Table 19)
    for i in range(7, len(doc.tables)):
        t = doc.tables[i]
        c00 = t.cell(0, 0).text.strip().replace("\n", " ")
        print(f"\nTable {i} ({len(t.rows)} rows x {len(t.columns)} cols): '{c00[:30]}' | align={t.alignment}")
        
        # Check tblPr borders
        tblBorders = t._tbl.tblPr.find(docx.oxml.ns.qn('w:tblBorders'))
        if tblBorders is not None:
            b_info = [f"{b.tag.split('}')[-1]}={b.attrib.get(docx.oxml.ns.qn('w:val'))}" for b in tblBorders]
            print(f"   Borders: {', '.join(b_info)}")
        
        # Check Header Row 0
        r0 = t.rows[0]
        r0_cantSplit = r0._tr.trPr.find(docx.oxml.ns.qn('w:cantSplit')) is not None
        r0_tblHeader = r0._tr.trPr.find(docx.oxml.ns.qn('w:tblHeader')) is not None
        c0 = r0.cells[0]
        p0 = c0.paragraphs[0]
        shd0 = c0._tc.get_or_add_tcPr().find(docx.oxml.ns.qn('w:shd'))
        shd_val = shd0.attrib if shd0 is not None else None
        print(f"   Row 0: cantSplit={r0_cantSplit}, tblHeader={r0_tblHeader}, shading={shd_val}")
        print(f"   Cell 0 text: '{p0.text.strip()[:30]}' | style: {p0.style.name} | align: {p0.alignment}")
        if p0.runs:
            print(f"     run font: {p0.runs[0].font.name}, size: {p0.runs[0].font.size.pt if p0.runs[0].font.size else None}, bold: {p0.runs[0].bold}")

        # Check Data Row 1
        if len(t.rows) > 1:
            r1 = t.rows[1]
            c1 = r1.cells[0]
            p1 = c1.paragraphs[0]
            print(f"   Cell 1 text: '{p1.text.strip()[:30]}' | style: {p1.style.name} | align: {p1.alignment}")
            if p1.runs:
                print(f"     run font: {p1.runs[0].font.name}, size: {p1.runs[0].font.size.pt if p1.runs[0].font.size else None}, bold: {p1.runs[0].bold}")

if __name__ == "__main__":
    main()
