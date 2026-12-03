import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx')
c8 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 8' in p.text][0]
c9 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 9' in p.text][0]

print(f"Chapter 8: P{c8} to P{c9} ({c9 - c8} paras)")
for i in range(c8, c9):
    p = d.paragraphs[i]
    print(f"P{i:03d} [{p.style.name}]: {repr(p.text[:75])}")
