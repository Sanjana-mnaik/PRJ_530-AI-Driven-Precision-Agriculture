# -*- coding: utf-8 -*-
"""
inspect_ch2_pdf_pages.py
"""
import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_CH2_CORRECTED.pdf')
print(f"Total pages: {len(reader.pages)}")

for i, page in enumerate(reader.pages):
    txt = page.extract_text().strip()
    lines = [l.strip() for l in txt.split('\n') if l.strip()]
    first_line = lines[0] if lines else "EMPTY"
    second_line = lines[1] if len(lines) > 1 else ""
    last_line = lines[-1] if lines else "EMPTY"
    
    # Check if there is a heading on this page
    headings = [l for l in lines if any(l.startswith(k) for k in ['CHAPTER', 'APPENDIX', 'REFERENCES', 'CONCLUSION', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', 'Table', 'Figure'])]
    print(f"Page {i+1:02d} ({len(lines)} lines) | First: '{first_line[:40]}' | Last: '{last_line[:40]}' | Headings: {[h[:30] for h in headings[:3]]}")
