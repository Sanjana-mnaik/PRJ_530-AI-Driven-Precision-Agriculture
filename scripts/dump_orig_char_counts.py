import docx

doc = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
for i, p in enumerate(doc.paragraphs):
    if len(p.text.strip()) > 30 and not p.text.startswith("TABLE") and not p.text.startswith("["):
        print(f"P{i:02d} ({len(p.text):4d} chars): {p.text[:60]}...")
