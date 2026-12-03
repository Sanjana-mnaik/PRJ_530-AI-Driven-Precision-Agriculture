# -*- coding: utf-8 -*-
"""
diff_ch2_ch3.py
"""
import docx

doc1 = docx.Document(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx")
doc2 = docx.Document(r"c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_STAGE1_CORRECTED.docx")

def get_ch2_ch3_paras(doc):
    paras = []
    in_range = False
    for p in doc.paragraphs:
        txt = p.text.strip()
        if 'CHAPTER 2' in txt:
            in_range = True
        elif 'CHAPTER 4' in txt:
            break
        if in_range:
            paras.append(p)
    return paras

p1 = get_ch2_ch3_paras(doc1)
p2 = get_ch2_ch3_paras(doc2)

print(f"doc1 (CH4 final) Ch2-3 paras: {len(p1)}")
print(f"doc2 (Stage 1) Ch2-3 paras: {len(p2)}")

for idx, (a, b) in enumerate(zip(p1, p2)):
    txt_a = a.text.strip()
    txt_b = b.text.strip()
    if txt_a != txt_b:
        print(f"\nDiff at {idx}:")
        print(f"  doc1: [{a.style.name}] {repr(txt_a[:60])}")
        print(f"  doc2: [{b.style.name}] {repr(txt_b[:60])}")
