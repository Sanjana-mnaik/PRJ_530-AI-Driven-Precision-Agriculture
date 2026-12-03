import docx

doc_orig = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
doc_hum = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.docx")

print(f"{'Orig Idx':<8} | {'Orig W':<6} | {'Hum W':<6} | {'Diff':<6} | Orig Start -> Hum Start")
print("-" * 80)

# Note: doc_hum has 1 less paragraph because P32 ('Implementation') was deleted.
# Let's align them by tracking where P32 was.
hum_idx = 0
for orig_idx, p_orig in enumerate(doc_orig.paragraphs):
    if p_orig.text.strip() == "Implementation":
        print(f"{orig_idx:<8} | [DELETED 'Implementation' HEADING]")
        continue
    p_hum = doc_hum.paragraphs[hum_idx]
    w_orig = len(p_orig.text.split())
    w_hum = len(p_hum.text.split())
    diff = w_hum - w_orig
    if abs(diff) > 2:
        print(f"{orig_idx:<8} | {w_orig:<6} | {w_hum:<6} | {diff:<+6} | {p_orig.text[:30]} -> {p_hum.text[:30]}")
    hum_idx += 1
