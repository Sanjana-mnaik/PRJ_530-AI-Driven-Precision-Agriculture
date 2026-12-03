# -*- coding: utf-8 -*-
"""
inspect_krishi_structure.py
"""
import docx

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx")

for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if not txt:
        continue
    # print if heading-like or caption
    if txt.startswith("CHAPTER") or txt.startswith("APPENDIX") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK"]:
        print(f"\n>>> P{i:03d} [CHAPTER]: '{txt}'")
    elif any(txt.startswith(f"{c}.") for c in range(1, 15)):
        if len(txt) < 100:
            print(f"    P{i:03d} [SEC]: '{txt}'")
    elif txt.startswith("Table ") or txt.startswith("Figure "):
        print(f"        P{i:03d} [CAP]: '{txt[:60]}'")
    elif txt.startswith("Algorithm ") or txt.startswith("1. Journal") or txt.startswith("2. Achieve") or txt.startswith("3. Similar") or txt.startswith("4. Mapp") or txt.startswith("5. Source") or txt.startswith("6. Exec") or txt.startswith("7. Setup"):
        print(f"    P{i:03d} [APP-SEC]: '{txt[:60]}'")
