import docx

doc = docx.Document('FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx')

for t_idx in [2, 3, 4, 5]:
    tbl = doc.tables[t_idx]
    print(f"\n--- TABLE {t_idx} ({len(tbl.rows)} rows x {len(tbl.columns)} cols) ---")
    # Col widths
    col_w = [c.width.pt if c.width else 0 for c in tbl.rows[0].cells]
    print(f"Col Widths (pt): {col_w}")
    # Alignments
    aligns = [c.paragraphs[0].alignment for c in tbl.rows[0].cells]
    print(f"Header Alignments: {aligns}")
    if len(tbl.rows) > 1:
        row1_aligns = [c.paragraphs[0].alignment for c in tbl.rows[1].cells]
        print(f"Row 1 Alignments: {row1_aligns}")
