import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx')
c4 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 4' in p.text][0]
c6 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 6' in p.text][0]

print(f"Total paragraphs in Ch4-Ch5: {c6 - c4}")
for idx in range(c4, c6):
    p = d.paragraphs[idx]
    has_dwg = 'w:drawing' in p._p.xml
    print(f"P{idx:03d} (dwg={has_dwg}): {repr(p.text[:65])}")
