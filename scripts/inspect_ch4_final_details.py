import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx')

c4 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 4' in p.text][0]
c6 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 6' in p.text][0]

print(f"Ch4 to Ch6 range in PART-C_KRISHIAI_CH4_FINAL_CORRECTED: {c4} to {c6}")
for i in range(c4, c6):
    p = d.paragraphs[i]
    print(f"P{i:03d} [{p.style.name}]: {repr(p.text)}")
