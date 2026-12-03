import docx

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL_CORRECTED.docx')
print(f"Total Paragraphs: {len(doc.paragraphs)}")

for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if any(txt.startswith(x) for x in ['CHAPTER', 'Chapter', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.', 'APPENDIX', 'Appendix', 'REFERENCES', 'References', 'CONCLUSION', 'Conclusion', 'A.', 'B.', 'C.', 'D.']):
        if len(txt) < 100:
            print(f"P{i:03d} [{p.style.name:15s}]: {safe(txt)}")
