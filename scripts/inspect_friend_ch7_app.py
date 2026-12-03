# -*- coding: utf-8 -*-
"""
inspect_friend_ch7_app.py
"""
import docx

doc = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")

def print_range(start, end, title):
    print(f"\n==========================================")
    print(f"=== {title} (P{start:03d} to P{end:03d}) ===")
    print(f"==========================================")
    for i in range(start, min(end, len(doc.paragraphs))):
        p = doc.paragraphs[i]
        txt = p.text.strip()
        if not txt:
            continue
        safe_txt = txt.encode('ascii', errors='replace').decode('ascii')
        print(f"P{i:03d} [{p.style.name}] {repr(safe_txt[:80])}")

print_range(231, 238, "CHAPTER 7")
print_range(238, 252, "CHAPTER 8")
print_range(252, 280, "CHAPTER 9")
print_range(280, 299, "CONCLUSION AND FUTURE WORK")
print_range(299, 323, "REFERENCES")
print_range(323, 355, "APPENDIX A")
print_range(355, 390, "APPENDIX B")
print_range(390, len(doc.paragraphs), "APPENDIX C")
