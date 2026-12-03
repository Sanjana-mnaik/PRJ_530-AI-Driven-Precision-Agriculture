import docx

doc = docx.Document('PART-B_KRISHIAI_FINAL.docx')
for i in [61, 62, 63, 64, 65]:
    p = doc.paragraphs[i]
    print(f"P{i:02d}: text={repr(p.text[:20])}, page_break_before={p.paragraph_format.page_break_before}")
