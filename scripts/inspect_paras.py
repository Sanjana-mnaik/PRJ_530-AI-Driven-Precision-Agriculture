import docx

doc = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
print("Total paragraphs:", len(doc.paragraphs))
for i in range(28, 38):
    p = doc.paragraphs[i]
    print(f"P{i} [{p.style.name}]: {repr(p.text)}")
