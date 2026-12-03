import docx

doc = docx.Document('FINALREPORT/PART-B.docx')
for i, sec in enumerate(doc.sections):
    print(f"Section {i}:")
    for hp in sec.header.paragraphs:
        print("  Header p:", hp.text, hp._element.xml)
    for fp in sec.footer.paragraphs:
        print("  Footer p:", fp.text, fp._element.xml)
