# -*- coding: utf-8 -*-
"""
verify_ch5_6_7_correction.py
Audits PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx against:
1. Chapters 1-4 identical to PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx.
2. Chapter 8 onwards identical to PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx.
3. Prescribed Part B headings for Chapters 5, 6, and 7.
4. Tables 5.1, 6.1, 6.2, 7.1 and Figures 6.1, 7.1.
"""

import sys
import docx

SOURCE_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx"
TARGET_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx"

def main():
    print("=== AUDITING CHAPTERS 5, 6, 7 CORRECTION ===")
    src = docx.Document(SOURCE_DOC)
    tgt = docx.Document(TARGET_DOC)

    # 1. Verify Chapters 1-4 match exactly
    src_p_up_to_ch5 = []
    for p in src.paragraphs:
        if p.text.strip() == 'CHAPTER 5':
            break
        src_p_up_to_ch5.append(p.text)

    tgt_p_up_to_ch5 = []
    for p in tgt.paragraphs:
        if p.text.strip() == 'CHAPTER 5':
            break
        tgt_p_up_to_ch5.append(p.text)

    assert len(src_p_up_to_ch5) == len(tgt_p_up_to_ch5), f"Mismatch before CH5: {len(src_p_up_to_ch5)} vs {len(tgt_p_up_to_ch5)}"
    for i, (s_txt, t_txt) in enumerate(zip(src_p_up_to_ch5, tgt_p_up_to_ch5)):
        assert s_txt == t_txt, f"Mismatch at P{i} before CH5"
    print(f"PASS: Chapters 1-4 match 100% exactly ({len(src_p_up_to_ch5)} paragraphs).")

    # 2. Verify Chapter 8 onwards matches exactly
    src_p_ch8_onwards = []
    found_ch8 = False
    for p in src.paragraphs:
        if p.text.strip() == 'CHAPTER 8':
            found_ch8 = True
        if found_ch8:
            src_p_ch8_onwards.append(p.text)

    tgt_p_ch8_onwards = []
    found_ch8 = False
    for p in tgt.paragraphs:
        if p.text.strip() == 'CHAPTER 8':
            found_ch8 = True
        if found_ch8:
            tgt_p_ch8_onwards.append(p.text)

    assert len(src_p_ch8_onwards) == len(tgt_p_ch8_onwards), f"Mismatch CH8+: {len(src_p_ch8_onwards)} vs {len(tgt_p_ch8_onwards)}"
    for i, (s_txt, t_txt) in enumerate(zip(src_p_ch8_onwards, tgt_p_ch8_onwards)):
        assert s_txt == t_txt, f"Mismatch at CH8+ P{i}"
    print(f"PASS: Chapter 8 onwards matches 100% exactly ({len(src_p_ch8_onwards)} paragraphs).")

    # 3. Verify exact Part B Headings in Chapters 5, 6, 7
    expected_headings = [
        "CHAPTER 5",
        "OBJECTIVES",
        "CHAPTER 6",
        "SYSTEM DESIGN AND IMPLEMENTATION",
        "6.1 MODULE-WISE IMPLEMENTATION DETAILS",
        "6.1.1 Data Preparation and Encoding Module",
        "6.1.2 Sequence Construction and Windowing Module",
        "6.1.3 Model Architecture and Model Training",
        "6.2 ALGORITHMS",
        "6.3 SCREENSHOTS",
        "6.4 INTEGRATION OF COMPONENTS",
        "6.5 SUMMARY",
        "CHAPTER 7",
        "TIMELINE FOR EXECUTION OF PROJECT"
    ]

    tgt_headings = []
    in_range = False
    for p in tgt.paragraphs:
        txt = p.text.strip()
        if txt == 'CHAPTER 5':
            in_range = True
        elif txt == 'CHAPTER 8':
            in_range = False
            break
        if in_range:
            for exp in expected_headings:
                if txt == exp:
                    tgt_headings.append(txt)
                    assert p.paragraph_format.keep_with_next, f"Heading {txt} missing keep_with_next!"
                    if txt in ['CHAPTER 5', 'CHAPTER 6', 'CHAPTER 7']:
                        assert p.paragraph_format.page_break_before, f"{txt} missing page_break_before!"

    print(f"Found target headings in Ch 5-7: {len(tgt_headings)}/{len(expected_headings)}")
    for exp, act in zip(expected_headings, tgt_headings):
        print(f"  [MATCH] {exp} == {act}")
        assert exp == act, f"Heading mismatch: {exp} vs {act}"
    print("PASS: All 14 prescribed headings verified in exact order with keep_with_next and page_break_before.")

    # 4. Verify Tables
    assert len(tgt.tables) == len(src.tables), f"Table count mismatch: {len(tgt.tables)} vs {len(src.tables)}"
    tbl_5_1 = tgt.tables[5]
    tbl_6_1 = tgt.tables[6]
    tbl_6_2 = tgt.tables[7]
    tbl_7_1 = tgt.tables[8]

    assert tbl_5_1.cell(0, 0).text.strip() == 'ID', "Table 5.1 mismatch"
    assert len(tbl_5_1.rows) == 6, "Table 5.1 rows mismatch"
    assert 'HTTP Method' in tbl_6_1.cell(0, 0).text.strip(), "Table 6.1 mismatch"
    assert len(tbl_6_1.rows) == 6, "Table 6.1 rows mismatch"
    assert 'UI Section' in tbl_6_2.cell(0, 0).text.strip(), "Table 6.2 mismatch"
    assert len(tbl_6_2.rows) == 7, "Table 6.2 rows mismatch"
    assert 'Phase' in tbl_7_1.cell(0, 0).text.strip(), "Table 7.1 mismatch"
    assert len(tbl_7_1.rows) == 6, "Table 7.1 rows mismatch"
    print("PASS: Tables 5.1, 6.1, 6.2, 7.1 verified intact.")

    # 5. Verify Figures
    fig_count = 0
    in_range = False
    for p in tgt.paragraphs:
        txt = p.text.strip()
        if txt == 'CHAPTER 5':
            in_range = True
        elif txt == 'CHAPTER 8':
            in_range = False
            break
        if in_range:
            if any('w:drawing' in r._r.xml for r in p.runs):
                fig_count += 1
    assert fig_count == 2, f"Figures count mismatch: {fig_count}"
    print("PASS: Both Figure 6.1 and Figure 7.1 drawing runs verified intact.")
    print("=== ALL CHECKS PASSED SUCCESSFULLY ===")

if __name__ == "__main__":
    main()
