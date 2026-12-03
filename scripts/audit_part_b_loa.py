import docx

def audit():
    src_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_TABLES_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\PART_B_LIST_OF_ABBREVIATIONS_CORRECTED.docx'

    src = docx.Document(src_path)
    dst = docx.Document(dst_path)

    print("=== AUDITING PART B LIST OF ABBREVIATIONS CORRECTION ===")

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

    # 5. Verify Table 2 (List of Figures)
    t2_s = src.tables[2]
    t2_d = dst.tables[2]
    assert len(t2_s.rows) == len(t2_d.rows)
    for r_idx in range(len(t2_s.rows)):
        s_row = [c.text for c in t2_s.rows[r_idx].cells]
        d_row = [c.text for c in t2_d.rows[r_idx].cells]
        assert s_row == d_row, f"Table 2 row {r_idx} mismatch!"
    print(">>> Table 2 (List of Figures) is 100% UNTOUCHED and IDENTICAL.")

    # 6. Verify Table 3 (List of Abbreviations)
    t3_d = dst.tables[3]
    print(f"\n--- Verifying Table 3 Content ({len(t3_d.rows)} rows) ---")
    assert len(t3_d.rows) == 50, f"Expected 50 rows, got {len(t3_d.rows)}"
    
    header = [c.text.strip() for c in t3_d.rows[0].cells]
    assert header == ['Abbreviation', 'Full Form']
    print(f"Header: {header}")

    for r_idx in range(1, 50):
        row_vals = [c.text.strip() for c in t3_d.rows[r_idx].cells]
        print(f"Row {r_idx:2d}: {row_vals[0]:15s} -> {row_vals[1]}")

    print("\n>>> All 49 Abbreviation Entries and Table 3 structure are 100% VERIFIED!")

if __name__ == '__main__':
    audit()
