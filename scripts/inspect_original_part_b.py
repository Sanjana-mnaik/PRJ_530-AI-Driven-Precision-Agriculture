import docx

doc = docx.Document('FINALREPORT/PART-B.docx')
print(f"Total Paragraphs: {len(doc.paragraphs)}")
print(f"Total Tables: {len(doc.tables)}")
print(f"Total Sections: {len(doc.sections)}")

print("\n--- FIRST 30 PARAGRAPHS ---")
for i, p in enumerate(doc.paragraphs[:30]):
    print(f"P{i:03d} [style={p.style.name}]: {repr(p.text)}")

print("\n--- ALL PARAGRAPHS WITH NON-EMPTY TEXT (Summary) ---")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if txt:
        if len(txt) > 80:
            txt_disp = txt[:75] + "..."
        else:
            txt_disp = txt
        print(f"P{i:03d} [{p.style.name:15s}]: {txt_disp}")
