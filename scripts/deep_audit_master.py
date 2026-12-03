import sys, docx
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('FINALREPORT/PART-B.docx')
print(f"Total Paragraphs: {len(doc.paragraphs)}")
print(f"Total Tables: {len(doc.tables)}")

for idx, p in enumerate(doc.paragraphs):
    runs_info = [(r.text[:30], r.font.name, r.font.size.pt if r.font.size else None, r.bold, r.italic) for r in p.runs]
    print(f"P{idx:02d} | text={repr(p.text[:60])} | style={p.style.name} | align={p.alignment} | sp_bef={p.paragraph_format.space_before} | sp_aft={p.paragraph_format.space_after} | l_sp={p.paragraph_format.line_spacing} | runs={len(p.runs)}")

for t_idx, t in enumerate(doc.tables):
    print(f"\n--- Table {t_idx} ({len(t.rows)} rows x {len(t.columns)} cols) style={t.style.name} ---")
    for r_idx, row in enumerate(t.rows):
        cells_text = [c.text.strip().replace('\n', ' ') for c in row.cells]
        print(f"  Row {r_idx:02d}: {cells_text}")
