import docx

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

doc = docx.Document('FINALREPORT/Combined_Project_Report_Part_A_B_C (1).docx')
print(f"Total Paragraphs: {len(doc.paragraphs)}")
print(f"Total Tables: {len(doc.tables)}")
print(f"Total Sections: {len(doc.sections)}")

for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if any(k in txt.upper() for k in ['PART A', 'PART B', 'PART C', 'PART-A', 'PART-B', 'PART-C', 'CHAPTER 1', 'CHAPTER 2', 'CHAPTER 3', 'CHAPTER 4', 'CHAPTER 5', 'CHAPTER 6', 'CHAPTER 7', 'CHAPTER 8', 'CHAPTER 9', 'CHAPTER 10']):
        if len(txt) < 80:
            print(f"P{i:03d}: {safe(txt)}")
