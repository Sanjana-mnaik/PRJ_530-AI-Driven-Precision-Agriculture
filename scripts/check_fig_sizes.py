import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
for i, p in enumerate(doc.paragraphs[120:135], start=120):
    for r in p.runs:
        for blip in r._element.xpath('.//a:blip'):
            extent = r._element.xpath('.//wp:extent')[0]
            cx = int(extent.get('cx')) / 914400
            cy = int(extent.get('cy')) / 914400
            print(f'P{i} image: {cx:.2f} in x {cy:.2f} in')
