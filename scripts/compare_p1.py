import pypdf

reader_orig = pypdf.PdfReader(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.pdf")
reader_hum = pypdf.PdfReader(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.pdf")

print("Orig Page 1 character count:", len(reader_orig.pages[0].extract_text()))
print("Hum Page 1 character count:", len(reader_hum.pages[0].extract_text()))
print("Orig Page 1 word count:", len(reader_orig.pages[0].extract_text().split()))
print("Hum Page 1 word count:", len(reader_hum.pages[0].extract_text().split()))
