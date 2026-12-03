import docx

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\FRIEND.docx')
with open(r'c:\PRJ-530\scripts\friend_appendix_full.txt', 'w', encoding='utf-8') as f:
    for i in range(322, 356):
        p = doc.paragraphs[i]
        align = str(p.alignment)
        r0 = p.runs[0] if p.runs else None
        fn = r0.font.name if r0 else None
        sz = r0.font.size.pt if r0 and r0.font.size else None
        b = r0.font.bold if r0 else None
        it = r0.font.italic if r0 else None
        f.write(f"P{i} [style={p.style.name}, align={align}, font={fn}, sz={sz}, bold={b}, italic={it}]:\n{p.text}\n\n")

print("Dumped paragraphs 322 to 355")
