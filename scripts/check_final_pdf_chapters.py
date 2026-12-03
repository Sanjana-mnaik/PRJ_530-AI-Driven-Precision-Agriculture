import pypdf

pdf_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_APPENDIX_C_FINAL.pdf'
reader = pypdf.PdfReader(pdf_path)
print(f'Total pages in KRISHIAI_PART_C_APPENDIX_C_FINAL.pdf: {len(reader.pages)}')

# Check chapter starting pages
chapters = [
    'CHAPTER 1', 'CHAPTER 2', 'CHAPTER 3', 'CHAPTER 4', 'CHAPTER 5',
    'CHAPTER 6', 'CHAPTER 7', 'CHAPTER 8', 'CHAPTER 9',
    'CONCLUSION AND FUTURE WORK', 'REFERENCES',
    'APPENDIX-A', 'APPENDIX-B', 'APPENDIX-C'
]

for ch in chapters:
    for p_idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text() or ''
        if ch in txt.upper():
            print(f'{ch:30s} found on page {p_idx}')
            break
