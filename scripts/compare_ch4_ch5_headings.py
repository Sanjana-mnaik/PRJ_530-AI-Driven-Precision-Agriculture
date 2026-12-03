import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def show_headings(doc_path, label):
    print(f"\n==================== {label} ====================")
    d = docx.Document(doc_path)
    for i, p in enumerate(d.paragraphs):
        txt = p.text.strip()
        if any(txt.upper().startswith(k) for k in ['CHAPTER 4', 'CHAPTER 5', 'CHAPTER 6', '4.', '5.', '4 ', '5 ']):
            print(f"P{i:03d} [{p.style.name}]: {repr(txt[:70])}")

show_headings('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx', 'KRISHIAI_PART_C_CH2_CH3_CORRECTED')
show_headings('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx', 'PART-C_KRISHIAI_CH4_FINAL_CORRECTED')
show_headings('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx', 'PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED')
