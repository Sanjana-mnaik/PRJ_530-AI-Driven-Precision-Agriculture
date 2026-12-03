# -*- coding: utf-8 -*-
"""
inspect_all_elements.py
"""
import docx

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx")

print("=== PARAGRAPHS WITH DRAWINGS ===")
for i, p in enumerate(doc.paragraphs):
    if 'w:drawing' in p._p.xml:
        # Find caption text nearby
        prev_txt = doc.paragraphs[i-1].text.strip() if i > 0 else ""
        next_txt = doc.paragraphs[i+1].text.strip() if i+1 < len(doc.paragraphs) else ""
        print(f"P{i:03d} has drawing | prev: '{prev_txt[:40]}' | next: '{next_txt[:40]}'")

print("\n=== ALL TABLES IN KRISHIAI ===")
for i, t in enumerate(doc.tables):
    c00 = t.cell(0, 0).text.strip().replace('\n', ' ')
    print(f"Table {i:02d} ({len(t.rows)}r x {len(t.columns)}c): '{c00[:40]}'")
