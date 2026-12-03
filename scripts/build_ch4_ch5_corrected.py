import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import copy, sys

sys.stdout.reconfigure(encoding='utf-8')

src_base = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx'
src_ch4 = 'c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx'
dst_file = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH4_CH5_CORRECTED.docx'

doc = docx.Document(src_base)
doc_ch4 = docx.Document(src_ch4)

# Find element indices in doc._body._body for base
body = doc._body._body
c4_idx = None
c6_idx = None

for i, child in enumerate(body):
    if child.tag.endswith('p'):
        p = docx.text.paragraph.Paragraph(child, doc)
        if 'CHAPTER 4' in p.text and c4_idx is None:
            c4_idx = i
        elif 'CHAPTER 6' in p.text and c6_idx is None:
            c6_idx = i

print(f"Base doc body: replacing elements from {c4_idx} to {c6_idx} ({c6_idx - c4_idx} elements)")

# Find element indices in doc_ch4._body._body for source Ch4-Ch5
ch4_body = doc_ch4._body._body
src_c4_idx = None
src_c6_idx = None

for i, child in enumerate(ch4_body):
    if child.tag.endswith('p'):
        p = docx.text.paragraph.Paragraph(child, doc_ch4)
        if 'CHAPTER 4' in p.text and src_c4_idx is None:
            src_c4_idx = i
        elif 'CHAPTER 6' in p.text and src_c6_idx is None:
            src_c6_idx = i

print(f"Source doc body: copying elements from {src_c4_idx} to {src_c6_idx} ({src_c6_idx - src_c4_idx} elements)")

# Remove elements between c4_idx and c6_idx in base doc
del body[c4_idx:c6_idx]

# Copy and format elements from src
insert_pos = c4_idx
for idx in range(src_c4_idx, src_c6_idx):
    elem = copy.deepcopy(ch4_body[idx])
    body.insert(insert_pos, elem)
    insert_pos += 1

print(f"Inserted {src_c6_idx - src_c4_idx} elements. Total elements now: {len(body)}")

# Save and reload to inspect and apply styles cleanly
doc.save(dst_file)

# Now reopen and format the new Chapter 4 and Chapter 5 precisely
doc_out = docx.Document(dst_file)

# Ensure styles exist or match
# Format paragraphs between Chapter 4 and Chapter 6
c4_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 4' in p.text][0]
c6_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 6' in p.text][0]

print(f"doc_out: Chapter 4 starts at P{c4_p_idx}, Chapter 6 starts at P{c6_p_idx} ({c6_p_idx - c4_p_idx} paras)")

# Also, check if CHAPTER 4 and PROPOSED METHODOLOGY should be merged into CHAPTER 4\nPROPOSED METHODOLOGY
# In doc_ch4, P055 is CHAPTER 4 and P056 is PROPOSED METHODOLOGY.
# If they are separate paragraphs, we merge them into a single Heading 1 paragraph: CHAPTER 4\nPROPOSED METHODOLOGY
p_ch4_num = doc_out.paragraphs[c4_p_idx]
p_ch4_title = doc_out.paragraphs[c4_p_idx + 1]

if p_ch4_num.text.strip() == 'CHAPTER 4' and p_ch4_title.text.strip() == 'PROPOSED METHODOLOGY':
    print("Merging CHAPTER 4 and PROPOSED METHODOLOGY into single Heading 1 paragraph...")
    p_ch4_num.text = "CHAPTER 4\nPROPOSED METHODOLOGY"
    # remove p_ch4_title element
    p_ch4_title._p.getparent().remove(p_ch4_title._p)

# Similarly check CHAPTER 5 and OBJECTIVES
c5_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 5' in p.text][0]
p_ch5_num = doc_out.paragraphs[c5_p_idx]
p_ch5_title = doc_out.paragraphs[c5_p_idx + 1]

if p_ch5_num.text.strip() == 'CHAPTER 5' and p_ch5_title.text.strip() == 'OBJECTIVES':
    print("Merging CHAPTER 5 and OBJECTIVES into single Heading 1 paragraph...")
    p_ch5_num.text = "CHAPTER 5\nOBJECTIVES"
    p_ch5_title._p.getparent().remove(p_ch5_title._p)

# Re-evaluate range after merges
c4_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 4' in p.text][0]
c6_p_idx = [i for i, p in enumerate(doc_out.paragraphs) if 'CHAPTER 6' in p.text][0]
print(f"After merge: Ch4 starts at P{c4_p_idx}, Ch6 starts at P{c6_p_idx} ({c6_p_idx - c4_p_idx} paras)")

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

def format_bullet(p):
    p.style = doc_out.styles['Normal']
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.page_break_before = False
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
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
for idx in range(c4_p_idx, c6_p_idx):
    p = doc_out.paragraphs[idx]
    txt = p.text.strip()
    
    # Check drawings
    if 'w:drawing' in p._p.xml:
        format_drawing_p(p)
        continue
    
    # Headings
    if txt.startswith('CHAPTER 4') or txt.startswith('CHAPTER 5'):
        format_heading1(p)
    elif any(txt.startswith(h) for h in ['4.1 ', '4.2 ', '4.3 ', '4.4 ', '4.5 ', '4.6 ', '4.7 ', '5.1 ', '5.2 ']):
        format_heading2(p)
    elif any(txt.startswith(h) for h in ['4.4.1', '4.4.2', '4.4.3', '4.4.4', '4.4.5', '4.5.1', '4.5.2', '4.5.3']):
        format_heading3(p)
    elif txt.startswith('Table ') or txt.startswith('Figure '):
        format_caption(p)
    elif txt.startswith('•') or txt.startswith('\u2022'):
        format_bullet(p)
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

format_table(doc_out.tables[3]) # Table 4.1
format_table(doc_out.tables[4]) # Table 4.2
format_table(doc_out.tables[5]) # Table 5.1

# Save
doc_out.save(dst_file)
print("Successfully saved:", dst_file)
