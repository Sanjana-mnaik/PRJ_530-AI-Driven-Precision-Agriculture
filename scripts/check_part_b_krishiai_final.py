import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\PART-B_KRISHIAI_FINAL.docx')
for i, p in enumerate(doc.paragraphs):
    print(f"P{i}: {p.text.strip()}")

print("\n--- Tables in PART-B_KRISHIAI_FINAL.docx ---")
for t_idx, tbl in enumerate(doc.tables):
    print(f"\nTable {t_idx} (rows={len(tbl.rows)}, cols={len(tbl.columns)}):")
    for r_idx, row in enumerate(tbl.rows):
        cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
        print(f"  Row {r_idx}: {cells}")
