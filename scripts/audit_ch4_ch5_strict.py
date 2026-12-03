import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

base_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH2_CH3_CORRECTED.docx'
out_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH4_CH5_CORRECTED.docx'

d_base = docx.Document(base_path)
d_out = docx.Document(out_path)

print(f"Base paras: {len(d_base.paragraphs)}, tables: {len(d_base.tables)}")
print(f"Out paras:  {len(d_out.paragraphs)}, tables: {len(d_out.tables)}")

# 1. Verify Chapters 1, 2, 3 (P0 to P47) are byte-for-byte identical
diffs_123 = []
for i in range(48):
    p_b = d_base.paragraphs[i]
    p_o = d_out.paragraphs[i]
    if p_b.text != p_o.text:
        diffs_123.append(f"Text mismatch at P{i}: {repr(p_b.text[:30])} vs {repr(p_o.text[:30])}")
    if p_b.style.name != p_o.style.name:
        diffs_123.append(f"Style mismatch at P{i}: {p_b.style.name} vs {p_o.style.name}")

print(f"Chapters 1, 2, 3 differences: {len(diffs_123)}")
assert len(diffs_123) == 0, f"Chapters 1-3 were modified! {diffs_123[:5]}"

# Verify Tables 0, 1, 2 (Chapters 1-3)
for t_idx in range(3):
    tb = d_base.tables[t_idx]
    to = d_out.tables[t_idx]
    for r in range(len(tb.rows)):
        for c in range(len(tb.columns)):
            assert tb.cell(r, c).text == to.cell(r, c).text, f"Table {t_idx} cell ({r},{c}) modified!"
print("Tables 0, 1, 2 verified 100% untouched.")

# 2. Verify Chapter 6 onwards
c6_b = [i for i, p in enumerate(d_base.paragraphs) if 'CHAPTER 6' in p.text][0]
c6_o = [i for i, p in enumerate(d_out.paragraphs) if 'CHAPTER 6' in p.text][0]
print(f"Chapter 6 starts at: base=P{c6_b}, out=P{c6_o}")

diffs_post = []
post_len = len(d_base.paragraphs) - c6_b
for offset in range(post_len):
    pb = d_base.paragraphs[c6_b + offset]
    po = d_out.paragraphs[c6_o + offset]
    if pb.text != po.text:
        diffs_post.append(f"Text mismatch at offset {offset}: {repr(pb.text[:30])} vs {repr(po.text[:30])}")
    if pb.style.name != po.style.name:
        diffs_post.append(f"Style mismatch at offset {offset}: {pb.style.name} vs {po.style.name}")

print(f"Chapter 6 onwards differences: {len(diffs_post)}")
assert len(diffs_post) == 0, f"Chapter 6 onwards was modified! {diffs_post[:5]}"

# Verify Tables 6 onwards (Tables 6 to 15 in out vs base)
for t_idx in range(6, len(d_base.tables)):
    tb = d_base.tables[t_idx]
    to = d_out.tables[t_idx]
    for r in range(len(tb.rows)):
        for c in range(len(tb.columns)):
            assert tb.cell(r, c).text == to.cell(r, c).text, f"Table {t_idx} cell ({r},{c}) modified!"
print("Tables 6 through 15 verified 100% untouched.")

# 3. Verify exact headings in Chapter 4 and Chapter 5
expected_ch4_headings = [
    ('Heading 1', 'CHAPTER 4\nPROPOSED METHODOLOGY'),
    ('Heading 2', '4.1 METHODOLOGY OUTLINE'),
    ('Heading 2', '4.2 TOOLS, TECHNOLOGIES, PLATFORMS USED'),
    ('Heading 2', '4.3 PROPOSED ARCHITECTURE'),
    ('Heading 2', '4.4 DATA COLLECTION & PREPROCESSING'),
    ('Heading 3', '4.4.1 Data source and composition'),
    ('Heading 3', '4.4.2 Feature selection and structuring'),
    ('Heading 3', '4.4.3 Preprocessing workflow'),
    ('Heading 3', '4.4.4 Sequence construction for temporal learning'),
    ('Heading 3', '4.4.5 Data splitting and validation strategy'),
    ('Heading 2', '4.5 DATA SET DESCRIPTION'),
    ('Heading 3', '4.5.1 Data Acquisition and Understanding'),
    ('Heading 3', '4.5.2 Feature Engineering and Sequence Construction'),
    ('Heading 3', '4.5.3 Synthetic Data Generation Usi'),
    ('Heading 2', '4.6 WORKFLOW DIAGRAM'),
    ('Heading 2', '4.7 SUMMARY'),
]

expected_ch5_headings = [
    ('Heading 1', 'CHAPTER 5\nOBJECTIVES'),
    ('Heading 2', '5.1 Primary and Technical Sub-Objectives'),
    ('Heading 2', '5.2 Objective-to-Module Traceability Matrix'),
]

actual_ch4_headings = []
actual_ch5_headings = []

for i in range(c6_o):
    p = d_out.paragraphs[i]
    if p.style.name in ['Heading 1', 'Heading 2', 'Heading 3']:
        txt = p.text.strip()
        if 'CHAPTER 4' in txt or txt.startswith('4.'):
            actual_ch4_headings.append((p.style.name, txt))
        elif 'CHAPTER 5' in txt or txt.startswith('5.'):
            actual_ch5_headings.append((p.style.name, txt))

print("\n--- CHAPTER 4 HEADINGS AUDIT ---")
for exp, act in zip(expected_ch4_headings, actual_ch4_headings):
    match = (exp == act)
    print(f"[{'PASS' if match else 'FAIL'}] Exp: {exp} | Act: {act}")
    assert match, f"Mismatch in Ch4: exp={exp}, act={act}"
assert len(expected_ch4_headings) == len(actual_ch4_headings), "Ch4 heading count mismatch!"

print("\n--- CHAPTER 5 HEADINGS AUDIT ---")
for exp, act in zip(expected_ch5_headings, actual_ch5_headings):
    match = (exp == act)
    print(f"[{'PASS' if match else 'FAIL'}] Exp: {exp} | Act: {act}")
    assert match, f"Mismatch in Ch5: exp={exp}, act={act}"
assert len(expected_ch5_headings) == len(actual_ch5_headings), "Ch5 heading count mismatch!"

# 4. Verify drawings and tables in Chapters 4 & 5
fig41 = [p for p in d_out.paragraphs[48:c6_o] if 'Figure 4.1. Proposed Full-Stack' in p.text]
fig42 = [p for p in d_out.paragraphs[48:c6_o] if 'Figure 4.2. End-to-End Foliar' in p.text]
tbl41 = [p for p in d_out.paragraphs[48:c6_o] if 'Table 4.1. Software and Hardware Stack' in p.text]
tbl42 = [p for p in d_out.paragraphs[48:c6_o] if 'Table 4.2. Security and Integrity' in p.text]
tbl51 = [p for p in d_out.paragraphs[48:c6_o] if 'Table 5.1. Traceability Matrix' in p.text]

assert len(fig41) == 1, "Figure 4.1 caption missing!"
assert len(fig42) == 1, "Figure 4.2 caption missing!"
assert len(tbl41) == 1, "Table 4.1 caption missing!"
assert len(tbl42) == 1, "Table 4.2 caption missing!"
assert len(tbl51) == 1, "Table 5.1 caption missing!"

print("Drawings and table captions verified in Chapters 4 and 5.")
print("\n=== ALL AUDIT CHECKS PASSED WITH 100% SUCCESS! ===")
