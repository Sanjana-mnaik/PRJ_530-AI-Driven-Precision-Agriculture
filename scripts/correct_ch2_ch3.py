import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import shutil, os, sys

sys.stdout.reconfigure(encoding='utf-8')

src_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.docx'
dst_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx'

doc = docx.Document(src_path)

# Verify boundaries
p14 = doc.paragraphs[14]
assert 'CHAPTER 2' in p14.text, f"Expected CHAPTER 2 at P14, got {p14.text}"

p40 = doc.paragraphs[40]
assert 'CHAPTER 3' in p40.text, f"Expected CHAPTER 3 at P40, got {p40.text}"

p48 = doc.paragraphs[48]
assert 'CHAPTER 4' in p48.text, f"Expected CHAPTER 4 at P48, got {p48.text}"

print("Boundaries verified: Ch2 starts at P14, Ch3 starts at P40, Ch4 starts at P48.")

# Inspect and fix P22
p22 = doc.paragraphs[22]
print(f"Original P22 text: {repr(p22.text[:60])}")
print(f"Original P22 style: {p22.style.name}, align: {p22.alignment}")

# P22 should be Normal body paragraph, justified, 12pt regular Times New Roman, line_spacing=1.5, space_after=6pt
p22.style = doc.styles['Normal']
p22.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p22.paragraph_format.line_spacing = 1.5
p22.paragraph_format.space_after = Pt(6)
p22.paragraph_format.space_before = Pt(0)
p22.paragraph_format.keep_with_next = False
for r in p22.runs:
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = False
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

print(f"Fixed P22: style={p22.style.name}, align={p22.alignment}, font size={p22.runs[0].font.size.pt}, bold={p22.runs[0].font.bold}")

# Verify P23 is Table 2.1 caption
p23 = doc.paragraphs[23]
assert 'Table 2.1. Summary' in p23.text, f"P23 caption mismatch: {p23.text}"
p23.alignment = WD_ALIGN_PARAGRAPH.CENTER
p23.paragraph_format.line_spacing = 1.15
p23.paragraph_format.space_before = Pt(6)
p23.paragraph_format.space_after = Pt(4)
p23.paragraph_format.keep_with_next = True
for r in p23.runs:
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

# Verify P47 is Table 3.1 caption
p47 = doc.paragraphs[47]
assert 'Table 3.1. Summary' in p47.text, f"P47 caption mismatch: {p47.text}"
p47.alignment = WD_ALIGN_PARAGRAPH.CENTER
p47.paragraph_format.line_spacing = 1.15
p47.paragraph_format.space_before = Pt(6)
p47.paragraph_format.space_after = Pt(4)
p47.paragraph_format.keep_with_next = True
for r in p47.runs:
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

# Ensure bullet formatting for P33 to P37
for idx in range(33, 38):
    p = doc.paragraphs[idx]
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)

# Verify Table 2.1 and Table 3.1 table properties
def format_table(tbl):
    # borders
    tblBorders = parse_xml(
        r'<w:tblBorders %s>'
        r'  <w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'  <w:left w:val="none"/>'
        r'  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'  <w:right w:val="none"/>'
        r'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'  <w:insideV w:val="none"/>'
        r'</w:tblBorders>' % nsdecls('w')
    )
    tbl._tbl.tblPr.append(tblBorders)
    for r_idx, row in enumerate(tbl.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(r'<w:cantSplit %s/>' % nsdecls('w')))
        if r_idx == 0:
            trPr.append(parse_xml(r'<w:tblHeader %s/>' % nsdecls('w')))
            for cell in row.cells:
                tcPr = cell._tc.get_or_add_tcPr()
                tcPr.append(parse_xml(r'<w:shd %s w:fill="D9D9D9"/>' % nsdecls('w')))
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for run in p.runs:
                        run.font.bold = True
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(10)
        else:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for run in p.runs:
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(10)

format_table(doc.tables[1]) # Table 2.1
format_table(doc.tables[2]) # Table 3.1

# Save destination document
doc.save(dst_path)
print(f"Successfully saved corrected document to: {dst_path}")
