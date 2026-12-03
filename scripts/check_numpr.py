import docx

doc = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
for i, p in enumerate(doc.paragraphs):
    numPr = p._p.xpath("./w:pPr/w:numPr")
    style_name = p.style.name
    if numPr:
        print(f"P{i} [{style_name}] has direct numPr: {p.text[:30]}")
    # Also check if the style itself has numPr
    # Or print pPr xml
