import os, docx

docs_to_check = [
    r'c:\PRJ-530\FINALREPORT\PART-C_CONTENT.docx',
    r'c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_FINAL.docx',
    r'c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_FINAL_CORRECTED.docx',
    r'c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_FINAL_BACKUP.docx',
    r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_STAGE1_CORRECTED.docx',
    r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx'
]

for d_path in docs_to_check:
    if not os.path.exists(d_path):
        continue
    doc = docx.Document(d_path)
    print(f"=== {os.path.basename(d_path)} ===")
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if 'C.4' in txt or 'SDG' in txt.upper() and 'APPENDIX' in p.text.upper():
            print(f"  P{i}: {txt[:80]}")
    for i, tbl in enumerate(doc.tables):
        if len(tbl.rows) > 0:
            h = [c.text.strip().replace('\n', ' ') for c in tbl.rows[0].cells]
            if any('SDG' in c for c in h):
                print(f"  Table {i}: rows={len(tbl.rows)} cols={len(tbl.columns)} header={h}")
