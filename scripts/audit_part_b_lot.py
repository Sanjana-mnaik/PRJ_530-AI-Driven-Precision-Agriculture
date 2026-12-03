import docx

def audit():
    src_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_FIGURES_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_TABLES_CORRECTED.docx'

    src = docx.Document(src_path)
    dst = docx.Document(dst_path)

    print("=== AUDITING PART B LIST OF TABLES CORRECTION ===")

    # 1. Verify Paragraphs
    print(f"\n1. Paragraphs count: src={len(src.paragraphs)}, dst={len(dst.paragraphs)}")
    assert len(src.paragraphs) == len(dst.paragraphs)
    para_diffs = 0
    for i, (p_s, p_d) in enumerate(zip(src.paragraphs, dst.paragraphs)):
        if p_s.text != p_d.text:
            print(f"  Paragraph {i} difference: '{p_s.text[:30]}' vs '{p_d.text[:30]}'")
            para_diffs += 1
    assert para_diffs == 0, f"Found {para_diffs} paragraph differences!"
    print(">>> All paragraphs are 100% UNTOUCHED and IDENTICAL.")

    # 2. Verify Tables Count
    print(f"\n2. Tables count: src={len(src.tables)}, dst={len(dst.tables)}")
    assert len(src.tables) == len(dst.tables) == 4

    # 3. Verify Table 0 (Table of Contents)
    t0_s = src.tables[0]
    t0_d = dst.tables[0]
    assert len(t0_s.rows) == len(t0_d.rows)
    for r_idx in range(len(t0_s.rows)):
        s_row = [c.text for c in t0_s.rows[r_idx].cells]
        d_row = [c.text for c in t0_d.rows[r_idx].cells]
        assert s_row == d_row, f"Table 0 row {r_idx} mismatch!"
    print(">>> Table 0 (Table of Contents) is 100% UNTOUCHED and IDENTICAL.")

    # 4. Verify Table 2 (List of Figures)
    t2_s = src.tables[2]
    t2_d = dst.tables[2]
    assert len(t2_s.rows) == len(t2_d.rows)
    for r_idx in range(len(t2_s.rows)):
        s_row = [c.text for c in t2_s.rows[r_idx].cells]
        d_row = [c.text for c in t2_d.rows[r_idx].cells]
        assert s_row == d_row, f"Table 2 row {r_idx} mismatch!"
    print(">>> Table 2 (List of Figures) is 100% UNTOUCHED and IDENTICAL.")

    # 5. Verify Table 3 (List of Abbreviations)
    t3_s = src.tables[3]
    t3_d = dst.tables[3]
    assert len(t3_s.rows) == len(t3_d.rows)
    for r_idx in range(len(t3_s.rows)):
        s_row = [c.text for c in t3_s.rows[r_idx].cells]
        d_row = [c.text for c in t3_d.rows[r_idx].cells]
        assert s_row == d_row, f"Table 3 row {r_idx} mismatch!"
    print(">>> Table 3 (List of Abbreviations) is 100% UNTOUCHED and IDENTICAL.")

    # 6. Verify Table 1 (List of Tables)
    t1_d = dst.tables[1]
    expected_rows = [
        ['Sl. No.', 'Table Name', 'Table Caption', 'Page No.'],
        ['1', 'Table 1.1', 'Contribution Mapping Across Report Chapters', '4'],
        ['2', 'Table 2.1', 'Summary of Reviewed Literature and Agricultural AI Studies', '6'],
        ['3', 'Table 3.1', 'Summary of Research Gaps and Proposed KrishiAI Resolutions', '11'],
        ['4', 'Table 4.1', 'Software and Hardware Stack Used in KrishiAI', '13'],
        ['5', 'Table 4.2', 'Security and Integrity Verification Pipeline Functions', '21'],
        ['6', 'Table 5.1', 'Traceability Matrix Mapping Objectives to Source Modules', '24'],
        ['7', 'Table 6.1', 'REST API Endpoint Specification in Flask Backend', '29'],
        ['8', 'Table 6.2', 'Frontend UI State and Component Mapping', '29'],
        ['9', 'Table 7.1', '20-Week Work Breakdown Structure (WBS) and Milestones', '31'],
        ['10', 'Table 8.1', 'Mapping of Project Outcomes to UN Sustainable Development Goals', '34'],
        ['11', 'Table 9.1', 'Per-Class Performance Metrics (Precision, Recall, F1) on 350 Held-Out Real Photographs', '36'],
        ['12', 'Table 9.2', 'Three-Regime Empirical Benchmark Comparison', '37'],
        ['13', 'Table 9.3', 'Validation Set Calibration Comparison', '38'],
        ['14', 'Table 9.4', 'Out-of-Distribution Gating Matrix', '39'],
        ['15', 'Table 9.5', 'Automated Software Test Suite Execution Summary', '40'],
        ['16', 'Table C.1', 'Summary of Project Enclosures and Verification Artifacts', '54'],
        ['17', 'Table C.2', 'Mapping of KrishiAI with UN Sustainable Development Goals (SDGs)', '55']
    ]

    print("\n--- Verifying Table 1 Content ---")
    assert len(t1_d.rows) == len(expected_rows), f"Expected {len(expected_rows)} rows, got {len(t1_d.rows)}"
    for r_idx, exp in enumerate(expected_rows):
        actual = [c.text.strip() for c in t1_d.rows[r_idx].cells]
        print(f"Row {r_idx:2d}: {actual}")
        assert actual == exp, f"Row {r_idx} mismatch! Expected {exp}, got {actual}"

    print("\n>>> All 17 Table Entries and Table 1 structure are 100% VERIFIED!")

if __name__ == '__main__':
    audit()
