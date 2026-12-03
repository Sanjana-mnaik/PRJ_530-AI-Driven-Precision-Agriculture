import docx

doc_orig = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
doc_hum = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.docx")

# Align paragraphs
hum_paras = list(doc_hum.paragraphs)
hum_idx = 0
for orig_idx, po in enumerate(doc_orig.paragraphs):
    if po.text.strip() == "Implementation":
        continue
    ph = hum_paras[hum_idx]
    diff = len(ph.text) - len(po.text)
    if abs(diff) > 20:
        print(f"P{orig_idx:02d} (hum P{hum_idx:02d}): orig={len(po.text)} hum={len(ph.text)} diff={diff:+d} | {po.text[:35]}...")
    hum_idx += 1
