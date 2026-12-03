import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL.pdf')
print(f'Total pages in PART-C_KRISHIAI_FINAL.pdf: {len(reader.pages)}')

print('\n' + '='*50)
print('AUDIT 1: Table 1.1 Pagination (Pages 3, 4, 5)')
print('='*50)
for pno in [2, 3, 4]:
    text = reader.pages[pno].extract_text()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    print(f'--- PAGE {pno+1} ({len(lines)} lines) ---')
    print('First 3 lines:', lines[:3])
    print('Last 3 lines:', lines[-3:])

print('\n' + '='*50)
print('AUDIT 2: Table 9.1 Continuation (Pages 25, 26)')
print('='*50)
for pno in [24, 25]:
    text = reader.pages[pno].extract_text()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    print(f'--- PAGE {pno+1} ({len(lines)} lines) ---')
    print('First 3 lines:', lines[:3])
    print('Last 3 lines:', lines[-3:])

print('\n' + '='*50)
print('AUDIT 3 & 4: Table 9.3, Table 9.4, Table 9.5 (Pages 27, 28, 29, 30)')
print('='*50)
for pno in [26, 27, 28, 29]:
    text = reader.pages[pno].extract_text()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    print(f'--- PAGE {pno+1} ({len(lines)} lines) ---')
    print('First 3 lines:', lines[:3])
    print('Last 3 lines:', lines[-3:])

print('\n' + '='*50)
print('AUDIT 5: Appendix C (Pages 42, 43, 44)')
print('='*50)
for pno in range(41, len(reader.pages)):
    text = reader.pages[pno].extract_text()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    print(f'--- PAGE {pno+1} ({len(lines)} lines) ---')
    print('First 3 lines:', lines[:3])
    print('Last 3 lines:', lines[-3:])
