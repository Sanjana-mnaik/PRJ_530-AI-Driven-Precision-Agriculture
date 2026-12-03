import docx, sys

sys.stdout.reconfigure(encoding='utf-8')
doc = docx.Document('c:/PRJ-530/FINALREPORT/FRIEND.docx')
for i, p in enumerate(doc.paragraphs):
    if 'CHAPTER' in p.text.upper():
        print(f"P{i:03d} [{p.style.name}]: {repr(p.text)}")
        if i+1 < len(doc.paragraphs):
            print(f"  Next P{i+1:03d} [{doc.paragraphs[i+1].style.name}]: {repr(doc.paragraphs[i+1].text)}")
