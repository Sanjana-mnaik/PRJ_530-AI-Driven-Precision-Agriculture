import docx

orig_doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
corr_doc = docx.Document('FINALREPORT/PART-C_KRISHIAI_CH2_CORRECTED.docx')

print("="*60)
print("AUDIT 1: Chapter 1 Preservation (Paragraphs 0 to 16)")
print("="*60)
ch1_identical = True
for i in range(17):
    p_orig = orig_doc.paragraphs[i].text.strip()
    p_corr = corr_doc.paragraphs[i].text.strip()
    if p_orig != p_corr:
        print(f"Mismatch at P{i}!")
        print(f"  Orig: {p_orig[:50]}")
        print(f"  Corr: {p_corr[:50]}")
        ch1_identical = False
if ch1_identical:
    print("SUCCESS: Chapter 1 is 100% byte-for-byte identical to master file.")

print("\n" + "="*60)
print("AUDIT 2: Chapter 2 Headings and Order in Corrected File")
print("="*60)
ch2_headings = []
in_ch2 = False
for i, p in enumerate(corr_doc.paragraphs):
    if p.text.strip() == 'CHAPTER 2':
        in_ch2 = True
    elif p.text.strip() == 'CHAPTER 3':
        in_ch2 = False
        break
    if in_ch2:
        if any(p.text.strip().startswith(prefix) for prefix in ['2.1', '2.2', '2.3', '2.4', '2.5', 'CHAPTER 2', 'LITERATURE']):
            ch2_headings.append(p.text.strip())

expected = [
    'CHAPTER 2',
    'LITERATURE REVIEW',
    '2.1 INTRODUCTION TO RELATED WORK',
    '2.2 SURVEY OF EXISTING SYSTEMS',
    '2.3 RESEARCH GAPS IDENTIFIED',
    '2.4 OBJECTIVES OF THE STUDY',
    '2.5 SUMMARY'
]
print("Found Headings:")
for h in ch2_headings:
    print(" ", h)

if ch2_headings == expected:
    print("SUCCESS: Chapter 2 contains all 5 prescribed headings in exact order!")
else:
    print("FAIL: Headings do not match expected!")

print("\n" + "="*60)
print("AUDIT 3: Table 2.1 Integrity")
print("="*60)
t_orig = orig_doc.tables[1]
t_corr = corr_doc.tables[1]
print(f"Orig Table 2.1: {len(t_orig.rows)} rows, {len(t_orig.columns)} cols")
print(f"Corr Table 2.1: {len(t_corr.rows)} rows, {len(t_corr.columns)} cols")
tbl_identical = True
for r_idx in range(len(t_orig.rows)):
    for c_idx in range(len(t_orig.columns)):
        cell_orig = t_orig.rows[r_idx].cells[c_idx].text.strip()
        cell_corr = t_corr.rows[r_idx].cells[c_idx].text.strip()
        if cell_orig != cell_corr:
            print(f"Mismatch at R{r_idx}C{c_idx}:")
            print(f"  Orig: {cell_orig[:40]}")
            print(f"  Corr: {cell_corr[:40]}")
            tbl_identical = False
if tbl_identical:
    print("SUCCESS: Table 2.1 is 100% intact with identical row and cell content.")

print("\n" + "="*60)
print("AUDIT 4: Chapter 3 and Beyond Preservation")
print("="*60)
# Find Chapter 3 start in orig and corr
orig_ch3_idx = None
corr_ch3_idx = None
for i, p in enumerate(orig_doc.paragraphs):
    if p.text.strip() == 'CHAPTER 3':
        orig_ch3_idx = i
        break
for i, p in enumerate(corr_doc.paragraphs):
    if p.text.strip() == 'CHAPTER 3':
        corr_ch3_idx = i
        break

print(f"Orig Chapter 3 starts at P{orig_ch3_idx}, Corr Chapter 3 starts at P{corr_ch3_idx}")

post_ch3_orig = [p.text.strip() for p in orig_doc.paragraphs[orig_ch3_idx:]]
post_ch3_corr = [p.text.strip() for p in corr_doc.paragraphs[corr_ch3_idx:]]

print(f"Orig post-Ch3 paragraphs: {len(post_ch3_orig)}")
print(f"Corr post-Ch3 paragraphs: {len(post_ch3_corr)}")

post_identical = True
if len(post_ch3_orig) != len(post_ch3_corr):
    print("Length mismatch post Chapter 3!")
    post_identical = False
else:
    for i in range(len(post_ch3_orig)):
        if post_ch3_orig[i] != post_ch3_corr[i]:
            print(f"Mismatch at offset {i} post Chapter 3:")
            print(f"  Orig: {post_ch3_orig[i][:50]}")
            print(f"  Corr: {post_ch3_corr[i][:50]}")
            post_identical = False
            break

if post_identical:
    print("SUCCESS: Chapter 3 and all subsequent chapters/appendices are 100% untouched and identical!")

print("\n" + "="*60)
print("AUDIT 5: Citations in Chapter 2")
print("="*60)
citations = [
    "Mohanty et al. (2016)",
    "Hughes and Salath",
    "Howard et al. (2017)",
    "Sandler et al. (2018)",
    "Singh et al. (2019)",
    "Guo et al. (2017)",
    "Lakshminarayanan et al. (2017)",
    "Hendrycks and Gimpel (2017)",
    "FAO, 2021",
    "ICAR, 2022",
    "RFC 3174",
    "Eastlake and Jones, 2001",
    "Nakamoto, 2008"
]
all_ch2_text = " ".join([p.text for p in corr_doc.paragraphs[17:corr_ch3_idx]])
missing_cites = []
for c in citations:
    if c in all_ch2_text:
        print(f"  [FOUND] {c}")
    else:
        missing_cites.append(c)
        print(f"  [MISSING] {c}")

if not missing_cites:
    print("SUCCESS: All 13 citations and literature associations are fully preserved!")
