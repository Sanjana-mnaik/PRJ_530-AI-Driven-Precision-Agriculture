import docx
from xml.etree import ElementTree as ET

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\FRIEND.docx')
for i in range(323, 338):
    p = doc.paragraphs[i]
    pPr = p._p.pPr
    pBdr = pPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pBdr') if pPr is not None else None
    has_bdr = pBdr is not None
    print(f"P{i} ({p.style.name}): text={p.text[:40]} | has_pBdr={has_bdr}")
    if has_bdr:
        print(f"   pBdr XML: {ET.tostring(pBdr, encoding='unicode')}")
