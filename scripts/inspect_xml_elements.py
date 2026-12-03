import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def inspect_body_range(doc_path, label):
    d = docx.Document(doc_path)
    body = d._body._body
    print(f"\n==================== {label} ====================")
    in_range = False
    count = 0
    for idx, child in enumerate(body):
        tag = child.tag.split('}')[-1]
        text = ""
        if tag == 'p':
            p = docx.text.paragraph.Paragraph(child, d)
            text = repr(p.text[:50])
            if 'CHAPTER 4' in p.text:
                in_range = True
            elif 'CHAPTER 6' in p.text:
                in_range = False
        elif tag == 'tbl':
            tbl = docx.table.Table(child, d)
            text = f"TABLE {len(tbl.rows)}x{len(tbl.columns)} - {repr(tbl.cell(0, 0).text.strip().replace(chr(10), ' ')[:30])}"
        
        if in_range:
            count += 1
            has_dwg = 'w:drawing' in child.xml
            print(f"[{idx:03d}] <{tag}> (dwg={has_dwg}): {text}")
    print(f"Total elements in range: {count}")

inspect_body_range('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx', 'KRISHIAI_PART_C_CH2_CH3_CORRECTED')
inspect_body_range('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx', 'PART-C_KRISHIAI_CH4_FINAL_CORRECTED')
