import docx

doc = docx.Document('PART-B_KRISHIAI_FINAL.docx')
for idx, child in enumerate(doc.element.body):
    tag = child.tag.split('}')[-1]
    if tag == 'p':
        txt = child.text.strip()
        print(f"{idx}: P - {txt[:30]!r}")
    elif tag == 'tbl':
        tbl = docx.table.Table(child, doc)
        print(f"{idx}: TBL - {len(tbl.rows)} rows x {len(tbl.columns)} cols")
