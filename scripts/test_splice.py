import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Open source documents
doc_base = docx.Document('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx')
doc_ch4 = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx')

print("Base paras:", len(doc_base.paragraphs), "tables:", len(doc_base.tables))
print("Ch4 final paras:", len(doc_ch4.paragraphs), "tables:", len(doc_ch4.tables))

# Locate Ch4 and Ch6 in doc_base
base_c4 = [i for i, p in enumerate(doc_base.paragraphs) if 'CHAPTER 4' in p.text][0]
base_c6 = [i for i, p in enumerate(doc_base.paragraphs) if 'CHAPTER 6' in p.text][0]
print(f"doc_base: Ch4 starts at P{base_c4}, Ch6 starts at P{base_c6} (replacing {base_c6 - base_c4} paras)")

# Locate Ch4 and Ch6 in doc_ch4
src_c4 = [i for i, p in enumerate(doc_ch4.paragraphs) if 'CHAPTER 4' in p.text][0]
src_c6 = [i for i, p in enumerate(doc_ch4.paragraphs) if 'CHAPTER 6' in p.text][0]
print(f"doc_ch4: Ch4 starts at P{src_c4}, Ch6 starts at P{src_c6} ({src_c6 - src_c4} paras)")
