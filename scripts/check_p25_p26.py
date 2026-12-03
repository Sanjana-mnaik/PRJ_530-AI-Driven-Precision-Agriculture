import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL_CORRECTED.pdf')
print('=== PAGE 25 ===')
print(reader.pages[24].extract_text())
print('=== PAGE 26 ===')
print(reader.pages[25].extract_text())
