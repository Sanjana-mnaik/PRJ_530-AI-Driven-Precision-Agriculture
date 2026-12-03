import docx

doc = docx.Document('FINALREPORT/PART-B.docx')
for s_idx, sec in enumerate(doc.sections):
    print(f"Section {s_idx} Footer XML:")
    for p in sec.footer.paragraphs:
        print(p._element.xml)
