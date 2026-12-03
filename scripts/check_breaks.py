import docx

doc = docx.Document('FINALREPORT/PART-B.docx')
print("Total paragraphs:", len(doc.paragraphs))
for i, p in enumerate(doc.paragraphs):
    xml = p._element.xml
    if 'w:br' in xml and 'type="page"' in xml:
        print(f"P{i:02d} has page break: {p.text[:40]!r}")
