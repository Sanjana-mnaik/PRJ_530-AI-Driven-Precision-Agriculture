import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx')
c6 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 6' in p.text][0]
c8 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 8' in p.text][0]

for i in range(c6, c8):
    p = d.paragraphs[i]
    print(f"P{i:03d} [{p.style.name}]: {repr(p.text)}")
