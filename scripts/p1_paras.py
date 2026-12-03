import docx

doc_orig = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
doc_hum = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.docx")

for i in [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]:
    po = doc_orig.paragraphs[i]
    ph = doc_hum.paragraphs[i]
    print(f"P{i:02d}: orig={len(po.text):4d} chars ({len(po.text.split()):3d} w) | hum={len(ph.text):4d} chars ({len(ph.text.split()):3d} w) | diff={len(ph.text)-len(po.text):+d} chars")
