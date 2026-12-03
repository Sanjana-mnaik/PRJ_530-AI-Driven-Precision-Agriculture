import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx')
body = d._body._body

c8_elem = None
ref_elem = None

for i, child in enumerate(body):
    if child.tag.endswith('p'):
        p = docx.text.paragraph.Paragraph(child, d)
        if 'CHAPTER 8' in p.text and c8_elem is None:
            c8_elem = i
        elif 'REFERENCES' in p.text and ref_elem is None:
            ref_elem = i

c8_p = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 8' in p.text][0]
ref_p = [i for i, p in enumerate(d.paragraphs) if 'REFERENCES' in p.text][0]

print(f"Ch8 starts at body element [{c8_elem}], paragraph P{c8_p}")
print(f"REFERENCES starts at body element [{ref_elem}], paragraph P{ref_p}")
print(f"Elements to update: {ref_elem - c8_elem} elements")
print(f"Paragraphs in range: {ref_p - c8_p} paras")
