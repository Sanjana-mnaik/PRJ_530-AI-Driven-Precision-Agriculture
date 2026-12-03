import pypdf

reader = pypdf.PdfReader(r'FINALREPORT\PART-C_KRISHIAI_FINAL.pdf')

figs = ['Figure 4.1', 'Figure 4.2', 'Figure 6.1', 'Figure 7.1', 'Figure 9.1', 'Figure 9.2',
        'Figure B.1', 'Figure B.2', 'Figure B.3', 'Figure B.4', 'Figure B.5', 'Figure B.6', 'Figure B.7', 'Figure B.8',
        'Figure C.1', 'Figure C.2', 'Figure C.3']

tbls = ['Table 1.1', 'Table 2.1', 'Table 3.1', 'Table 4.1', 'Table 4.2', 'Table 5.1',
        'Table 6.1', 'Table 6.2', 'Table 7.1', 'Table 8.1', 'Table 9.1', 'Table 9.2', 'Table 9.3', 'Table 9.4', 'Table 9.5',
        'Table C.1', 'Table C.2']

print('--- FIGURES IN PART-C_KRISHIAI_FINAL.pdf ---')
for f in figs:
    found = []
    for p_idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text()
        if f in txt:
            found.append(p_idx)
    print(f'{f:12s} found on pages: {found}')

print('\n--- TABLES IN PART-C_KRISHIAI_FINAL.pdf ---')
for tb in tbls:
    found = []
    for p_idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text()
        if tb in txt:
            found.append(p_idx)
    print(f'{tb:12s} found on pages: {found}')
