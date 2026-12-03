import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def check_ranges(path, name):
    d = docx.Document(path)
    body = d._body._body
    c6_elem = None
    c8_elem = None
    c6_p = None
    c8_p = None
    for i, child in enumerate(body):
        if child.tag.endswith('p'):
            p = docx.text.paragraph.Paragraph(child, d)
            if 'CHAPTER 6' in p.text and c6_elem is None:
                c6_elem = i
            elif 'CHAPTER 8' in p.text and c8_elem is None:
                c8_elem = i
    
    for i, p in enumerate(d.paragraphs):
        if 'CHAPTER 6' in p.text and c6_p is None:
            c6_p = i
        elif 'CHAPTER 8' in p.text and c8_p is None:
            c8_p = i
            
    print(f"=== {name} ===")
    print(f"  Paragraphs: Ch6 at P{c6_p}, Ch8 at P{c8_p} ({c8_p - c6_p} paras)")
    print(f"  Body elements: Ch6 at [{c6_elem}], Ch8 at [{c8_elem}] ({c8_elem - c6_elem} elements)")

check_ranges('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH4_CH5_CORRECTED.docx', 'KRISHIAI_PART_C_CH4_CH5_CORRECTED')
check_ranges('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx', 'PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED')
