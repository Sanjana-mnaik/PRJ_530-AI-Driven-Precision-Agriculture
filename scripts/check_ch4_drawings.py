import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def find_drawings(doc_path, name):
    d = docx.Document(doc_path)
    print(f"\n=== Drawings in {name} ===")
    for i, p in enumerate(d.paragraphs):
        # check if paragraph has drawing xml
        if 'w:drawing' in p._p.xml:
            print(f"P{i:03d}: Drawing found! Text: {repr(p.text[:40])}")

find_drawings('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx', 'KRISHIAI_PART_C_CH2_CH3_CORRECTED')
find_drawings('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx', 'PART-C_KRISHIAI_CH4_FINAL_CORRECTED')
