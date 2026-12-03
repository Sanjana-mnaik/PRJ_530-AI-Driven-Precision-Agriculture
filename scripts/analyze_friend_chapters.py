import docx

ref_path = 'FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx'
doc = docx.Document(ref_path)

# Let's map paragraphs by chapter in Part C (P094 onwards)
chapters = []
current_ch = None

for i in range(94, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    txt = p.text.strip()
    if txt.startswith("CHAPTER") or txt.startswith("APPENDIX") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK"]:
        if current_ch:
            chapters.append(current_ch)
        current_ch = {
            "name": txt,
            "start_p": i,
            "paras": [],
            "tables": []
        }
    elif current_ch:
        current_ch["paras"].append((i, txt))

if current_ch:
    chapters.append(current_ch)

print(f"Total Chapters/Sections in Part C: {len(chapters)}")
for ch in chapters:
    p_count = len(ch["paras"])
    word_count = sum(len(txt.split()) for _, txt in ch["paras"])
    first_few = [txt[:50] for _, txt in ch["paras"][:3] if txt]
    print(f"\n{ch['name']} (starts P{ch['start_p']:03d}) | {p_count} paras | ~{word_count} words")
    print(f"   Headings/First paras: {first_few}")
