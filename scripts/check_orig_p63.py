import docx

doc = docx.Document('FINALREPORT/PART-B.docx')
for i in [60, 61, 62, 63, 64]:
    p = doc.paragraphs[i]
    print(f"P{i:02d}: text={repr(p.text[:20])}")
    print("  XML:", p._element.xml)
