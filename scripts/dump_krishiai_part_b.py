import docx

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

doc = docx.Document('FINALREPORT/PART-B_KRISHIAI_FINAL.docx')
print("=== PART-B_KRISHIAI_FINAL.docx ===")
print("Paragraphs:", len(doc.paragraphs))
print("Tables:", len(doc.tables))

for t_idx, tbl in enumerate(doc.tables):
    print(f"\n--- TABLE {t_idx} ({len(tbl.rows)} rows x {len(tbl.columns)} cols) ---")
    for r_idx, row in enumerate(tbl.rows[:10]):
        cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
        print(f"Row {r_idx:02d}: {safe(' | '.join(cells[:3]))}")
    if len(tbl.rows) > 10:
        print(f"... and {len(tbl.rows)-10} more rows")
