import docx, sys

sys.stdout.reconfigure(encoding='utf-8')
doc1 = docx.Document('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx')
doc2 = docx.Document('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.docx')

# Table 2.1 is table index 1, Table 3.1 is table index 2 in both docs
for t_idx, name in [(1, 'Table 2.1'), (2, 'Table 3.1')]:
    t1 = doc1.tables[t_idx]
    t2 = doc2.tables[t_idx]
    print(f"\nChecking {name}:")
    print(f"  Rows: doc1={len(t1.rows)}, doc2={len(t2.rows)}")
    print(f"  Cols: doc1={len(t1.columns)}, doc2={len(t2.columns)}")
    diffs = 0
    for r in range(len(t1.rows)):
        for c in range(len(t1.columns)):
            c1 = t1.cell(r, c).text.strip()
            c2 = t2.cell(r, c).text.strip()
            if c1 != c2:
                print(f"  Diff at ({r},{c}): {repr(c1[:30])} vs {repr(c2[:30])}")
                diffs += 1
    if diffs == 0:
        print(f"  {name} matches 100% perfectly!")
