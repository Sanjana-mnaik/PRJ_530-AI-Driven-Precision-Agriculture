import docx

doc = docx.Document('FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx')

# Let's inspect each table from Table 6 to 21
for t_idx in range(6, len(doc.tables)):
    tbl = doc.tables[t_idx]
    # find caption paragraph before this table
    # We can inspect the first row cells
    headers = [cell.text.strip().replace('\n', ' ') for cell in tbl.rows[0].cells]
    row1_cells = [cell.text.strip().replace('\n', ' ') for cell in tbl.rows[1].cells] if len(tbl.rows) > 1 else []
    print(f"\n--- TABLE {t_idx} ({len(tbl.rows)} rows x {len(tbl.columns)} cols) ---")
    print(f"Headers: {headers}")
    print(f"Sample Row 1: {row1_cells}")
