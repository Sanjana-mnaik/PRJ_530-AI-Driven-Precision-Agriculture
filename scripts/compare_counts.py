import docx

doc_orig = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx")
doc_hum = docx.Document(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.docx")

words_orig = sum(len(p.text.split()) for p in doc_orig.paragraphs)
words_hum = sum(len(p.text.split()) for p in doc_hum.paragraphs)

print(f"Original word count: {words_orig}")
print(f"Humanized word count: {words_hum}")
print(f"Difference: +{words_hum - words_orig} words")
