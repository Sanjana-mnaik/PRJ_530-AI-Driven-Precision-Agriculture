# -*- coding: utf-8 -*-
"""
inspect_ch2_ch3_both.py
"""
import docx

def dump_ch2_ch3(path):
    print(f"\n==========================================")
    print(f"File: {path}")
    print(f"==========================================")
    doc = docx.Document(path)
    in_range = False
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if 'CHAPTER 2' in txt:
            in_range = True
        elif 'CHAPTER 4' in txt:
            in_range = False
            print(f"P{i:03d} [{p.style.name}] {repr(txt[:60])} (END OF RANGE)")
            break
        
        if in_range:
            safe = txt.encode('ascii', errors='replace').decode('ascii')
            if p.style.name.startswith('Heading') or any(safe.startswith(f"{c}.") for c in range(1, 10)) or safe.startswith("Table") or safe.startswith("Figure") or safe.startswith("CHAPTER"):
                print(f"P{i:03d} [{p.style.name}] {repr(safe[:75])}")

dump_ch2_ch3(r"c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_STAGE1_CORRECTED.docx")
dump_ch2_ch3(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx")
