import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL.pdf')
p43 = reader.pages[42].extract_text()
p44 = reader.pages[43].extract_text()
print('--- In Page 43: ---')
for row in ['Conference Paper Acceptance', 'Plagiarism Clearance Certificate', 'Project Implementation Repository', 'Automated Test Verification Log', 'SDG Sustainability Framework']:
    print(f'{row}: in P43? {row in p43}, in P44? {row in p44}')
