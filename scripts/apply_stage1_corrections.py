# -*- coding: utf-8 -*-
"""
apply_stage1_corrections.py
Applies complete Stage 1 format and structural corrections to KrishiAI Part C
based on FRIEND.docx Part C formatting, styles, layout, and presentation.

Source: c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx
Reference: c:\PRJ-530\FINALREPORT\FRIEND.docx
Output: c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_STAGE1_CORRECTED.docx
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import xml.etree.ElementTree as ET

SOURCE_FILE = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx"
OUTPUT_FILE = r"c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_STAGE1_CORRECTED.docx"

def set_cell_margins(cell, top=30, bottom=30, left=60, right=60):
    """Sets cell padding in dxa."""
    tcPr = cell._tc.get_or_add_tcPr()
    for old_mar in tcPr.findall(qn('w:tcMar')):
        tcPr.remove(old_mar)
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', str(top)), ('bottom', str(bottom)), ('left', str(left)), ('right', str(right))]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), val)
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex="D9D9D9"):
    """Sets background shading of a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    for old_shd in tcPr.findall(qn('w:shd')):
        tcPr.remove(old_shd)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tcPr.append(shd)

def set_table_borders(table, border_color="000000", border_sz="4"):
    """Sets single black borders on all edges and inside lines."""
    tblPr = table._tbl.tblPr
    for old_b in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(old_b)
    tblBorders = OxmlElement('w:tblBorders')
    for b_name in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        b = OxmlElement(f'w:{b_name}')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), border_sz)
        b.set(qn('w:space'), '0')
        b.set(qn('w:color'), border_color)
        tblBorders.append(b)
    tblPr.append(tblBorders)

def scale_drawing(p, max_width_in=5.2, max_height_in=3.0):
    """Scales drawing in paragraph proportionally if it exceeds maximum dimensions."""
    root = p._p
    # Find all extent elements
    for elem in root.iter():
        tag = elem.tag.split('}')[-1]
        if tag == 'extent':
            cx = int(elem.attrib.get('cx', 0))
            cy = int(elem.attrib.get('cy', 0))
            if cx > 0 and cy > 0:
                cx_in = cx / 914400.0
                cy_in = cy / 914400.0
                scale_w = max_width_in / cx_in if cx_in > max_width_in else 1.0
                scale_h = max_height_in / cy_in if cy_in > max_height_in else 1.0
                scale = min(scale_w, scale_h)
                if scale < 1.0:
                    new_cx = int(cx * scale)
                    new_cy = int(cy * scale)
                    elem.set('cx', str(new_cx))
                    elem.set('cy', str(new_cy))
                    # Also find corresponding a:ext
                    parent = elem.getparent()
                    if parent is not None:
                        for ext in parent.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}ext'):
                            ext.set('cx', str(new_cx))
                            ext.set('cy', str(new_cy))

