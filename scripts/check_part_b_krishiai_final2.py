import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\PART-B_KRISHIAI_FINAL.docx')
with open(r'c:\PRJ-530\scripts\part_b_krishiai_final_dump.txt', 'w', encoding='utf-8') as f:
    for i, p in enumerate(doc.paragraphs):
        f.write(f"P{i}: {p.text.strip()}\n")

    f.write("\n--- Tables in PART-B_KRISHIAI_FINAL.docx ---\n")
    for t_idx, tbl in enumerate(doc.tables):
        f.write(f"\nTable {t_idx} (rows={len(tbl.rows)}, cols={len(tbl.columns)}):\n")
        for r_idx, row in enumerate(tbl.rows):
            cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
            f.write(f"  Row {r_idx}: {cells}\n")

print("Dumped PART-B_KRISHIAI_FINAL.docx to file.")
