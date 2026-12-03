import pypdf

pdf_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_APPENDIX_C_FINAL.pdf'
reader = pypdf.PdfReader(pdf_path)

for ch_num in range(1, 10):
    heading = f'CHAPTER {ch_num}'
    for p_idx, page in enumerate(reader.pages, start=1):
        lines = [line.strip() for line in (page.extract_text() or '').split('\n') if line.strip()]
        # Check if CHAPTER X is at the beginning of the page or standalone
        for l in lines[:5]:
            if l.startswith(f'CHAPTER {ch_num}'):
                print(f'Chapter {ch_num}: starts on Page {p_idx} (Header line: {l})')
                break

for app in ['CONCLUSION', 'REFERENCES', 'APPENDIX-A', 'APPENDIX-B', 'APPENDIX-C']:
    for p_idx, page in enumerate(reader.pages, start=1):
        lines = [line.strip() for line in (page.extract_text() or '').split('\n') if line.strip()]
        for l in lines[:5]:
            if app in l.upper():
                print(f'{app}: starts on Page {p_idx} (Header line: {l})')
                break
