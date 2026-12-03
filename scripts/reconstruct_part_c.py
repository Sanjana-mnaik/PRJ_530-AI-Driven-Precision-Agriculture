import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn('w:cantSplit')) is None:
        trPr.append(OxmlElement('w:cantSplit'))

def set_row_tbl_header(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn('w:tblHeader')) is None:
        trPr.append(OxmlElement('w:tblHeader'))

def format_heading(p, text, size_pt, align=WD_ALIGN_PARAGRAPH.LEFT, keep_with_next=True, page_break_before=False):
    p.text = text
    p.alignment = align
    p.paragraph_format.keep_with_next = keep_with_next
    p.paragraph_format.page_break_before = page_break_before
    p.paragraph_format.space_before = Pt(size_pt * 0.75)
    p.paragraph_format.space_after = Pt(size_pt * 0.35)
    p.paragraph_format.line_spacing = 1.15
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(size_pt)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

def format_body(p, text, page_break_before=False):
    p.text = text
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.page_break_before = page_break_before
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = False
        r.font.color.rgb = RGBColor(0, 0, 0)

def reconstruct_part_c():
    src_path = 'FINALREPORT/PART-C_KRISHIAI_FINAL_CORRECTED.docx'
    dst_path = 'FINALREPORT/PART-C_KRISHIAI_FINAL_NEW.docx'
    
    print(f"Loading {src_path}...")
    doc = docx.Document(src_path)

    # 1. Update Chapter 2 Title: LITERATURE SURVEY -> LITERATURE REVIEW
    for p in doc.paragraphs:
        if p.text.strip() == 'LITERATURE SURVEY':
            print("Updating Chapter 2 title to LITERATURE REVIEW")
            p.text = 'LITERATURE REVIEW'
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(18)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)
            break

    # 2. Update Chapter 9 Title: RESULTS AND DISCUSSIONS -> RESULTS AND DISCUSSION
    for p in doc.paragraphs:
        if 'RESULTS AND DISCUSSIONS' in p.text.strip():
            print("Updating Chapter 9 title to RESULTS AND DISCUSSION")
            p.text = 'RESULTS AND DISCUSSION'
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(18)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)
            break

    # 3. Update Table 1.1 cells to match blueprint
    for row in doc.tables[0].rows:
        for cell in row.cells:
            if 'Literature Survey' in cell.text:
                cell.text = cell.text.replace('Literature Survey', 'Literature Review')
                for p in cell.paragraphs:
                    p.paragraph_format.line_spacing = 1.15
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        r.font.size = Pt(10)
            if 'Results and Discussions' in cell.text:
                cell.text = cell.text.replace('Results and Discussions', 'Results and Discussion')
                for p in cell.paragraphs:
                    p.paragraph_format.line_spacing = 1.15
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        r.font.size = Pt(10)

    # 4. Structure Chapter 1:
    # Save original body text blocks
    p03_text = doc.paragraphs[3].text.strip()
    p04_text = doc.paragraphs[4].text.strip()
    p05_text = doc.paragraphs[5].text.strip()
    p07_text = doc.paragraphs[7].text.strip()
    p08_text = doc.paragraphs[8].text.strip()
    p10_text = doc.paragraphs[10].text.strip()
    p12_text = doc.paragraphs[12].text.strip()

    # Reconstruct Chapter 1 paragraphs:
    # P0: CHAPTER 1
    # P1: INTRODUCTION
    format_heading(doc.paragraphs[0], 'CHAPTER 1', 18, align=WD_ALIGN_PARAGRAPH.CENTER)
    format_heading(doc.paragraphs[1], 'INTRODUCTION', 18, align=WD_ALIGN_PARAGRAPH.CENTER)

    # P2: 1.1 Background and Motivation
    format_heading(doc.paragraphs[2], '1.1 Background and Motivation', 16, align=WD_ALIGN_PARAGRAPH.LEFT)
    format_body(doc.paragraphs[3], p03_text)

    # P4: 1.2 Scope and Limitations
    format_heading(doc.paragraphs[4], '1.2 Scope and Limitations', 16, align=WD_ALIGN_PARAGRAPH.LEFT)
    format_body(doc.paragraphs[5], p07_text + "\n\n" + p08_text)

    # P6: 1.3 Problem Statement
    format_heading(doc.paragraphs[6], '1.3 Problem Statement', 16, align=WD_ALIGN_PARAGRAPH.LEFT)
    format_body(doc.paragraphs[7], p10_text)

    # P8: 1.4 Motivation
    format_heading(doc.paragraphs[8], '1.4 Motivation', 16, align=WD_ALIGN_PARAGRAPH.LEFT)
    format_body(doc.paragraphs[9], p04_text + "\n\n" + p05_text)

    # P10: 1.5 Methodology Overview
    format_heading(doc.paragraphs[10], '1.5 Methodology Overview', 16, align=WD_ALIGN_PARAGRAPH.LEFT)
    format_body(doc.paragraphs[11], p12_text)

    # P12: 1.6 Organization of the Thesis
    # page_break_before = True places Section 1.6 and Table 1.1 cleanly at the top of Page 4
    format_heading(doc.paragraphs[12], '1.6 Organization of the Thesis', 16, align=WD_ALIGN_PARAGRAPH.LEFT, page_break_before=True)
    
    org_narrative = (
        "Table 1.1 outlines the nine-chapter structure of this report and maps each chapter to its "
        "core technical deliverable in KrishiAI, bridging foundational literature review to field deployment."
    )
    format_body(doc.paragraphs[13], org_narrative, page_break_before=False)
    doc.paragraphs[13].paragraph_format.keep_with_next = True

    # P14: Clear extra paragraph
    doc.paragraphs[14].text = ""
    doc.paragraphs[14].paragraph_format.page_break_before = False
    doc.paragraphs[14].paragraph_format.space_before = Pt(0)
    doc.paragraphs[14].paragraph_format.space_after = Pt(0)
    doc.paragraphs[14].paragraph_format.line_spacing = 1.0

    # P15 is the Table 1.1 caption
    p15 = doc.paragraphs[15]
    p15.text = "Table 1.1. Contribution Mapping Across Report Chapters"
    p15.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p15.paragraph_format.keep_with_next = True
    p15.paragraph_format.space_before = Pt(6)
    p15.paragraph_format.space_after = Pt(4)
    for r in p15.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

    # Find where Chapter 2 begins and ensure page_break_before = True
    ch2_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == 'CHAPTER 2':
            ch2_idx = i
            break
    print(f"Chapter 2 starts at paragraph index: {ch2_idx}")
    doc.paragraphs[ch2_idx].paragraph_format.page_break_before = True

    # 5. Global Table Safeguards:
    # Apply w:cantSplit to all rows, w:tblHeader to row 0 across all tables
    print(f"Ensuring cantSplit and tblHeader on all {len(doc.tables)} tables...")
    for tbl in doc.tables:
        for r_idx, row in enumerate(tbl.rows):
            set_row_cant_split(row)
            if r_idx == 0:
                set_row_tbl_header(row)

    # 6. Global Figure Safeguards:
    for p in doc.paragraphs:
        has_img = False
        for r in p.runs:
            if 'graphic' in r._element.xml:
                has_img = True
                break
        if has_img:
            p.paragraph_format.keep_with_next = True

    print(f"Saving final reconstructed document to {dst_path}...")
    doc.save(dst_path)
    print("Save successful!\n")

if __name__ == "__main__":
    reconstruct_part_c()
