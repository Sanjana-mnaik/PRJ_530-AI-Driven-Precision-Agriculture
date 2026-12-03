# -*- coding: utf-8 -*-
"""
inspect_friend_all_chapters.py
"""
import docx

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")

current_ch = None
for i in range(94, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    style = p.style.name
    txt = p.text.strip()
    if style == 'Heading 1':
        print(f"\n==========================================")
        print(f"P{i:03d} [Heading 1] {repr(txt)}")
        print(f"==========================================")
    elif style in ['Heading 2', 'Heading 3']:
        print(f"  P{i:03d} [{style}] {repr(txt)}")
    elif txt.startswith("Table ") or txt.startswith("Figure "):
        print(f"      CAPTION: {repr(txt[:60])}")
