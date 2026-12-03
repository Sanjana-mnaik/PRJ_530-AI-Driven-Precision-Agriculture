import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def show_headings_range(doc_path, label, start_key, end_key):
    print(f"\n==================== {label} ====================")
    d = docx.Document(doc_path)
    in_range = False
    for i, p in enumerate(d.paragraphs):
        txt = p.text.strip()
        if start_key in txt.upper():
            in_range = True
        elif end_key in txt.upper() and in_range and not start_key in txt.upper():
            print(f"--- Reached {end_key} at P{i:03d} ---")
            break
        if in_range:
            if any(p.style.name.startswith(h) for h in ['Heading', 'Title']) or any(txt.startswith(x) for x in ['CHAPTER', '6.', '7.', 'Table ', 'Figure ']):
                print(f"P{i:03d} [{p.style.name}]: {repr(txt[:75])}")

show_headings_range('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx', 'PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED', 'CHAPTER 6', 'CHAPTER 8')
show_headings_range('c:/PRJ-530/FINALREPORT/FRIEND.docx', 'FRIEND.docx', 'CHAPTER 6', 'CHAPTER 8')
show_headings_range('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH4_CH5_CORRECTED.docx', 'KRISHIAI_PART_C_CH4_CH5_CORRECTED', 'CHAPTER 6', 'CHAPTER 8')
