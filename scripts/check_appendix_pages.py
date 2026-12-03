import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL_CORRECTED.pdf')
for pno in range(35, len(reader.pages)):
    print(f'=== PAGE {pno+1} ===')
    lines = [l.strip() for l in reader.pages[pno].extract_text().splitlines() if l.strip()]
    print('Line count:', len(lines))
    print('First 2 lines:', lines[:2])
    print('Last 2 lines:', lines[-2:])
