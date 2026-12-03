import docx
from docx.shared import Inches

test_doc = docx.Document()
p = test_doc.add_paragraph("Hello")
p_img = test_doc.add_paragraph()
r = p_img.add_run()
r.add_picture(r'c:\PRJ-530\apendixC\acceptance mail proof.png', width=Inches(6.0))

# Check rels
print("Related parts count:", len(test_doc.part.related_parts))
for rid, part in test_doc.part.related_parts.items():
    print(f"Rel {rid}: {part.partname}")

test_doc.save(r'c:\PRJ-530\scripts\test_pic_save.docx')
print("Successfully saved test_pic_save.docx")
