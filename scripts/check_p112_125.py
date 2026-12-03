import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
for i in range(112, 126):
    print(f'P{i}: {doc.paragraphs[i].text[:80]}')
