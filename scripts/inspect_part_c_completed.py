import docx

doc = docx.Document('report/PART-C_COMPLETED.docx')
print("Total paragraphs in report/PART-C_COMPLETED.docx:", len(doc.paragraphs))
print("Total tables:", len(doc.tables))
print("Total sections:", len(doc.sections))

for idx, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if not txt:
        continue
    if any(txt.startswith(f"CHAPTER") or txt.startswith(f"APPENDIX") or txt in ["REFERENCES", "CONCLUSION AND FUTURE WORK"] or txt.startswith(f"{i}.") for i in range(1, 15)):
        if len(txt) < 80:
            print(f"P{idx:03d}: {txt}")
