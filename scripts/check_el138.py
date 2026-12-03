import docx
from xml.etree import ElementTree as ET

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx')
body = doc._body._body
el = body[138]
print(ET.tostring(el, encoding='unicode'))
