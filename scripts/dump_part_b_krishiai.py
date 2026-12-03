import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d = docx.Document('c:/PRJ-530/FINALREPORT/PART-B_KRISHIAI_FINAL.docx')
print(f"Num paras: {len(d.paragraphs)}, Num tables: {len(d.tables)}")
for i, p in enumerate(d.paragraphs):
    if p.text.strip():
        print(f"P{i:03d} [{p.style.name}]: {repr(p.text.strip()[:80])}")
