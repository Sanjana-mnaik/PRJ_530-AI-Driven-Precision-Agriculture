# -*- coding: utf-8 -*-
"""
inspect_ch3_doc.py
"""
import docx

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH3_CORRECTED.docx")
in_ch2_3 = False
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if 'CHAPTER 2' in txt:
        in_ch2_3 = True
    elif 'CHAPTER 4' in txt:
        in_ch2_3 = False
        print(f"P{i:03d} [{p.style.name}] {repr(txt[:60])} (END OF RANGE)")
        break
    if in_ch2_3:
        if p.style.name.startswith('Heading') or any(txt.startswith(f"{c}.") for c in range(1, 10)) or txt.startswith("Table") or txt.startswith("CHAPTER"):
            print(f"P{i:03d} [{p.style.name}] {repr(txt[:75])}")
