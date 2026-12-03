# -*- coding: utf-8 -*-
"""
inspect_friend_styles.py
Inspects style definitions, paragraph fonts, line spacings, table borders and caption formats in FRIEND.docx
"""

import docx
from docx.shared import Pt
from docx.oxml.ns import qn
import xml.etree.ElementTree as ET

def main():
    doc = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")

    styles_to_check = ['Normal', 'Heading 1', 'Heading 2', 'Heading 3', 'List Bullet']
    print("=== STYLE DEFINITIONS ===")
    for s_name in styles_to_check:
        try:
            s = doc.styles[s_name]
            f = s.font
            pf = s.paragraph_format
            print(f"Style: '{s_name}'")
            print(f"   font: name={f.name}, size={f.size.pt if f.size else 'None'}, bold={f.bold}, italic={f.italic}")
            print(f"   pf: align={pf.alignment}, ls={pf.line_spacing}, sb={pf.space_before.pt if pf.space_before else 'None'}, sa={pf.space_after.pt if pf.space_after else 'None'}, pb={pf.page_break_before}, kwn={pf.keep_with_next}")
        except Exception as e:
            print(f"Style '{s_name}' error: {e}")

    print("\n=== PARAGRAPH XML SAMPLES IN PART C ===")
    # Look at Chapter heading paragraph (P094), Section heading (P095), Normal (P096), Table caption, Figure caption
    for idx in [94, 95, 96, 101, 107, 109, 110, 113, 134]:
        p = doc.paragraphs[idx]
        print(f"\n--- P{idx:03d} (Style: {p.style.name}) Text: '{p.text[:40]}' ---")
        pPr = p._p.get_or_add_pPr()
        print("  pPr XML:", docx.oxml.xmlchemy.OxmlElement(pPr.tag).text or "tag=" + pPr.tag)
        for child in pPr:
            tag = child.tag.split('}')[-1]
            attribs = dict(child.attrib)
            print(f"    pPr child: {tag} -> {attribs}")
        for r_idx, r in enumerate(p.runs[:2]):
            rPr = r._r.get_or_add_rPr()
            r_children = [(c.tag.split('}')[-1], dict(c.attrib)) for c in rPr]
            print(f"    Run {r_idx} text: '{r.text[:20]}' | rPr children: {r_children}")

    print("\n=== TABLE FORMATTING & BORDERS (Table 7) ===")
    t = doc.tables[7] # Table 2.1 in friend's doc
    tblPr = t._tbl.tblPr
    for child in tblPr:
        tag = child.tag.split('}')[-1]
        print(f"  tblPr child: {tag} -> {dict(child.attrib)}")
        if tag == 'tblBorders':
            for b in child:
                btag = b.tag.split('}')[-1]
                print(f"     border {btag}: {dict(b.attrib)}")

    print("\n=== TABLE CELL PADDING & SHADING ===")
    c0 = t.cell(0, 0)
    tcPr = c0._tc.get_or_add_tcPr()
    for child in tcPr:
        tag = child.tag.split('}')[-1]
        print(f"  Header Cell tcPr: {tag} -> {dict(child.attrib)}")
    p_c0 = c0.paragraphs[0]
    print(f"  Header Cell paragraph style: {p_c0.style.name}, align: {p_c0.alignment}")
    if p_c0.runs:
        print(f"  Header Cell run font: {p_c0.runs[0].font.name}, size: {p_c0.runs[0].font.size.pt if p_c0.runs[0].font.size else None}, bold: {p_c0.runs[0].bold}")

    c_data = t.cell(1, 0)
    p_cd = c_data.paragraphs[0]
    print(f"  Data Cell paragraph style: {p_cd.style.name}, align: {p_cd.alignment}")
    if p_cd.runs:
        print(f"  Data Cell run font: {p_cd.runs[0].font.name}, size: {p_cd.runs[0].font.size.pt if p_cd.runs[0].font.size else None}, bold: {p_cd.runs[0].bold}")

if __name__ == "__main__":
    main()
