import docx

def safe(s):
    return s.encode('ascii', 'backslashreplace').decode('ascii')

doc = docx.Document('FINALREPORT/PART-B.docx')
print("=== TABLE 0 (Table of Contents) ===")
for r_idx, r in enumerate(doc.tables[0].rows):
    cells = [c.text.strip().replace('\n', ' ') for c in r.cells]
    print(f"Row {r_idx:02d}: {safe(' | '.join(cells))}")

print("\n=== TABLE 1 (List of Tables) ===")
for r_idx, r in enumerate(doc.tables[1].rows):
    cells = [c.text.strip().replace('\n', ' ') for c in r.cells]
    print(f"Row {r_idx:02d}: {safe(' | '.join(cells))}")

print("\n=== TABLE 2 (Abbreviations - first 15 & last 5) ===")
for r_idx, r in enumerate(doc.tables[2].rows[:15]):
    cells = [c.text.strip().replace('\n', ' ') for c in r.cells]
    print(f"Row {r_idx:02d}: {safe(' | '.join(cells))}")
print("...")
for r_idx, r in enumerate(doc.tables[2].rows[-5:], start=len(doc.tables[2].rows)-5):
    cells = [c.text.strip().replace('\n', ' ') for c in r.cells]
    print(f"Row {r_idx:02d}: {safe(' | '.join(cells))}")
