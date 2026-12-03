import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_REFERENCES_APPENDIX_A_CORRECTED.docx')
body = doc._body._body

for idx in [253, 257, 265]:
    el = body[idx]
    blips = el.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
    for b in blips:
        rId = b.attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
        target = doc.part.related_parts[rId].partname if rId in doc.part.related_parts else 'unknown'
        print(f"EL[{idx}]: rId={rId}, target={target}")
