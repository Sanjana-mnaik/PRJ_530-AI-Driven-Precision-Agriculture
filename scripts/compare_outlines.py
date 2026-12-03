# -*- coding: utf-8 -*-
"""
compare_outlines.py
"""
import docx

doc_f = docx.Document(r"c:\PRJ-530\FINALREPORT\FRIEND.docx")
doc_k = docx.Document(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx")

print("=== FRIEND.docx Part C Outline ===")
for i in range(94, len(doc_f.paragraphs)):
    p = doc_f.paragraphs[i]
    style = p.style.name
    txt = p.text.strip()
    if style in ['Heading 1', 'Heading 2', 'Heading 3']:
        first_line = txt.split('\n')[0]
        second_line = txt.split('\n')[1] if '\n' in txt else ''
        print(f"[{style}] {first_line} {('- ' + second_line) if second_line else ''}")

print("\n=== KrishiAI Current Outline ===")
for i, p in enumerate(doc_k.paragraphs):
    txt = p.text.strip()
    if txt.startswith("CHAPTER") or txt.startswith("APPENDIX") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK"]:
        next_t = doc_k.paragraphs[i+1].text.strip() if i+1 < len(doc_k.paragraphs) else ""
        print(f"[CHAPTER] {txt} - {next_t}")
    elif any(txt.startswith(f"{c}.") for c in range(1, 15)):
        # Check if it looks like a heading
        if len(txt) < 80 and not txt.endswith('.'):
            print(f"  [HEADING] {txt}")
        elif len(txt) < 80 and any(txt.startswith(f"{c}.{s}") for c in range(1, 10) for s in range(1, 10)):
            print(f"  [HEADING] {txt}")
