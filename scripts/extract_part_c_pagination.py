import pypdf

reader = pypdf.PdfReader('FINALREPORT/PART-C_KRISHIAI_FINAL.pdf')
print(f"Total pages in Part C: {len(reader.pages)}")

chapters = [
    "CHAPTER 1", "CHAPTER 2", "CHAPTER 3", "CHAPTER 4", "CHAPTER 5",
    "CHAPTER 6", "CHAPTER 7", "CHAPTER 8", "CHAPTER 9",
    "CONCLUSION AND FUTURE WORK", "REFERENCES",
    "APPENDIX-A", "APPENDIX-B", "APPENDIX-C"
]

ch_pages = {}
for idx, page in enumerate(reader.pages):
    txt = page.extract_text() or ""
    for ch in chapters:
        if ch not in ch_pages and ch in txt:
            ch_pages[ch] = idx + 1 # 1-based page number

print("\n--- CHAPTER START PAGES IN PART C ---")
for ch, pg in ch_pages.items():
    print(f"{ch:<30} : Page {pg}")

print("\n--- TABLE LOCATIONS IN PART C ---")
tables = [
    "Table 1.1", "Table 2.1", "Table 3.1", "Table 4.1", "Table 4.2",
    "Table 5.1", "Table 6.1", "Table 6.2", "Table 7.1", "Table 8.1",
    "Table 9.1", "Table 9.2", "Table 9.3", "Table 9.4", "Table 9.5",
    "Table C.1"
]
tbl_pages = {}
for idx, page in enumerate(reader.pages):
    txt = page.extract_text() or ""
    for tbl in tables:
        if tbl not in tbl_pages and tbl in txt:
            tbl_pages[tbl] = idx + 1

for tbl, pg in tbl_pages.items():
    print(f"{tbl:<15} : Page {pg}")

print("\n--- FIGURE LOCATIONS IN PART C ---")
figures = [
    "Figure 4.1", "Figure 4.2", "Figure 6.1", "Figure 7.1",
    "Figure 9.1", "Figure 9.2",
    "Figure B.1", "Figure B.2", "Figure B.3", "Figure B.4",
    "Figure B.5", "Figure B.6", "Figure B.7", "Figure B.8",
    "Figure C.1", "Figure C.2", "Figure C.3"
]
fig_pages = {}
for idx, page in enumerate(reader.pages):
    txt = page.extract_text() or ""
    for fig in figures:
        if fig not in fig_pages and fig in txt:
            fig_pages[fig] = idx + 1

for fig, pg in fig_pages.items():
    print(f"{fig:<15} : Page {pg}")
