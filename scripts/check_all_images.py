import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
print('=== ALL IMAGES IN DOCUMENT ===')
img_idx = 0
for i, p in enumerate(doc.paragraphs):
    for r in p.runs:
        for blip in r._element.xpath('.//a:blip'):
            extent = r._element.xpath('.//wp:extent')[0]
            cx = int(extent.get('cx')) / 914400
            cy = int(extent.get('cy')) / 914400
            nxt = doc.paragraphs[i+1].text if i+1 < len(doc.paragraphs) else ''
            print(f'Img {img_idx} at P{i}: {cx:.2f}\" W x {cy:.2f}\" H | Caption/Next: {nxt[:60]}')
            img_idx += 1
