import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\FRIEND.docx')
with open(r'c:\PRJ-530\scripts\friend_appendix.txt', 'w', encoding='utf-8') as f:
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if any(k in txt.upper() for k in ['APPENDIX', 'PSEUDOCODE', 'ALGORITHM A', 'ALGORITHM 1']):
            f.write(f"P{i} ({p.style.name}): {txt}\n")
    # Also check tables
    for i, tbl in enumerate(doc.tables):
        if len(tbl.rows) > 0:
            row0 = [c.text.strip().replace('\n', ' ') for c in tbl.rows[0].cells]
            f.write(f"Table {i}: rows={len(tbl.rows)} cols={len(tbl.columns)} header={row0[:3]}\n")

print("Dumped friend appendix to friend_appendix.txt")
