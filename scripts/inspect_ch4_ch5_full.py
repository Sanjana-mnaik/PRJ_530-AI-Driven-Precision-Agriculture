import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx')
c4 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 4' in p.text][0]
c6 = [i for i, p in enumerate(d.paragraphs) if 'CHAPTER 6' in p.text][0]

print(f"=== PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx (P{c4} to P{c6}) ===")
for i in range(c4, c6):
    p = d.paragraphs[i]
    print(f"P{i:03d} [{p.style.name}]: {repr(p.text[:80])}")

print("\nTables in this document:")
for idx, tbl in enumerate(d.tables):
    txt0 = tbl.cell(0, 0).text.strip().replace('\n', ' ')[:40]
    print(f"Table {idx}: {len(tbl.rows)}x{len(tbl.columns)} - {repr(txt0)}")
