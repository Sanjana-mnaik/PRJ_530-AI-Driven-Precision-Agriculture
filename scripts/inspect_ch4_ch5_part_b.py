import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def inspect_doc(name, path):
    print(f"================== {name} ({path}) ==================")
    d = docx.Document(path)
    t = d.tables[0] # TOC table
    for r_idx, row in enumerate(t.rows):
        txt = " | ".join([c.text.strip().replace('\n', ' // ') for c in row.cells if c.text.strip()])
        if any(k in txt.upper() for k in ['CHAPTER 4', 'CHAPTER 5', 'PROPOSED METHODOLOGY', 'OBJECTIVE', '4.', '5.']):
            print(f"  TOC Row {r_idx:02d}: {txt}")
    
    print("\n  Headings in document body:")
    for p_idx, p in enumerate(d.paragraphs):
        txt = p.text.strip()
        if any(txt.upper().startswith(k) for k in ['CHAPTER 4', 'CHAPTER 5', '4.', '5.', '4 ', '5 ']):
            print(f"    P{p_idx:03d} [{p.style.name}]: {txt}")

inspect_doc("PART-B (Faculty Template)", "c:/PRJ-530/FINALREPORT/PART-B.docx")
inspect_doc("PART-B_KRISHIAI_FINAL", "c:/PRJ-530/FINALREPORT/PART-B_KRISHIAI_FINAL.docx")
