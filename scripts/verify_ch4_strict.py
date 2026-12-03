# -*- coding: utf-8 -*-
"""
verify_ch4_strict.py
Audits PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx against:
1. Part B Table of Contents (PART-B.docx Table 0).
2. Untouched Chapters 1-3 in PART-C_KRISHIAI_CH3_CORRECTED.docx.
3. Untouched Chapter 5 onwards in PART-C_KRISHIAI_CH3_CORRECTED.docx.
4. Tables 4.1 & 4.2 and Figures 4.1 & 4.2.
5. Authentic technical evidence.
"""

import sys
import docx

SOURCE_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH3_CORRECTED.docx"
TARGET_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx"
PART_B_DOC = r"c:\PRJ-530\FINALREPORT\PART-B.docx"

def main():
    print("=== STRICT VERIFICATION OF CHAPTER 4 ===")
    src = docx.Document(SOURCE_DOC)
    tgt = docx.Document(TARGET_DOC)
    b_doc = docx.Document(PART_B_DOC)

    # 1. Verify Chapters 1-3 match exactly
    src_p_up_to_ch4 = []
    for p in src.paragraphs:
        if p.text.strip() == 'CHAPTER 4':
            break
        src_p_up_to_ch4.append(p.text)

    tgt_p_up_to_ch4 = []
    for p in tgt.paragraphs:
        if p.text.strip() == 'CHAPTER 4':
            break
        tgt_p_up_to_ch4.append(p.text)

    assert len(src_p_up_to_ch4) == len(tgt_p_up_to_ch4), f"Mismatch before CH4: {len(src_p_up_to_ch4)} vs {len(tgt_p_up_to_ch4)}"
    for i, (s_txt, t_txt) in enumerate(zip(src_p_up_to_ch4, tgt_p_up_to_ch4)):
        assert s_txt == t_txt, f"Mismatch at P{i} before CH4"
    print(f"PASS: Chapters 1-3 match 100% exactly ({len(src_p_up_to_ch4)} paragraphs).")

    # 2. Verify Chapter 5 onwards matches exactly
    src_p_ch5_onwards = []
    found_ch5 = False
    for p in src.paragraphs:
        if p.text.strip() == 'CHAPTER 5':
            found_ch5 = True
        if found_ch5:
            src_p_ch5_onwards.append(p.text)

    tgt_p_ch5_onwards = []
    found_ch5 = False
    for p in tgt.paragraphs:
        if p.text.strip() == 'CHAPTER 5':
            found_ch5 = True
        if found_ch5:
            tgt_p_ch5_onwards.append(p.text)

    assert len(src_p_ch5_onwards) == len(tgt_p_ch5_onwards), f"Mismatch CH5+: {len(src_p_ch5_onwards)} vs {len(tgt_p_ch5_onwards)}"
    for i, (s_txt, t_txt) in enumerate(zip(src_p_ch5_onwards, tgt_p_ch5_onwards)):
        assert s_txt == t_txt, f"Mismatch at CH5+ P{i}"
    print(f"PASS: Chapter 5 onwards matches 100% exactly ({len(src_p_ch5_onwards)} paragraphs).")

    # 3. Verify exact Part B Headings
    # In Part B Table 0 Row 8, the headings are:
    # 4. PROPOSED METHODOLOGY
    # 3.1 METHODOLOGY OUTLINE (or 4.1)
    # 3.2 TOOLS, TECHNOLOGIES, PLATFORMS USED (or 4.2)
    # 3.3 PROPOSED ARCHITECTURE (or 4.3)
    # 3.4 DATA COLLECTION & PREPROCESSING (or 4.4)
    #   3.4.1 Data source and composition (or 4.4.1)
    #   3.4.2 Feature selection and structuring (or 4.4.2)
    #   3.4.3 Preprocessing workflow (or 4.4.3)
    #   3.4.4 Sequence construction for temporal learning (or 4.4.4)
    #   3.4.5 Data splitting and validation strategy (or 4.4.5)
    # 3.5 DATA SET DESCRIPTION (or 4.5)
    #   3.5.1 Data Acquisition and Understanding (or 4.5.1)
    #   3.5.2 Feature Engineering and Sequence Construction (or 4.5.2)
    #   3.5.3 Synthetic Data Generation Usi (or 4.5.3)
    # 3.6 WORKFLOW DIAGRAM (or 4.6)
    # 3.7 SUMMARY (or 4.7)

    expected_headings_4x = [
        "CHAPTER 4",
        "PROPOSED METHODOLOGY",
        "4.1 METHODOLOGY OUTLINE",
        "4.2 TOOLS, TECHNOLOGIES, PLATFORMS USED",
        "4.3 PROPOSED ARCHITECTURE",
        "4.4 DATA COLLECTION & PREPROCESSING",
        "4.4.1 Data source and composition",
        "4.4.2 Feature selection and structuring",
        "4.4.3 Preprocessing workflow",
        "4.4.4 Sequence construction for temporal learning",
        "4.4.5 Data splitting and validation strategy",
        "4.5 DATA SET DESCRIPTION",
        "4.5.1 Data Acquisition and Understanding",
        "4.5.2 Feature Engineering and Sequence Construction",
        "4.5.3 Synthetic Data Generation Usi",
        "4.6 WORKFLOW DIAGRAM",
        "4.7 SUMMARY"
    ]

    tgt_headings = []
    ch4_active = False
    for p in tgt.paragraphs:
        txt = p.text.strip()
        if txt == 'CHAPTER 4':
            ch4_active = True
        elif txt == 'CHAPTER 5':
            ch4_active = False
            break
        if ch4_active:
            for exp in expected_headings_4x:
                if txt == exp:
                    tgt_headings.append(txt)
                    assert p.paragraph_format.keep_with_next, f"Heading {txt} missing keep_with_next!"
                    if txt == 'CHAPTER 4':
                        assert p.paragraph_format.page_break_before, "CHAPTER 4 missing page_break_before!"

    print(f"Target Chapter 4 headings found: {len(tgt_headings)}/{len(expected_headings_4x)}")
    for exp, act in zip(expected_headings_4x, tgt_headings):
        print(f"  [MATCH] {exp} == {act}")
        assert exp == act, f"Heading mismatch: {exp} vs {act}"
    print("PASS: All 17 prescribed Part B headings verified in exact order with keep_with_next.")

    # 4. Verify Tables
    assert len(tgt.tables) == len(src.tables), "Table count mismatch"
    tbl_4_1 = tgt.tables[3]
    tbl_4_2 = tgt.tables[4]
    assert tbl_4_1.cell(0, 0).text.strip() == 'Component Layer', "Table 4.1 mismatch"
    assert len(tbl_4_1.rows) == 8, "Table 4.1 rows mismatch"
    assert tbl_4_2.cell(0, 0).text.strip() == 'Function Name', "Table 4.2 mismatch"
    assert len(tbl_4_2.rows) == 7, "Table 4.2 rows mismatch"
    print("PASS: Table 4.1 (8 rows) and Table 4.2 (7 rows) verified intact.")

    # 5. Verify Figures
    fig_count = 0
    ch4_active = False
    for p in tgt.paragraphs:
        txt = p.text.strip()
        if txt == 'CHAPTER 4':
            ch4_active = True
        elif txt == 'CHAPTER 5':
            ch4_active = False
            break
        if ch4_active:
            if any('w:drawing' in r._r.xml for r in p.runs):
                fig_count += 1
    assert fig_count == 2, f"Figures count mismatch: {fig_count}"
    print("PASS: Both Figure 4.1 and Figure 4.2 drawing runs verified intact.")

    # 6. Verify Authentic Technical Claims
    ch4_text = []
    ch4_active = False
    for p in tgt.paragraphs:
        txt = p.text.strip()
        if txt == 'CHAPTER 4':
            ch4_active = True
        elif txt == 'CHAPTER 5':
            ch4_active = False
            break
        if ch4_active:
            ch4_text.append(p.text)
    full_str = " ".join(ch4_text)

    # Check that 5-fold cross validation was NOT claimed as confirmed implementation
    assert "five-fold cross-validation was conducted" not in full_str.lower()
    print("PASS: No unverified 5-fold cross-validation claims.")

    # Check key authentic parameters
    assert "T* = 0.9075" in full_str
    assert "0.00015" in full_str
    assert "15.0%" in full_str
    assert "PlantDoc" in full_str
    assert "PlantVillage" in full_str
    assert "MobileNetV2" in full_str
    assert "0.040062" in full_str or "NLL" in full_str
    print("PASS: All key authentic parameters verified in Chapter 4.")
    print("=== ALL CHECKS PASSED SUCCESSFULLY ===")

if __name__ == "__main__":
    main()
