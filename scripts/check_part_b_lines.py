import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

d_b = docx.Document('c:/PRJ-530/FINALREPORT/PART-B.docx')
t_b = d_b.tables[0]

row8_text = t_b.rows[8].cells[1].text
row9_text = t_b.rows[9].cells[1].text

print("=== PART B Row 8 Lines ===")
for line in row8_text.split('\n'):
    line_s = line.strip()
    if line_s:
        print("  PART-B Ch4:", repr(line_s))

print("\n=== PART B Row 9 Lines ===")
for line in row9_text.split('\n'):
    line_s = line.strip()
    if line_s:
        print("  PART-B Ch5:", repr(line_s))
