import pypdf

reader = pypdf.PdfReader(r'FINALREPORT\PART-C_KRISHIAI_FINAL.pdf')
for p in [40, 41, 42, 43, 44]:
    print(f'=== PAGE {p+1} ===')
    txt = reader.pages[p].extract_text()
    print(txt[:300])
    print('...\n' + txt[-200:])
