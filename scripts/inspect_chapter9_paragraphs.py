import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
for i in range(120, 140):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        print(f'P{i}: {p.text[:90]}')
