import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
for i in range(195, len(doc.paragraphs)):
    print(f'P{i}: {doc.paragraphs[i].text[:80]}')
