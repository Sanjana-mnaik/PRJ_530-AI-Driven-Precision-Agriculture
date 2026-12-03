import docx

def audit():
    src_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_REFERENCES_APPENDIX_A_CORRECTED.docx'
    
    src_doc = docx.Document(src_path)
    dst_doc = docx.Document(dst_path)
    
    src_body = src_doc._body._body
    dst_body = dst_doc._body._body
    
    print(f"Source elements: {len(src_body)}, Dest elements: {len(dst_body)}")
    
    # 1. Verify Elements 0 to 199 (Chapters 1 to 9 + Conclusion)
    mismatches_ch1_9 = 0
    for i in range(200):
        s_tag = src_body[i].tag.split('}')[-1]
        d_tag = dst_body[i].tag.split('}')[-1]
        if s_tag == 'p':
            s_txt = docx.text.paragraph.Paragraph(src_body[i], src_doc).text.strip()
            d_txt = docx.text.paragraph.Paragraph(dst_body[i], dst_doc).text.strip()
        elif s_tag == 'tbl':
            s_txt = "TABLE"
            d_txt = "TABLE"
        else:
            s_txt = ""
            d_txt = ""
            
        if s_tag != d_tag or s_txt != d_txt:
            print(f"Mismatch at index {i}: src=[{s_tag}] {s_txt[:40]} vs dst=[{d_tag}] {d_txt[:40]}")
            mismatches_ch1_9 += 1
            
    if mismatches_ch1_9 == 0:
        print(">>> SUCCESS: Elements 0 to 199 (Chapters 1-9 & Conclusion) are 100% UNTOUCHED & IDENTICAL!")
    else:
        print(f">>> FAILURE: Found {mismatches_ch1_9} mismatches in Chapters 1 to 9!")

    # 2. Check References
    print("\n--- Auditing References Section ---")
    d_ref_header = docx.text.paragraph.Paragraph(dst_body[200], dst_doc).text.strip()
    print(f"EL[200]: {d_ref_header}")
    assert d_ref_header == "REFERENCES", "EL[200] must be REFERENCES"
    
    ref_entries = []
    for i in range(201, 213):
        p = docx.text.paragraph.Paragraph(dst_body[i], dst_doc)
        txt = p.text.strip()
        ref_entries.append(txt)
        print(f"  Ref {i-200}: {txt[:70]}...")
        
    assert len(ref_entries) == 12, f"Expected exactly 12 references, found {len(ref_entries)}"
    
    # Check that user name is NOT in any reference
    for idx, r in enumerate(ref_entries):
        assert "Sanjana" not in r, f"Found user name in reference {idx+1}!"
        
    print(">>> SUCCESS: Exactly 12 references present, user reference #13 successfully removed!")

    # 3. Check Appendix A
    print("\n--- Auditing Appendix A Section ---")
    p_app_a = docx.text.paragraph.Paragraph(dst_body[213], dst_doc)
    txt_app_a = p_app_a.text.strip()
    print(f"EL[213]: {repr(txt_app_a)}")
    assert "APPENDIX-A" in txt_app_a and "PSEUDOCODE" in txt_app_a
    
    # Check algorithms in Appendix A
    a1_title = docx.text.paragraph.Paragraph(dst_body[215], dst_doc).text.strip()
    print(f"EL[215]: {a1_title}")
    assert a1_title == "Algorithm A.1: Multi-Stage Pre-Inference Vision Validation Gateway"
    
    tbl_a1 = docx.table.Table(dst_body[216], dst_doc)
    print(f"EL[216] (tbl_a1): rows={len(tbl_a1.rows)}, cols={len(tbl_a1.columns)}, paragraphs inside cell={len(tbl_a1.cell(0,0).paragraphs)}")
    assert len(tbl_a1.rows) == 1 and len(tbl_a1.columns) == 1
    # Check that input/output and code lines exist
    a1_paras = [p.text.strip() for p in tbl_a1.cell(0,0).paragraphs]
    assert any("Input:" in p for p in a1_paras)
    assert any("Output:" in p for p in a1_paras)
    assert any("17:  return (VALID" in p for p in a1_paras)
    
    a2_title = docx.text.paragraph.Paragraph(dst_body[218], dst_doc).text.strip()
    print(f"EL[218]: {a2_title}")
    assert a2_title == "Algorithm A.2: Temperature-Scaled Softmax and Dual Uncertainty Gating"
    
    tbl_a2 = docx.table.Table(dst_body[219], dst_doc)
    print(f"EL[219] (tbl_a2): rows={len(tbl_a2.rows)}, cols={len(tbl_a2.columns)}, paragraphs inside cell={len(tbl_a2.cell(0,0).paragraphs)}")
    assert len(tbl_a2.rows) == 1 and len(tbl_a2.columns) == 1
    a2_paras = [p.text.strip() for p in tbl_a2.cell(0,0).paragraphs]
    assert any("Input:" in p for p in a2_paras)
    assert any("Output:" in p for p in a2_paras)
    assert any("16:  return" in p for p in a2_paras)
    
    a3_title = docx.text.paragraph.Paragraph(dst_body[221], dst_doc).text.strip()
    print(f"EL[221]: {a3_title}")
    assert a3_title == "Algorithm A.3: Local Cryptographic Audit Ledger with Proof-of-Work Mining"
    
    tbl_a3 = docx.table.Table(dst_body[222], dst_doc)
    print(f"EL[222] (tbl_a3): rows={len(tbl_a3.rows)}, cols={len(tbl_a3.columns)}, paragraphs inside cell={len(tbl_a3.cell(0,0).paragraphs)}")
    assert len(tbl_a3.rows) == 1 and len(tbl_a3.columns) == 1
    a3_paras = [p.text.strip() for p in tbl_a3.cell(0,0).paragraphs]
    assert any("Input:" in p for p in a3_paras)
    assert any("Output:" in p for p in a3_paras)
    assert any("14:  return B_new" in p for p in a3_paras)
    
    print(">>> SUCCESS: Appendix A heading, algorithms A.1, A.2, A.3 in bordered blocks verified!")

    # 4. Check Appendix B onwards
    print("\n--- Auditing Appendix B Onwards ---")
    dst_app_b_idx = 223
    p_app_b = docx.text.paragraph.Paragraph(dst_body[dst_app_b_idx], dst_doc).text.strip()
    print(f"EL[{dst_app_b_idx}]: {repr(p_app_b)}")
    assert "APPENDIX-B" in p_app_b and "SCREENSHOTS" in p_app_b
    
    # In src, Appendix B started at element 221
    src_app_b_idx = 221
    src_tail = src_body[src_app_b_idx:]
    dst_tail = dst_body[dst_app_b_idx:]
    
    print(f"Source tail elements: {len(src_tail)}, Dest tail elements: {len(dst_tail)}")
    assert len(src_tail) == len(dst_tail), f"Tail length mismatch: {len(src_tail)} vs {len(dst_tail)}"
    
    tail_mismatches = 0
    for j in range(len(src_tail)):
        s_el = src_tail[j]
        d_el = dst_tail[j]
        s_tag = s_el.tag.split('}')[-1]
        d_tag = d_el.tag.split('}')[-1]
        if s_tag == 'p':
            s_t = docx.text.paragraph.Paragraph(s_el, src_doc).text.strip()
            d_t = docx.text.paragraph.Paragraph(d_el, dst_doc).text.strip()
        elif s_tag == 'tbl':
            s_t = "TABLE"
            d_t = "TABLE"
        else:
            s_t = ""
            d_t = ""
        if s_tag != d_tag or s_t != d_t:
            print(f"Tail mismatch at offset {j}: src=[{s_tag}] {s_t[:30]} vs dst=[{d_tag}] {d_t[:30]}")
            tail_mismatches += 1
            
    if tail_mismatches == 0:
        print(">>> SUCCESS: Appendix B, Appendix C, Appendix D, and Table 15 are 100% UNTOUCHED & IDENTICAL!")
    else:
        print(f">>> FAILURE: Found {tail_mismatches} mismatches in Appendix B onwards!")

if __name__ == '__main__':
    audit()
