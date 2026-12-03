import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
p = doc.paragraphs[124]
for r in p.runs:
    for blip in r._element.xpath('.//a:blip'):
        rId = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
        part = doc.part.related_parts[rId]
        print(f'P124 rId: {rId}, partname: {part.partname}')
