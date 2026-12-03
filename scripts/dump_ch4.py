import docx

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_CH3_CORRECTED.docx')
in_ch4 = False
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'CHAPTER 4':
        in_ch4 = True
    elif p.text.strip() == 'CHAPTER 5':
        in_ch4 = False
        break
    if in_ch4:
        txt = p.text.encode('ascii', errors='replace').decode('ascii')
        has_img = any('graphic' in r._element.xml for r in p.runs)
        print(f"P{i:2d} (img={has_img}): {txt}\n")
