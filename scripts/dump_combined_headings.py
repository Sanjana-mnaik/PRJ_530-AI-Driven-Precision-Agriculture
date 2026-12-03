import docx

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

doc = docx.Document('FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx')
print(f"Total Paragraphs: {len(doc.paragraphs)}")

for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if p.style.name.startswith('Heading') or any(txt.startswith(x) for x in ['CHAPTER', 'Chapter', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.', 'APPENDIX', 'Appendix', 'REFERENCES', 'References', 'CONCLUSION']):
        if len(txt) < 100:
            print(f"P{i:03d} [{p.style.name:15s} | align={p.alignment}]: {safe(txt)}")
