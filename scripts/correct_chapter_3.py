import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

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

def format_body(p, text, page_break_before=False, keep_with_next=False, space_after=6):
    p.text = text
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.page_break_before = page_break_before
    p.paragraph_format.keep_with_next = keep_with_next
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = False
        r.font.color.rgb = RGBColor(0, 0, 0)

def correct_chapter_3():
    src_path = 'FINALREPORT/PART-C_KRISHIAI_CH2_CORRECTED.docx'
    dst_path = 'FINALREPORT/PART-C_KRISHIAI_CH3_CORRECTED.docx'

    print(f"Loading {src_path}...")
    doc = docx.Document(src_path)

    # Locate Chapter 3 and Chapter 4 paragraph indices
    ch3_idx = None
    ch4_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == 'CHAPTER 3':
            ch3_idx = i
        elif p.text.strip() == 'CHAPTER 4':
            ch4_idx = i
            break

    print(f"Chapter 3 starts at paragraph {ch3_idx}, Chapter 4 starts at paragraph {ch4_idx}")
    assert ch3_idx is not None and ch4_idx is not None

    # Retrieve existing Chapter 3 text blocks to preserve verbatim
    p_ch3_title = doc.paragraphs[ch3_idx].text.strip()
    p_ch3_sub = doc.paragraphs[ch3_idx + 1].text.strip()
    p_3_1_h = doc.paragraphs[ch3_idx + 2].text.strip()
    p_3_1_b = doc.paragraphs[ch3_idx + 3].text.strip()
    p_3_2_h = doc.paragraphs[ch3_idx + 4].text.strip()
    p_3_2_b = doc.paragraphs[ch3_idx + 5].text.strip()
    p_3_3_h = doc.paragraphs[ch3_idx + 6].text.strip()
    p_3_3_b = doc.paragraphs[ch3_idx + 7].text.strip()
    p_tbl_cap = doc.paragraphs[ch3_idx + 8].text.strip()

    print(f"Preserving headings: '{p_ch3_title}', '{p_ch3_sub}', '{p_3_1_h}', '{p_3_2_h}', '{p_3_3_h}'")

    # Format Chapter 3 title (P45, P46)
    format_heading(doc.paragraphs[ch3_idx], 'CHAPTER 3', 18, align=WD_ALIGN_PARAGRAPH.CENTER, keep_with_next=True, page_break_before=True)
    format_heading(doc.paragraphs[ch3_idx + 1], 'RESEARCH GAPS OF EXISTING METHODS', 18, align=WD_ALIGN_PARAGRAPH.CENTER, keep_with_next=True)

    # Format 3.1 (P47, P48)
    format_heading(doc.paragraphs[ch3_idx + 2], p_3_1_h, 16, keep_with_next=True)
    format_body(doc.paragraphs[ch3_idx + 3], p_3_1_b, space_after=6)

    # Format 3.2 (P49, P50)
    format_heading(doc.paragraphs[ch3_idx + 4], p_3_2_h, 16, keep_with_next=True)
    format_body(doc.paragraphs[ch3_idx + 5], p_3_2_b, space_after=6)

    # Format 3.3 (P51, P52) - Set page_break_before=True so Section 3.3 and Table 3.1 sit together cleanly on Page 11
    format_heading(doc.paragraphs[ch3_idx + 6], p_3_3_h, 16, keep_with_next=True, page_break_before=True)
    format_body(doc.paragraphs[ch3_idx + 7], p_3_3_b, keep_with_next=True, space_after=6)

    # Format Table 3.1 Caption (P53)
    p_cap = doc.paragraphs[ch3_idx + 8]
    p_cap.text = p_tbl_cap
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.keep_with_next = True
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(4)
    for r in p_cap.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

    # Ensure Table 3.1 formatting safeguards (doc.tables[2])
    tbl_3_1 = doc.tables[2]
    print(f"Applying cantSplit and tblHeader to Table 3.1 ({len(tbl_3_1.rows)} rows)...")
    for r_idx, row in enumerate(tbl_3_1.rows):
        set_row_cant_split(row)
        if r_idx == 0:
            set_row_tbl_header(row)
        for cell in row.cells:
            for cp in cell.paragraphs:
                cp.paragraph_format.line_spacing = 1.15
                cp.paragraph_format.space_before = Pt(0)
                cp.paragraph_format.space_after = Pt(3)
                for cr in cp.runs:
                    cr.font.name = 'Times New Roman'
                    cr.font.size = Pt(10)

    # Clear extra spacer paragraph before Chapter 4 if present
    p_spacer = doc.paragraphs[ch3_idx + 9]
    p_spacer.text = ""
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(0)
    p_spacer.paragraph_format.line_spacing = 1.0
    p_spacer.paragraph_format.page_break_before = False

    # Ensure Chapter 4 retains its page_break_before = True
    doc.paragraphs[ch4_idx].paragraph_format.page_break_before = True

    # Save to PART-C_KRISHIAI_CH3_CORRECTED.docx
    print(f"Saving corrected document to {dst_path}...")
    doc.save(dst_path)
    print("Chapter 3 correction completed successfully!")

if __name__ == "__main__":
    correct_chapter_3()
