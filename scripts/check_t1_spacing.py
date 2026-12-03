import docx
from docx.shared import Pt

doc = docx.Document('PART-B_KRISHIAI_FINAL.docx')
t1 = doc.tables[1]
print("Table 1 rows:", len(t1.rows))
for r in t1.rows:
    for c in r.cells:
        for p in c.paragraphs:
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.0
            for run in p.runs:
                run.font.size = Pt(10)

doc.save('PART-B_KRISHIAI_FINAL.docx')
print("Successfully adjusted Table 1 padding.")
