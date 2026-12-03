import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
print(f'Total paragraphs: {len(doc.paragraphs)}')
print(f'Total tables: {len(doc.tables)}')

for i, p in enumerate(doc.paragraphs):
    for r in p.runs:
        if 'graphic' in r._element.xml:
            nxt = doc.paragraphs[i+1].text if i+1 < len(doc.paragraphs) else ''
            print(f'P{i} [Image] -> Caption: {nxt[:80]}')