def main():
    print(f"Loading source document: {SOURCE_FILE}")
    doc = docx.Document(SOURCE_FILE)

    # 1. Page Setup & Margins (Matching FRIEND.docx exactly)
    print("Setting up page layout and margins...")
    for s in doc.sections:
        s.page_width = Inches(8.27)   # A4
        s.page_height = Inches(11.69) # A4
        s.top_margin = Inches(1.00)
        s.bottom_margin = Inches(1.00)
        s.left_margin = Inches(1.25)
        s.right_margin = Inches(1.00)
        s.header_distance = Inches(0.50)
        s.footer_distance = Inches(0.50)

    # 2. Style Definitions
    styles = doc.styles
    # Normal Style
    try:
        normal = styles['Normal']
        normal.font.name = 'Times New Roman'
        normal.font.size = Pt(12)
        normal.font.color.rgb = RGBColor(0, 0, 0)
        normal.paragraph_format.line_spacing = 1.5
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.space_before = Pt(0)
        normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    except Exception as e:
        print(f"Error styling Normal: {e}")

    # Heading 1 Style
    try:
        h1 = styles['Heading 1']
        h1.font.name = 'Times New Roman'
        h1.font.size = Pt(18)
        h1.font.bold = True
        h1.font.color.rgb = RGBColor(0, 0, 0)
        h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        h1.paragraph_format.line_spacing = 1.25
        h1.paragraph_format.space_before = Pt(12)
        h1.paragraph_format.space_after = Pt(12)
        h1.paragraph_format.page_break_before = True
        h1.paragraph_format.keep_with_next = True
    except Exception as e:
        print(f"Error styling Heading 1: {e}")

    # Heading 2 Style
    try:
        h2 = styles['Heading 2']
        h2.font.name = 'Times New Roman'
        h2.font.size = Pt(14)
        h2.font.bold = True
        h2.font.color.rgb = RGBColor(0, 0, 0)
        h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        h2.paragraph_format.line_spacing = 1.5
        h2.paragraph_format.space_before = Pt(12)
        h2.paragraph_format.space_after = Pt(4)
        h2.paragraph_format.keep_with_next = True
    except Exception as e:
        print(f"Error styling Heading 2: {e}")

    # Heading 3 Style
    try:
        h3 = styles['Heading 3']
        h3.font.name = 'Times New Roman'
        h3.font.size = Pt(13)
        h3.font.bold = True
        h3.font.color.rgb = RGBColor(0, 0, 0)
        h3.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        h3.paragraph_format.line_spacing = 1.5
        h3.paragraph_format.space_before = Pt(10)
        h3.paragraph_format.space_after = Pt(3)
        h3.paragraph_format.keep_with_next = True
    except Exception as e:
        print(f"Error styling Heading 3: {e}")

    # 3. Process Paragraphs
    print("Processing headings, text paragraphs, captions and drawings...")
    paras = doc.paragraphs
    i = 0
    to_remove = []

    while i < len(paras):
        p = paras[i]
        txt = p.text.strip()

        # Check for empty spacer paragraphs
        if not txt and 'w:drawing' not in p._p.xml:
            # Check if this empty paragraph is just filler
            to_remove.append(p)
            i += 1
            continue

        # Check for Chapter Starts: "CHAPTER X"
        if txt.startswith("CHAPTER ") and len(txt) <= 12:
            # Next paragraph is the Chapter Title!
            if i + 1 < len(paras):
                next_p = paras[i+1]
                title_txt = next_p.text.strip()
                # Merge into single Heading 1 paragraph matching FRIEND.docx: "CHAPTER X\nTITLE"
                p.text = "" # clear runs
                p.style = 'Heading 1'
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.page_break_before = True
                p.paragraph_format.keep_with_next = True
                p.paragraph_format.space_before = Pt(12)
                p.paragraph_format.space_after = Pt(12)
                p.paragraph_format.line_spacing = 1.25

                r1 = p.add_run(txt)
                r1.font.name = "Times New Roman"
                r1.font.size = Pt(18)
                r1.font.bold = True
                r1.font.color.rgb = RGBColor(0, 0, 0)

                r2 = p.add_run("\n" + title_txt)
                r2.font.name = "Times New Roman"
                r2.font.size = Pt(16)
                r2.font.bold = True
                r2.font.color.rgb = RGBColor(0, 0, 0)

                to_remove.append(next_p)
                i += 2
                continue

        # Check for Unnumbered Chapters: "CONCLUSION AND FUTURE WORK", "REFERENCES"
        elif txt in ["CONCLUSION AND FUTURE WORK", "REFERENCES"]:
            p.style = 'Heading 1'
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.page_break_before = True
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(12)
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(18)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1
            continue

        # Check for Appendices: "APPENDIX-A", "APPENDIX-B", "APPENDIX-C"
        elif txt in ["APPENDIX-A", "APPENDIX-B", "APPENDIX-C"]:
            if i + 1 < len(paras):
                next_p = paras[i+1]
                title_txt = next_p.text.strip()
                p.text = ""
                p.style = 'Heading 1'
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.page_break_before = True
                p.paragraph_format.keep_with_next = True
                p.paragraph_format.space_before = Pt(12)
                p.paragraph_format.space_after = Pt(12)
                p.paragraph_format.line_spacing = 1.25

                r1 = p.add_run(txt)
                r1.font.name = "Times New Roman"
                r1.font.size = Pt(18)
                r1.font.bold = True
                r1.font.color.rgb = RGBColor(0, 0, 0)

                r2 = p.add_run("\n" + title_txt)
                r2.font.name = "Times New Roman"
                r2.font.size = Pt(16)
                r2.font.bold = True
                r2.font.color.rgb = RGBColor(0, 0, 0)

                to_remove.append(next_p)
                i += 2
                continue

        # Check for Section Headings (Level 2): e.g. "1.1 ...", "2.1 ...", "Algorithm A.1: ...", "1. Journal Publication..."
        is_h2 = False
        if any(txt.startswith(f"{c}.") for c in range(1, 10)) and len(txt) < 90 and not txt.endswith('.'):
            # Check if it's 2-level (e.g. "1.1", "2.3", not "6.1.1")
            parts = txt.split()[0].rstrip('.').split('.')
            if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                is_h2 = True
            elif len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit():
                # Level 3 Heading!
                p.style = 'Heading 3'
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.keep_with_next = True
                p.paragraph_format.space_before = Pt(10)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.5
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(13)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(0, 0, 0)
                i += 1
                continue

        if txt.startswith("Algorithm A.") or txt.startswith("Algorithm ") and len(txt) < 80:
            is_h2 = True
        elif any(txt.startswith(f"{num}. ") for num in range(1, 8)) and any(kw in txt for kw in ["Journal", "Achievement", "Similarity", "Mapping of the Project", "Source Code", "Executed Software", "Setup and Execution"]):
            is_h2 = True
        elif txt in ["Summary of Contributions", "Key Findings", "Limitations of the Study", "Suggestions for Future Research", "Summary of Contributions and Key Findings"]:
            is_h2 = True

        if is_h2:
            p.style = 'Heading 2'
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.5
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(14)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1
            continue

        # Check for Captions (Table and Figure)
        if txt.startswith("Table ") and ((":" in txt[:15]) or ("." in txt[:15])):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.15
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1
            continue

        if txt.startswith("Figure ") and ((":" in txt[:15]) or ("." in txt[:15])):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.line_spacing = 1.15
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)
            i += 1
            continue

        # Check for Drawing Paragraphs
        if 'w:drawing' in p._p.xml:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(2)
            # Scale drawings in Appendix B & C so they don't monopolize full pages
            # In Appendix B, scale to max width 5.0", max height 2.8"
            scale_drawing(p, max_width_in=5.2, max_height_in=3.2)
            i += 1
            continue

        # Normal Body Paragraphs
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)
        for r in p.runs:
            r.font.name = "Times New Roman"
            if r.font.size is None:
                r.font.size = Pt(12)
            r.font.color.rgb = RGBColor(0, 0, 0)

        i += 1

    # Remove marked paragraphs
    print(f"Removing {len(to_remove)} redundant / merged paragraphs...")
    for p_rem in to_remove:
        p_elem = p_rem._p
        if p_elem.getparent() is not None:
            p_elem.getparent().remove(p_elem)

    # 4. Format all 16 Tables (Matching FRIEND.docx exactly)
    print("Styling all 16 tables with single borders, gray header shading D9D9D9, cantSplit and tblHeader...")
    for idx, t in enumerate(doc.tables):
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(t, border_color="000000", border_sz="4")

        # Format header row (Row 0)
        row0 = t.rows[0]
        trPr0 = row0._tr.get_or_add_trPr()
        if trPr0.find(qn('w:tblHeader')) is None:
            trPr0.append(OxmlElement('w:tblHeader'))
        if trPr0.find(qn('w:cantSplit')) is None:
            trPr0.append(OxmlElement('w:cantSplit'))

        for cell in row0.cells:
            set_cell_shading(cell, "D9D9D9")
            set_cell_margins(cell, top=30, bottom=30, left=50, right=50)
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.15
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(10.0 if len(t.columns) > 4 else 10.5)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(0, 0, 0)

        # Format data rows
        for r_idx in range(1, len(t.rows)):
            row = t.rows[r_idx]
            trPr = row._tr.get_or_add_trPr()
            if trPr.find(qn('w:cantSplit')) is None:
                trPr.append(OxmlElement('w:cantSplit'))

            for c_idx, cell in enumerate(row.cells):
                set_cell_margins(cell, top=25, bottom=25, left=50, right=50)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.1
                    for r in p.runs:
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(9.5 if len(t.columns) > 4 else 10.0)
                        r.font.color.rgb = RGBColor(0, 0, 0)

    # Save corrected document
    print(f"Saving corrected document to: {OUTPUT_FILE}")
    doc.save(OUTPUT_FILE)
    print("STAGE 1 corrections applied and document saved successfully!")

if __name__ == "__main__":
    main()
