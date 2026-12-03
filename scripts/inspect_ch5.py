import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
in_ch5 = False
for i, p in enumerate(doc.paragraphs):
    if 'CHAPTER 5' in p.text.upper():
        in_ch5 = True
    elif 'CHAPTER 6' in p.text.upper():
        in_ch5 = False
    if in_ch5 and p.text.strip():
        txt = p.text.encode('ascii', errors='replace').decode('ascii')
        print(f"{i:3d}: {txt}")
