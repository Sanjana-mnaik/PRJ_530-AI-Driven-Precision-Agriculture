# -*- coding: utf-8 -*-
"""
inspect_friend_ch1_ch3.py
"""
import docx

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")

def print_range(start, end, title):
    print(f"\n==========================================")
    print(f"=== {title} (P{start:03d} to P{end:03d}) ===")
    print(f"==========================================")
    for i in range(start, end):
        p = doc.paragraphs[i]
        txt = p.text.strip()
        if not txt:
            continue
        print(f"P{i:03d} [{p.style.name}] {repr(txt[:80])}")

print_range(94, 109, "CHAPTER 1")
print_range(109, 131, "CHAPTER 2")
print_range(131, 143, "CHAPTER 3")
print_range(143, 179, "CHAPTER 4")
print_range(179, 193, "CHAPTER 5")
print_range(193, 231, "CHAPTER 6")
