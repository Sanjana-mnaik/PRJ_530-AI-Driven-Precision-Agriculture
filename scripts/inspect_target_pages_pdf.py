import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL.pdf')
print("Total Pages:", len(reader.pages))

target_pages = [3, 4, 25, 26, 27, 28, 29, 30, 42, 43, 44]

for pg_num in target_pages:
    if pg_num <= len(reader.pages):
        page = reader.pages[pg_num - 1]
        text = page.extract_text() or ""
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        print(f"\n==================== PAGE {pg_num} ====================")
        print("First 5 lines:")
        for l in lines[:5]:
            print("  ", l)
        print("Last 5 lines:")
        for l in lines[-5:]:
            print("  ", l)
