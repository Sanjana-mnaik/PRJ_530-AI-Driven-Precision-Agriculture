import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

src_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_STAGE1_CORRECTED.docx'
dst_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx'

src = docx.Document(src_path)
dst = docx.Document(dst_path)

print(f"Total paragraphs: src={len(src.paragraphs)}, dst={len(dst.paragraphs)}")
print(f"Total tables: src={len(src.tables)}, dst={len(dst.tables)}")

assert len(src.paragraphs) == len(dst.paragraphs), "Paragraph count mismatch!"
assert len(src.tables) == len(dst.tables), "Table count mismatch!"

# 1. Check Chapter 1 (P0 to P13)
ch1_diffs = []
for i in range(14):
    p_src = src.paragraphs[i]
    p_dst = dst.paragraphs[i]
    if p_src.text != p_dst.text:
        ch1_diffs.append(f"Text diff at P{i}")
    if p_src.style.name != p_dst.style.name:
        ch1_diffs.append(f"Style diff at P{i}")
print(f"Chapter 1 differences: {len(ch1_diffs)}")
assert len(ch1_diffs) == 0, f"Chapter 1 was modified: {ch1_diffs}"

# Check Table 0 (in Chapter 1)
t0_diffs = []
t_s = src.tables[0]
t_d = dst.tables[0]
for r in range(len(t_s.rows)):
    for c in range(len(t_s.columns)):
        if t_s.cell(r, c).text != t_d.cell(r, c).text:
            t0_diffs.append(f"Table 0 diff at ({r},{c})")
print(f"Table 0 (Chapter 1) differences: {len(t0_diffs)}")
assert len(t0_diffs) == 0, "Table 0 was modified!"

# 2. Check Chapters 4 onwards (P48 to end)
post_diffs = []
for i in range(48, len(src.paragraphs)):
    p_src = src.paragraphs[i]
    p_dst = dst.paragraphs[i]
    if p_src.text != p_dst.text:
        post_diffs.append(f"Text diff at P{i}: {repr(p_src.text[:30])} vs {repr(p_dst.text[:30])}")
    if p_src.style.name != p_dst.style.name:
        post_diffs.append(f"Style diff at P{i}")
print(f"Chapters 4 onwards paragraph differences: {len(post_diffs)}")
assert len(post_diffs) == 0, f"Chapters 4 onwards modified: {post_diffs[:5]}"

# Check Tables 3 onwards (Chapters 4 to end)
tables_diffs = []
for t_idx in range(3, len(src.tables)):
    ts = src.tables[t_idx]
    td = dst.tables[t_idx]
    for r in range(len(ts.rows)):
        for c in range(len(ts.columns)):
            if ts.cell(r, c).text != td.cell(r, c).text:
                tables_diffs.append(f"Table {t_idx} diff at ({r},{c})")
print(f"Tables 3-15 differences: {len(tables_diffs)}")
assert len(tables_diffs) == 0, "Tables 3-15 modified!"

# 3. Check Chapter 2 Headings against Part B Table of Contents
part_b_ch2_headings = [
    "CHAPTER 2\nLITERATURE REVIEW",
    "2.1 INTRODUCTION TO RELATED WORK",
    "2.2 SURVEY OF EXISTING SYSTEMS",
    "2.3 RESEARCH GAPS IDENTIFIED",
    "2.4 OBJECTIVES OF THE STUDY",
    "2.5 SUMMARY"
]

actual_ch2_headings = [
    dst.paragraphs[14].text.strip(),
    dst.paragraphs[15].text.strip(),
    dst.paragraphs[17].text.strip(),
    dst.paragraphs[24].text.strip(),
    dst.paragraphs[31].text.strip(),
    dst.paragraphs[38].text.strip(),
]

print("\n--- CHAPTER 2 HEADINGS AUDIT ---")
for expected, actual in zip(part_b_ch2_headings, actual_ch2_headings):
    match = (expected == actual)
    print(f"[{'PASS' if match else 'FAIL'}] Expected: {repr(expected)} | Actual: {repr(actual)}")
    assert match, f"Chapter 2 heading mismatch: expected {expected}, got {actual}"

# 4. Check Chapter 3 Headings against Part B Table of Contents
part_b_ch3_headings = [
    "CHAPTER 3\nRESEARCH GAPS OF EXISTING METHODS",
    "3.1 Lab vs. Field Domain Shift & Confidence Inversion",
    "3.2 Black-Box Ungated Inference, Silent Slicing & Fabricated Yield Claims",
    "3.3 Lack of Tamper-Evident Provenance & Summary of Identified Gaps"
]

actual_ch3_headings = [
    dst.paragraphs[40].text.strip(),
    dst.paragraphs[41].text.strip(),
    dst.paragraphs[43].text.strip(),
    dst.paragraphs[45].text.strip(),
]

print("\n--- CHAPTER 3 HEADINGS AUDIT ---")
for expected, actual in zip(part_b_ch3_headings, actual_ch3_headings):
    match = (expected == actual)
    print(f"[{'PASS' if match else 'FAIL'}] Expected: {repr(expected)} | Actual: {repr(actual)}")
    assert match, f"Chapter 3 heading mismatch: expected {expected}, got {actual}"

print("\n--- ALL COMPLIANCE CHECKS PASSED PERFECTLY! ---")
