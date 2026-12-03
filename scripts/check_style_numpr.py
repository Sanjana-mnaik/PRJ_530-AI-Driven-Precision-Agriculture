import docx

doc = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
for s in doc.styles:
    if "Heading" in s.name or "caption" in s.name:
        xml = s._element.xml
        if "numPr" in xml:
            print(f"Style '{s.name}' has numPr!")
