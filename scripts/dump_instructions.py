import docx

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

doc = docx.Document('FINALREPORT/Project Report Instructions.docx')
print("=== Project Report Instructions.docx ===")
for i, p in enumerate(doc.paragraphs):
    print(f"P{i:02d} [{p.style.name}]: {safe(p.text)}")
