import docx

doc = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
for i in [9, 10, 14, 15, 16, 23, 25, 31, 35, 41, 68, 70, 71, 74, 81, 85, 87, 89]:
    p = doc.paragraphs[i]
    pPr = p._p.xpath("./w:pPr")
    spacing = pPr[0].xpath("./w:spacing") if pPr else None
    sp_str = spacing[0].attrib if spacing else "None"
    print(f"P{i} [{p.style.name}]: space={sp_str} | text={repr(p.text[:30])}")
