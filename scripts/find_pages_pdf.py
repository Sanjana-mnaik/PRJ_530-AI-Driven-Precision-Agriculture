import pypdf
import os

pdf_path = r'c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_FINAL.pdf'
reader = pypdf.PdfReader(pdf_path)
print(f'Total pages in Part C PDF: {len(reader.pages)}')

targets = [
    'CHAPTER 1', 'INTRODUCTION',
    'CHAPTER 2', 'LITERATURE SURVEY',
    'CHAPTER 3', 'RESEARCH GAPS',
    'CHAPTER 4', 'PROPOSED METHODOLOGY',
    'CHAPTER 5', 'OBJECTIVES',
    'CHAPTER 6', 'SYSTEM DESIGN',
    'CHAPTER 7', 'TIMELINE FOR EXECUTION',
    'CHAPTER 8', 'OUTCOMES',
    'CHAPTER 9', 'RESULTS AND DISCUSSIONS',
    'CONCLUSION AND FUTURE WORK',
    'REFERENCES',
    'APPENDIX-A', 'APPENDIX - A', 'PSEUDOCODE',
    'APPENDIX-B', 'APPENDIX - B', 'SCREENSHOTS',
    'APPENDIX-C', 'APPENDIX - C', 'ENCLOSURES'
]

for p_num, page in enumerate(reader.pages, start=1):
    txt = page.extract_text()
    for t in targets:
        if t in txt.upper():
            print(f'Page {p_num:2d}: found target {t}')
