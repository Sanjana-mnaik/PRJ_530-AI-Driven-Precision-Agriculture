# -*- coding: utf-8 -*-
"""
inspect_source_and_target_pages.py
"""

import docx

def main():
    doc_krishi = docx.Document(r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH2_CORRECTED.docx")
    print("=== PART-C_KRISHIAI_CH2_CORRECTED.docx ===")
    print(f"Total paragraphs: {len(doc_krishi.paragraphs)}")
    print(f"Total tables: {len(doc_krishi.tables)}")
    
    # Check sections and headers/footers in KrishiAI doc
    for i, s in enumerate(doc_krishi.sections):
        print(f"Section {i}: top={s.top_margin.inches:.2f}\", bottom={s.bottom_margin.inches:.2f}\", left={s.left_margin.inches:.2f}\", right={s.right_margin.inches:.2f}\"")
        for h in [s.header]:
            if h and h.paragraphs:
                print("  Header text:", [p.text.strip() for p in h.paragraphs if p.text.strip()])
        for f in [s.footer]:
            if f and f.paragraphs:
                print("  Footer text:", [p.text.strip() for p in f.paragraphs if p.text.strip()])

    # Check paragraph headings in KrishiAI doc
    print("\n--- KrishiAI Headings ---")
    for i, p in enumerate(doc_krishi.paragraphs):
        txt = p.text.strip()
        if txt.startswith("CHAPTER") or txt.startswith("APPENDIX") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK"]:
            print(f"P{i:03d} | Style: {p.style.name} | PB: {p.paragraph_format.page_break_before} | Text: {repr(txt)}")
            if i+1 < len(doc_krishi.paragraphs):
                p_next = doc_krishi.paragraphs[i+1]
                print(f"      Next P{i+1:03d} | Style: {p_next.style.name} | Text: {repr(p_next.text.strip())}")
        elif p.style.name.startswith("Heading"):
            print(f"P{i:03d} | Style: {p.style.name} | Text: {repr(txt[:50])}")

if __name__ == "__main__":
    main()
