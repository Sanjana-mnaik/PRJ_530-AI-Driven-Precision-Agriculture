import docx
import sys

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
found = []
for p in doc.paragraphs:
    if '0.9075' in p.text:
        found.append(p.text)
for tbl in doc.tables:
    for row in tbl.rows:
        for cell in row.cells:
            if '0.9075' in cell.text:
                found.append(cell.text.replace('\n', ' '))

print(f"Total occurrences of 0.9075: {len(found)}")
for f in set(found):
    print("MATCH:", f[:100].encode('ascii', errors='replace').decode('ascii'))
