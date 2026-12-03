import docx

doc = docx.Document('report/PART-C_COMPLETED.docx')

print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")

# Let's inspect where chapters start and summarize them
ch_indices = []
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if txt.startswith("CHAPTER-") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK", "APPENDIX-A", "APPENDIX-B", "APPENDIX-C"]:
        ch_indices.append((i, txt))

for idx, (p_idx, title) in enumerate(ch_indices):
    end_p = ch_indices[idx+1][0] if idx+1 < len(ch_indices) else len(doc.paragraphs)
    words = sum(len(doc.paragraphs[j].text.split()) for j in range(p_idx, end_p))
    print(f"{title} (P{p_idx} to P{end_p}) | {end_p - p_idx} paras | {words} words")
