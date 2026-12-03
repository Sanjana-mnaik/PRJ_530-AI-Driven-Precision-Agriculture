import pypdf

reader_orig = pypdf.PdfReader(r"c:\PRJ-530\p\KrishiAI_IEEE_Final.pdf")
reader_hum = pypdf.PdfReader(r"c:\PRJ-530\p\KrishiAI_IEEE_Humanized.pdf")

print("=== FINAL (5 pages) ===")
for i, page in enumerate(reader_orig.pages):
    txt = page.extract_text()
    first_line = txt.strip().split('\n')[0] if txt.strip() else "EMPTY"
    last_line = txt.strip().split('\n')[-1] if txt.strip() else "EMPTY"
    print(f"Page {i+1}: Start='{first_line[:40]}' | End='{last_line[-40:]}'")

print("\n=== HUMANIZED (6 pages) ===")
for i, page in enumerate(reader_hum.pages):
    txt = page.extract_text()
    first_line = txt.strip().split('\n')[0] if txt.strip() else "EMPTY"
    last_line = txt.strip().split('\n')[-1] if txt.strip() else "EMPTY"
    print(f"Page {i+1}: Start='{first_line[:40]}' | End='{last_line[-40:]}'")
