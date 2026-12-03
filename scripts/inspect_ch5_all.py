import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def inspect_ch5(path, name):
    print(f"=== {name} ===")
    d = docx.Document(path)
    found = False
    for i, p in enumerate(d.paragraphs):
        txt = p.text.strip()
        if 'OBJECTIVE' in txt.upper() or 'CHAPTER 5' in txt.upper() or '5.' in txt:
            print(f"  P{i:03d} [{p.style.name}]: {txt[:80]}")
            found = True
    if not found:
        print("  No paragraphs found matching.")

inspect_ch5('c:/PRJ-530/FINALREPORT/PART-B.docx', 'PART-B.docx')
inspect_ch5('c:/PRJ-530/FINALREPORT/PART-B_KRISHIAI_FINAL.docx', 'PART-B_KRISHIAI_FINAL.docx')
