import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\FRIEND.docx')
print('Total paragraphs in FRIEND.docx:', len(doc.paragraphs))
app_a_indices = []
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if 'APPENDIX' in txt.upper() or 'PSEUDOCODE' in txt.upper() or 'ALGORITHM' in txt.upper():
        print(f"P{i} ({p.style.name}): {txt[:100]}")
