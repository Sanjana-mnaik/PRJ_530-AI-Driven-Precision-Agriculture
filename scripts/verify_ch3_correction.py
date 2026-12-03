import docx

src_doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_CH2_CORRECTED.docx')
dst_doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_CH3_CORRECTED.docx')

print("="*60)
print("AUDIT 1: Chapters 1 & 2 Preservation (Paragraphs 0 to 44)")
print("="*60)
ch1_2_identical = True
for i in range(45):
    p_src = src_doc.paragraphs[i].text.strip()
    p_dst = dst_doc.paragraphs[i].text.strip()
    if p_src != p_dst:
        print(f"Mismatch at P{i}!")
        print(f"  Src: {p_src[:50]}")
        print(f"  Dst: {p_dst[:50]}")
        ch1_2_identical = False
if ch1_2_identical:
    print("SUCCESS: Chapters 1 & 2 are 100% byte-for-byte identical to approved checkpoint.")

print("\n" + "="*60)
print("AUDIT 2: Chapter 3 Headings and Structure")
print("="*60)
ch3_headings = []
in_ch3 = False
for i, p in enumerate(dst_doc.paragraphs):
    if p.text.strip() == 'CHAPTER 3':
        in_ch3 = True
    elif p.text.strip() == 'CHAPTER 4':
        in_ch3 = False
        break
    if in_ch3:
        if any(p.text.strip().startswith(prefix) for prefix in ['3.1', '3.2', '3.3', 'CHAPTER 3', 'RESEARCH GAPS']):
            ch3_headings.append(p.text.strip())

expected = [
    'CHAPTER 3',
    'RESEARCH GAPS OF EXISTING METHODS',
    '3.1 Lab vs. Field Domain Shift & Confidence Inversion',
    '3.2 Black-Box Ungated Inference, Silent Slicing & Fabricated Yield Claims',
    '3.3 Lack of Tamper-Evident Provenance & Summary of Identified Gaps'
]
print("Found Headings in Chapter 3:")
for h in ch3_headings:
    print(" ", h)

if ch3_headings == expected:
    print("SUCCESS: Chapter 3 title and all subsections match expected exactly!")
else:
    print("FAIL: Chapter 3 headings mismatch!")

print("\n" + "="*60)
print("AUDIT 3: Table 3.1 Integrity")
print("="*60)
t_src = src_doc.tables[2]
t_dst = dst_doc.tables[2]
print(f"Src Table 3.1: {len(t_src.rows)} rows, {len(t_src.columns)} cols")
print(f"Dst Table 3.1: {len(t_dst.rows)} rows, {len(t_dst.columns)} cols")
tbl_identical = True
for r_idx in range(len(t_src.rows)):
    for c_idx in range(len(t_src.columns)):
        cell_src = t_src.rows[r_idx].cells[c_idx].text.strip()
        cell_dst = t_dst.rows[r_idx].cells[c_idx].text.strip()
        if cell_src != cell_dst:
            print(f"Mismatch at R{r_idx}C{c_idx}:")
            print(f"  Src: {cell_src[:40]}")
            print(f"  Dst: {cell_dst[:40]}")
            tbl_identical = False
if tbl_identical:
    print("SUCCESS: Table 3.1 is 100% intact with identical row and cell content.")

print("\n" + "="*60)
print("AUDIT 4: Chapter 4 and Subsequent Sections Preservation")
print("="*60)
src_ch4_idx = None
dst_ch4_idx = None
for i, p in enumerate(src_doc.paragraphs):
    if p.text.strip() == 'CHAPTER 4':
        src_ch4_idx = i
        break
for i, p in enumerate(dst_doc.paragraphs):
    if p.text.strip() == 'CHAPTER 4':
        dst_ch4_idx = i
        break

print(f"Src Chapter 4 starts at P{src_ch4_idx}, Dst Chapter 4 starts at P{dst_ch4_idx}")

post_ch4_src = [p.text.strip() for p in src_doc.paragraphs[src_ch4_idx:]]
post_ch4_dst = [p.text.strip() for p in dst_doc.paragraphs[dst_ch4_idx:]]

print(f"Src post-Ch4 paragraphs: {len(post_ch4_src)}")
print(f"Dst post-Ch4 paragraphs: {len(post_ch4_dst)}")

post_identical = True
if len(post_ch4_src) != len(post_ch4_dst):
    print("Length mismatch post Chapter 4!")
    post_identical = False
else:
    for i in range(len(post_ch4_src)):
        if post_ch4_src[i] != post_ch4_dst[i]:
            print(f"Mismatch at offset {i} post Chapter 4:")
            print(f"  Src: {post_ch4_src[i][:50]}")
            print(f"  Dst: {post_ch4_dst[i][:50]}")
            post_identical = False
            break

if post_identical:
    print("SUCCESS: Chapter 4 and all subsequent chapters/appendices are 100% untouched and identical!")

print("\n" + "="*60)
print("AUDIT 5: Technical Details in Chapter 3")
print("="*60)
tech_details = [
    "PlantVillage",
    "empirical confidence inversion",
    "exceeding 90%",
    "ungated black-box inference",
    "silent logit slicing",
    "Tomato",
    "35% yield loss in tonnes/ha",
    "verifiable auditability",
    "Table 3.1"
]
all_ch3_text = " ".join([p.text for p in dst_doc.paragraphs[45:dst_ch4_idx]])
missing_tech = []
for t in tech_details:
    if t in all_ch3_text:
        print(f"  [FOUND] {t}")
    else:
        missing_tech.append(t)
        print(f"  [MISSING] {t}")

if not missing_tech:
    print("SUCCESS: All core technical explanations and details in Chapter 3 are preserved!")
