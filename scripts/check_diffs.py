import docx

doc_orig = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
doc_hum = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.docx")

print(f"{'Index':<6} | {'Orig Words':<10} | {'Hum Words':<10} | {'Diff':<6} | Snippet")
print("-" * 75)

for i, p_orig in enumerate(doc_orig.paragraphs):
    text_orig = p_orig.text.strip()
    w_orig = len(text_orig.split())
    # find corresponding in hum if possible
    # let's just inspect large diffs
    if w_orig > 10:
        # find matching paragraph in doc_hum
        match = None
        for p_hum in doc_hum.paragraphs:
            if p_hum.text.startswith(text_orig[:25]) or (len(p_hum.text)>25 and text_orig.startswith(p_hum.text[:25])):
                match = p_hum
                break
        if match:
            w_hum = len(match.text.split())
            diff = w_hum - w_orig
            if abs(diff) >= 5:
                print(f"{i:<6} | {w_orig:<10} | {w_hum:<10} | {diff:<+6} | {text_orig[:40]}...")
