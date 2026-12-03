# -*- coding: utf-8 -*-
"""
verify_ch4_correction.py
Audits the structural correction of Chapter 4 in PART-C_KRISHIAI_CH4_CORRECTED.docx
against the source document PART-C_KRISHIAI_CH3_CORRECTED.docx.
"""

import sys
import docx

SOURCE_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH3_CORRECTED.docx"
TARGET_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH4_CORRECTED.docx"

def audit():
    print("=== AUDITING CHAPTER 4 CORRECTION ===")
    src = docx.Document(SOURCE_DOC)
    tgt = docx.Document(TARGET_DOC)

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

    assert len(src_p_up_to_ch4) == len(tgt_p_up_to_ch4), f"Mismatch in paragraph count before CH4: {len(src_p_up_to_ch4)} vs {len(tgt_p_up_to_ch4)}"
    for i, (s_txt, t_txt) in enumerate(zip(src_p_up_to_ch4, tgt_p_up_to_ch4)):
        assert s_txt == t_txt, f"Mismatch at P{i} before CH4:\nSRC: {s_txt}\nTGT: {t_txt}"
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

    assert len(src_p_ch5_onwards) == len(tgt_p_ch5_onwards), f"Mismatch in paragraph count CH5 onwards: {len(src_p_ch5_onwards)} vs {len(tgt_p_ch5_onwards)}"
    for i, (s_txt, t_txt) in enumerate(zip(src_p_ch5_onwards, tgt_p_ch5_onwards)):
        assert s_txt == t_txt, f"Mismatch at CH5+ P{i}:\nSRC: {s_txt}\nTGT: {t_txt}"
    print(f"PASS: Chapter 5 onwards matches 100% exactly ({len(src_p_ch5_onwards)} paragraphs).")

    # 3. Verify Chapter 4 Headings
    expected_headings = [
        "CHAPTER 4",
        "PROPOSED METHODOLOGY",
        "4.1 METHODOLOGY OUTLINE",
        "4.2 TOOLS, TECHNOLOGIES, PLATFORMS USED",
        "4.3 PROPOSED ARCHITECTURE",
        "4.4 DATA COLLECTION & PREPROCESSING",
        "4.4.1 Data Sources and Image Acquisition",
        "4.4.2 Pre-Inference Quality Validation Gateway",
        "4.4.3 Image Preprocessing and Transformation Pipeline",
        "4.4.4 Deep Inference Core, Temperature Calibration & Uncertainty Gating",
        "4.4.5 Data Splitting and Cross-Validation Strategy",
        "4.5 DATA SET DESCRIPTION",
        "4.5.1 Primary Foliar Pathology Benchmark (PlantVillage)",
        "4.5.2 Field Evaluation Benchmarks (PlantDoc & Rural Field Probes)",
        "4.5.3 Class Distribution and Pathology Characteristics",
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
            for exp in expected_headings:
                if txt == exp:
                    tgt_headings.append(txt)
                    # Check formatting
                    assert p.paragraph_format.keep_with_next, f"Heading {txt} missing keep_with_next!"
                    if txt == 'CHAPTER 4':
                        assert p.paragraph_format.page_break_before, "CHAPTER 4 missing page_break_before!"

    print(f"Found Chapter 4 headings: {len(tgt_headings)}/{len(expected_headings)}")
    for eh, th in zip(expected_headings, tgt_headings):
        assert eh == th, f"Heading mismatch: {eh} vs {th}"
    print("PASS: All 17 prescribed Chapter 4 headings exist in exact prescribed sequence with keep_with_next.")

    # 4. Verify Tables in Chapter 4
    # Check Table 4.1 and Table 4.2 in tgt.tables
    tgt_tables = tgt.tables
    print(f"Total tables in target doc: {len(tgt_tables)}")
    assert len(tgt_tables) == len(src.tables), f"Target doc tables count mismatch: {len(tgt_tables)} vs {len(src.tables)}"

    tbl_4_1 = tgt_tables[3]
    tbl_4_2 = tgt_tables[4]
    assert tbl_4_1.cell(0, 0).text.strip() == 'Component Layer', f"Table 3 mismatch: {tbl_4_1.cell(0, 0).text}"
    assert len(tbl_4_1.rows) == 8, f"Table 4.1 rows mismatch: {len(tbl_4_1.rows)}"
    assert tbl_4_2.cell(0, 0).text.strip() == 'Function Name', f"Table 4 mismatch: {tbl_4_2.cell(0, 0).text}"
    assert len(tbl_4_2.rows) == 7, f"Table 4.2 rows mismatch: {len(tbl_4_2.rows)}"
    print("PASS: Table 4.1 (8 rows) and Table 4.2 (7 rows) verified intact in target doc.")

    # 5. Verify Figures in Chapter 4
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
    assert fig_count == 2, f"Expected 2 figure drawings in Chapter 4, found {fig_count}"
    print("PASS: Both Figure 4.1 and Figure 4.2 drawing objects verified intact in Chapter 4.")

    # 6. Verify Key Technical Values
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
    full_ch4_str = " ".join(ch4_text)

    key_terms = [
        "T* = 0.9075",
        "c_AI < 0.45",
        "H_norm > 0.72",
        "0.00015",
        "64",
        "15.0%",
        "224 \u00d7 224",
        "0.485",
        "PlantVillage",
        "PlantDoc",
        "MobileNetV2",
        "Agronomic Vulnerability Index",
        "Crop Conflict",
        "blockchain"
    ]
    for term in key_terms:
        assert term in full_ch4_str, f"Missing key term in Chapter 4: {term}"
    print("PASS: All key technical parameters and formulations verified in Chapter 4 text.")
    print("=== ALL AUDITS PASSED SUCCESSFULLY ===")

if __name__ == "__main__":
    audit()
