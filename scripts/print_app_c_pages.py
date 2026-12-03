import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL.pdf')
for pno in [41, 42, 43]:
    print(f'=== PAGE {pno+1} ===')
    print(reader.pages[pno].extract_text()[:600])
