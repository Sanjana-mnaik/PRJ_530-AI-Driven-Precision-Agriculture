import docx

doc = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
for i, p in enumerate(doc.paragraphs):
    if p.style.name.startswith("Heading") or "caption" in p.style.name or "head" in p.style.name:
        print(f"P{i} [{p.style.name}]: {repr(p.text)}")
