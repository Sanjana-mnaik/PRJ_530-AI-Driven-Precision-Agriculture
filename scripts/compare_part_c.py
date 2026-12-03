import docx

doc1 = docx.Document(r'FINALREPORT\PART-C_KRISHIAI_FINAL.docx')
doc2 = docx.Document(r'FINALREPORT\PART-C.docx')

print(f'PART-C_KRISHIAI_FINAL.docx: paras={len(doc1.paragraphs)}, tables={len(doc1.tables)}')
print(f'PART-C.docx: paras={len(doc2.paragraphs)}, tables={len(doc2.tables)}')
