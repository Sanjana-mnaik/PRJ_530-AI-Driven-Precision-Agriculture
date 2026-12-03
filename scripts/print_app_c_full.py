import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL.pdf')
print('=== PAGE 43 FULL TEXT ===')
print(reader.pages[42].extract_text())
print('=== PAGE 44 FULL TEXT ===')
print(reader.pages[43].extract_text())
