# -*- coding: utf-8 -*-
"""
verify_stage1_pages.py
"""
import pypdf

reader = pypdf.PdfReader('FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.pdf')
print(f"=== STAGE 1 PDF AUDIT (Total Pages: {len(reader.pages)}) ===")

keywords = [
    'CHAPTER 1', 'CHAPTER 2', 'CHAPTER 3', 'CHAPTER 4', 'CHAPTER 5',
    'CHAPTER 6', 'CHAPTER 7', 'CHAPTER 8', 'CHAPTER 9',
    'CONCLUSION AND FUTURE WORK', 'REFERENCES',
    'APPENDIX-A', 'APPENDIX-B', 'APPENDIX-C'
]

for i, page in enumerate(reader.pages):
    txt = page.extract_text()
    found = [kw for kw in keywords if kw in txt]
    if found:
        print(f"Page {i+1:02d}: Contains {found}")
