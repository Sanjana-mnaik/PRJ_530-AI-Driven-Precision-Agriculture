import docx

doc = docx.Document('PART-B_KRISHIAI_FINAL.docx')
for i in [60, 61, 62, 63, 64]:
    p = doc.paragraphs[i]
    print(f"P{i}: len_runs={len(p.runs)}, xml={p._element.xml}")
