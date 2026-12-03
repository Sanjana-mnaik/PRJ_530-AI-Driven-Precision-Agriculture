import os
import docx

def audit():
    src_path = r'c:\PRJ-530\FINALREPORT\PART-B_KRISHIAI_FINAL.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_FIGURES_CORRECTED.docx'

    src = docx.Document(src_path)
    dst = docx.Document(dst_path)

    print("=== AUDITING PART B LIST OF FIGURES CORRECTION ===")
    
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

    # 4. Verify Table 1 (List of Tables)
    t1_s = src.tables[1]
    t1_d = dst.tables[1]
    assert len(t1_s.rows) == len(t1_d.rows)
    for r_idx in range(len(t1_s.rows)):
        s_row = [c.text for c in t1_s.rows[r_idx].cells]
        d_row = [c.text for c in t1_d.rows[r_idx].cells]
        assert s_row == d_row, f"Table 1 row {r_idx} mismatch!"
    print(">>> Table 1 (List of Tables) is 100% UNTOUCHED and IDENTICAL.")

    # 5. Verify Table 3 (List of Abbreviations)
    t3_s = src.tables[3]
    t3_d = dst.tables[3]
    assert len(t3_s.rows) == len(t3_d.rows)
    for r_idx in range(len(t3_s.rows)):
        s_row = [c.text for c in t3_s.rows[r_idx].cells]
        d_row = [c.text for c in t3_d.rows[r_idx].cells]
        assert s_row == d_row, f"Table 3 row {r_idx} mismatch!"
    print(">>> Table 3 (List of Abbreviations) is 100% UNTOUCHED and IDENTICAL.")

    # 6. Verify Table 2 (List of Figures)
    t2_d = dst.tables[2]
    expected_rows = [
        ['Sl. No.', 'Figure Name', 'Figure Caption', 'Page No.'],
        ['1', 'Figure 4.1', 'Proposed Full-Stack System Architecture of KrishiAI', '15'],
        ['2', 'Figure 4.2', 'End-to-End Foliar Pathology Diagnostic and Verification Workflow', '21'],
        ['3', 'Figure 6.1', 'MobileNetV2 Inverted Residual Architecture and Foliar Feature Extraction Flow', '27'],
        ['4', 'Figure 7.1', '20-Week Project Execution Gantt Chart Across Five Phases', '32'],
        ['5', 'Figure 9.1', 'Empirical Calibration Reliability Diagram (Optimal Temperature T* = 0.9075)', '38'],
        ['6', 'Figure 9.2', 'Three-Regime Domain Shift & Evaluation Analytics', '39'],
        ['7', 'Figure B.1', 'Application Home / Landing Dashboard Screen', '49'],
        ['8', 'Figure B.2', 'In-Browser WebRTC Camera Stream and Image Upload Interface', '49'],
        ['9', 'Figure B.3', 'Diagnostic Result and Calibrated Confidence Display', '50'],
        ['10', 'Figure B.4', 'Evidence-Based Agronomic Management Guidance & PPE Safety', '50'],
        ['11', 'Figure B.5', 'Authenticated Agronomist Expert Review Interface', '51'],
        ['12', 'Figure B.6', 'Cryptographic Blockchain Audit Ledger Explorer', '51'],
        ['13', 'Figure B.7', 'Farmer Diagnostic History and Field Longitudinal Tracking', '52'],
        ['14', 'Figure B.8', 'Administrative Telemetry and System Health Console', '52'],
        ['15', 'Figure C.1', 'Official NCDTE-26 Conference Acceptance Notification Email (Paper ID: TR1013)', '53'],
        ['16', 'Figure C.2', 'Institutional Similarity Index / Plagiarism Screening Report (4.0% Overall Similarity)', '54'],
        ['17', 'Figure C.3', 'Mapping of KrishiAI with United Nations Sustainable Development Goals (SDGs)', '55']
    ]

    print("\n--- Verifying Table 2 Content ---")
    assert len(t2_d.rows) == len(expected_rows)
    for r_idx, exp in enumerate(expected_rows):
        actual = [c.text.strip() for c in t2_d.rows[r_idx].cells]
        print(f"Row {r_idx:2d}: {actual}")
        assert actual == exp, f"Row {r_idx} mismatch! Expected {exp}, got {actual}"

    print("\n>>> All 17 Figure Entries and Table 2 structure are 100% VERIFIED!")

if __name__ == '__main__':
    audit()
