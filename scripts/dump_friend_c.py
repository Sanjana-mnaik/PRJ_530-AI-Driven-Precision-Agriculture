import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\FRIEND.docx')
with open(r'c:\PRJ-530\scripts\friend_app_c.txt', 'w', encoding='utf-8') as f:
    for i in range(389, len(doc.paragraphs)):
        p = doc.paragraphs[i]
        f.write(f"P{i} ({p.style.name}): {p.text}\n")

print("Dumped FRIEND.docx Appendix C.")
