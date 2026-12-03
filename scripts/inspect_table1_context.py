import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
for i, p in enumerate(doc.paragraphs[:25]):
    print(f'P{i}: {p.text[:80]}')
