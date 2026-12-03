import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL_CORRECTED.pdf')
for pno in [26, 27, 28, 29]:
    print(f'=== PAGE {pno+1} ===')
    print(reader.pages[pno].extract_text())
