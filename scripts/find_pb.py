import docx

doc = docx.Document('PART-B_KRISHIAI_FINAL.docx')
for i, p in enumerate(doc.paragraphs):
    xml = p._element.xml
    if 'w:br' in xml and 'type="page"' in xml:
        print(f"P{i:02d} has page break: {repr(p.text[:30])}")
