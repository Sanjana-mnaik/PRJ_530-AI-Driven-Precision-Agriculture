import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import copy, sys

sys.stdout.reconfigure(encoding='utf-8')

src_base = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH4_CH5_CORRECTED.docx'
src_ch6_ch7 = 'c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx'
dst_file = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx'

doc = docx.Document(src_base)
doc_src = docx.Document(src_ch6_ch7)

body = doc._body._body
src_body = doc_src._body._body

# Find element indices in doc._body._body for base
c6_idx = None
c8_idx = None

for i, child in enumerate(body):
    if child.tag.endswith('p'):
        p = docx.text.paragraph.Paragraph(child, doc)
        if 'CHAPTER 6' in p.text and c6_idx is None:
            c6_idx = i
        elif 'CHAPTER 8' in p.text and c8_idx is None:
            c8_idx = i

print(f"Base doc body: replacing elements from {c6_idx} to {c8_idx} ({c8_idx - c6_idx} elements)")

# Find element indices in doc_src for Ch6-Ch7
src_c6_idx = None
src_c8_idx = None

for i, child in enumerate(src_body):
    if child.tag.endswith('p'):
        p = docx.text.paragraph.Paragraph(child, doc_src)
        if 'CHAPTER 6' in p.text and src_c6_idx is None:
            src_c6_idx = i
        elif 'CHAPTER 8' in p.text and src_c8_idx is None:
            src_c8_idx = i

print(f"Source doc body: copying elements from {src_c6_idx} to {src_c8_idx} ({src_c8_idx - src_c6_idx} elements)")

# Delete base elements
del body[c6_idx:c8_idx]

# Insert source elements
insert_pos = c6_idx
for idx in range(src_c6_idx, src_c8_idx):
    elem = copy.deepcopy(src_body[idx])
    body.insert(insert_pos, elem)
    insert_pos += 1

print(f"Inserted {src_c8_idx - src_c6_idx} elements. Total elements now: {len(body)}")

# Save and reload
doc.save(dst_file)
doc_out = docx.Document(dst_file)

# Find paragraph ranges in doc_out
c6_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 6' in p.text][0]
c8_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 8' in p.text][0]

print(f"doc_out: Chapter 6 at P{c6_p_idx}, Chapter 8 at P{c8_p_idx} ({c8_p_idx - c6_p_idx} paras)")

# Merge CHAPTER 6 and SYSTEM DESIGN AND IMPLEMENTATION if separate
p_ch6_num = doc_out.paragraphs[c6_p_idx]
p_ch6_title = doc_out.paragraphs[c6_p_idx + 1]

if p_ch6_num.text.strip() == 'CHAPTER 6' and p_ch6_title.text.strip() == 'SYSTEM DESIGN AND IMPLEMENTATION':
    print("Merging CHAPTER 6 and SYSTEM DESIGN AND IMPLEMENTATION into single Heading 1 paragraph...")
    p_ch6_num.text = "CHAPTER 6\nSYSTEM DESIGN AND IMPLEMENTATION"
    p_ch6_title._p.getparent().remove(p_ch6_title._p)

# Merge CHAPTER 7 and TIMELINE FOR EXECUTION OF PROJECT if separate
c7_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 7' in p.text][0]
p_ch7_num = doc_out.paragraphs[c7_p_idx]
p_ch7_title = doc_out.paragraphs[c7_p_idx + 1]

if p_ch7_num.text.strip() == 'CHAPTER 7' and p_ch7_title.text.strip() == 'TIMELINE FOR EXECUTION OF PROJECT':
    print("Merging CHAPTER 7 and TIMELINE FOR EXECUTION OF PROJECT into single Heading 1 paragraph...")
    p_ch7_num.text = "CHAPTER 7\nTIMELINE FOR EXECUTION OF PROJECT"
    p_ch7_title._p.getparent().remove(p_ch7_title._p)

# Re-evaluate range after merges
c6_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 6' in p.text][0]
c8_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 8' in p.text][0]
print(f"After merge: Ch6 at P{c6_p_idx}, Ch8 at P{c8_p_idx} ({c8_p_idx - c6_p_idx} paras)")

# Helper formatting functions
def format_heading1(p):
    p.style = doc_out.styles['Heading 1']
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.page_break_before = True
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.line_spacing = 1.15
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(16)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

def format_heading2(p):
    p.style = doc_out.styles['Heading 2']
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.page_break_before = False
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

def format_heading3(p):
    p.style = doc_out.styles['Heading 3']
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.page_break_before = False
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

def format_body(p):
    p.style = doc_out.styles['Normal']
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.page_break_before = False
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = False
        r.font.color.rgb = RGBColor(0, 0, 0)

def format_caption(p):
    p.style = doc_out.styles['Normal']
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.page_break_before = False
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

def format_drawing_p(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.page_break_before = False
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)

# Format each paragraph in the range
for idx in range(c6_p_idx, c8_p_idx):
    p = doc_out.paragraphs[idx]
    txt = p.text.strip()
    
    # Check drawings
    if 'w:drawing' in p._p.xml:
        format_drawing_p(p)
        continue
    
    # Headings
    if txt.startswith('CHAPTER 6') or txt.startswith('CHAPTER 7'):
        format_heading1(p)
    elif any(txt.startswith(h) for h in ['6.1 ', '6.2 ', '6.3 ', '6.4 ', '6.5 ']):
        format_heading2(p)
    elif any(txt.startswith(h) for h in ['6.1.1', '6.1.2', '6.1.3']):
        format_heading3(p)
    elif txt.startswith('Table ') or txt.startswith('Figure '):
        format_caption(p)
    elif txt == '':
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
    else:
        format_body(p)

# Format tables
def format_table(tbl):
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

format_table(doc_out.tables[6]) # Table 6.1
format_table(doc_out.tables[7]) # Table 6.2
format_table(doc_out.tables[8]) # Table 7.1

# Save
doc_out.save(dst_file)
print("Successfully saved:", dst_file)
