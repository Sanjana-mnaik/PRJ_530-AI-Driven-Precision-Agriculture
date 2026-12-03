import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

def dump_headings_from(path, label, start_key):
    print(f"\n==================== {label} ====================")
    d = docx.Document(path)
    in_range = False
    for i, p in enumerate(d.paragraphs):
        txt = p.text.strip()
        if start_key in txt.upper():
            in_range = True
        elif 'REFERENCES' in txt.upper() and in_range:
            print(f"--- Reached REFERENCES at P{i:03d} ---")
            break
        if in_range:
            if any(p.style.name.startswith(h) for h in ['Heading', 'Title']) or any(txt.startswith(x) for x in ['CHAPTER', '8.', '9.', 'CONCLUSION', 'SUMMARY', 'KEY', 'LIMITATIONS', 'SUGGESTIONS', 'Table ', 'Figure ']):
                print(f"P{i:03d} [{p.style.name}]: {repr(txt[:75])}")

dump_headings_from('c:/PRJ-530/FINALREPORT/FRIEND.docx', 'FRIEND.docx', 'CHAPTER 8')
dump_headings_from('c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx', 'KRISHIAI_PART_C_CH6_CH7_CORRECTED', 'CHAPTER 8')
dump_headings_from('c:/PRJ-530/FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx', 'PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED', 'CHAPTER 8')
