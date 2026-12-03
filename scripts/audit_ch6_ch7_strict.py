import docx, sys

sys.stdout.reconfigure(encoding='utf-8')

base_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH4_CH5_CORRECTED.docx'
out_path = 'c:/PRJ-530/FINALREPORT/KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx'

d_base = docx.Document(base_path)
d_out = docx.Document(out_path)

print(f"Base paras: {len(d_base.paragraphs)}, tables: {len(d_base.tables)}")
print(f"Out paras:  {len(d_out.paragraphs)}, tables: {len(d_out.tables)}")

# 1. Verify Chapters 1 through 5 (P0 to P100) are byte-for-byte identical
diffs_1to5 = []
for i in range(101):
    p_b = d_base.paragraphs[i]
    p_o = d_out.paragraphs[i]
    if p_b.text != p_o.text:
        diffs_1to5.append(f"Text mismatch at P{i}: {repr(p_b.text[:30])} vs {repr(p_o.text[:30])}")
    if p_b.style.name != p_o.style.name:
        diffs_1to5.append(f"Style mismatch at P{i}: {p_b.style.name} vs {p_o.style.name}")

print(f"Chapters 1-5 differences: {len(diffs_1to5)}")
assert len(diffs_1to5) == 0, f"Chapters 1-5 modified: {diffs_1to5[:5]}"

# Verify Tables 0 through 5 (Chapters 1-5)
for t_idx in range(6):
    tb = d_base.tables[t_idx]
    to = d_out.tables[t_idx]
    for r in range(len(tb.rows)):
        for c in range(len(tb.columns)):
            assert tb.cell(r, c).text == to.cell(r, c).text, f"Table {t_idx} cell ({r},{c}) modified!"
print("Tables 0 through 5 verified 100% untouched.")

# 2. Verify Chapter 8 onwards
c8_b = [i for i, p in enumerate(d_base.paragraphs) if 'CHAPTER 8' in p.text][0]
c8_o = [i for i, p in enumerate(d_out.paragraphs) if 'CHAPTER 8' in p.text][0]
print(f"Chapter 8 starts at: base=P{c8_b}, out=P{c8_o}")

diffs_post = []
post_len = len(d_base.paragraphs) - c8_b
for offset in range(post_len):
    pb = d_base.paragraphs[c8_b + offset]
    po = d_out.paragraphs[c8_o + offset]
    if pb.text != po.text:
        diffs_post.append(f"Text mismatch at offset {offset}: {repr(pb.text[:30])} vs {repr(po.text[:30])}")
    if pb.style.name != po.style.name:
        diffs_post.append(f"Style mismatch at offset {offset}: {pb.style.name} vs {po.style.name}")

print(f"Chapter 8 onwards differences: {len(diffs_post)}")
assert len(diffs_post) == 0, f"Chapter 8 onwards was modified! {diffs_post[:5]}"

# Verify Tables 9 onwards (Tables 9 to 15 in out vs base)
for t_idx in range(9, len(d_base.tables)):
    tb = d_base.tables[t_idx]
    to = d_out.tables[t_idx]
    for r in range(len(tb.rows)):
        for c in range(len(tb.columns)):
            assert tb.cell(r, c).text == to.cell(r, c).text, f"Table {t_idx} cell ({r},{c}) modified!"
print("Tables 9 through 15 verified 100% untouched.")

# 3. Verify exact headings in Chapter 6 and Chapter 7
expected_ch6_headings = [
    ('Heading 1', 'CHAPTER 6\nSYSTEM DESIGN AND IMPLEMENTATION'),
    ('Heading 2', '6.1 MODULE-WISE IMPLEMENTATION DETAILS'),
    ('Heading 3', '6.1.1 Data Preparation and Encoding Module'),
    ('Heading 3', '6.1.2 Sequence Construction and Windowing Module'),
    ('Heading 3', '6.1.3 Model Architecture and Model Training'),
    ('Heading 2', '6.2 ALGORITHMS'),
    ('Heading 2', '6.3 SCREENSHOTS'),
    ('Heading 2', '6.4 INTEGRATION OF COMPONENTS'),
    ('Heading 2', '6.5 SUMMARY'),
]

expected_ch7_headings = [
    ('Heading 1', 'CHAPTER 7\nTIMELINE FOR EXECUTION OF PROJECT'),
]

actual_ch6_headings = []
actual_ch7_headings = []

for i in range(101, c8_o):
    p = d_out.paragraphs[i]
    if p.style.name in ['Heading 1', 'Heading 2', 'Heading 3']:
        txt = p.text.strip()
        if 'CHAPTER 6' in txt or txt.startswith('6.'):
            actual_ch6_headings.append((p.style.name, txt))
        elif 'CHAPTER 7' in txt or txt.startswith('7.'):
            actual_ch7_headings.append((p.style.name, txt))

print("\n--- CHAPTER 6 HEADINGS AUDIT ---")
for exp, act in zip(expected_ch6_headings, actual_ch6_headings):
    match = (exp == act)
    print(f"[{'PASS' if match else 'FAIL'}] Exp: {exp} | Act: {act}")
    assert match, f"Mismatch in Ch6: exp={exp}, act={act}"
assert len(expected_ch6_headings) == len(actual_ch6_headings), "Ch6 heading count mismatch!"

print("\n--- CHAPTER 7 HEADINGS AUDIT ---")
for exp, act in zip(expected_ch7_headings, actual_ch7_headings):
    match = (exp == act)
    print(f"[{'PASS' if match else 'FAIL'}] Exp: {exp} | Act: {act}")
    assert match, f"Mismatch in Ch7: exp={exp}, act={act}"
assert len(expected_ch7_headings) == len(actual_ch7_headings), "Ch7 heading count mismatch!"

# 4. Verify drawings and tables in Chapters 6 & 7
fig61 = [p for p in d_out.paragraphs[101:c8_o] if 'Figure 6.1. MobileNetV2 Inverted' in p.text]
tbl61 = [p for p in d_out.paragraphs[101:c8_o] if 'Table 6.1. REST API Endpoint' in p.text]
tbl62 = [p for p in d_out.paragraphs[101:c8_o] if 'Table 6.2. Frontend UI State' in p.text]
tbl71 = [p for p in d_out.paragraphs[101:c8_o] if 'Table 7.1. 20-Week Work Breakdown' in p.text]
fig71 = [p for p in d_out.paragraphs[101:c8_o] if 'Figure 7.1. 20-Week Project Execution' in p.text]

assert len(fig61) == 1, "Figure 6.1 caption missing!"
assert len(tbl61) == 1, "Table 6.1 caption missing!"
assert len(tbl62) == 1, "Table 6.2 caption missing!"
assert len(tbl71) == 1, "Table 7.1 caption missing!"
assert len(fig71) == 1, "Figure 7.1 caption missing!"

print("Drawings and table captions verified in Chapters 6 and 7.")
print("\n=== ALL AUDIT CHECKS PASSED WITH 100% SUCCESS! ===")
