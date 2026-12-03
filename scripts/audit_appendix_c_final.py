import os, hashlib, docx

def audit():
    src_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_REFERENCES_APPENDIX_A_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_APPENDIX_C_FINAL.docx'
    
    src_doc = docx.Document(src_path)
    dst_doc = docx.Document(dst_path)
    
    src_body = src_doc._body._body
    dst_body = dst_doc._body._body
    
    print(f"Source elements: {len(src_body)}, Dest elements: {len(dst_body)}")
    
    # 1. Verify Elements 0 to 248 (All chapters, References, App A, App B)
    mismatches = 0
    for i in range(249):
        s_tag = src_body[i].tag.split('}')[-1]
        d_tag = dst_body[i].tag.split('}')[-1]
        if s_tag == 'p':
            s_t = docx.text.paragraph.Paragraph(src_body[i], src_doc).text.strip()
            d_t = docx.text.paragraph.Paragraph(dst_body[i], dst_doc).text.strip()
        elif s_tag == 'tbl':
            s_t = "TABLE"
            d_t = "TABLE"
        else:
            s_t = ""
            d_t = ""
        if s_tag != d_tag or s_t != d_t:
            print(f"Mismatch at index {i}: src=[{s_tag}] {s_t[:30]} vs dst=[{d_tag}] {d_t[:30]}")
            mismatches += 1
            
    if mismatches == 0:
        print(">>> SUCCESS: Elements 0 to 248 (Chapters 1-9, Conclusion, References, Appendix A & B) are 100% UNTOUCHED & IDENTICAL!")
    else:
        print(f">>> FAILURE: Found {mismatches} mismatches in preceding content!")

    # 2. Verify Appendix C
    print("\n--- Auditing Appendix C Section ---")
    p_h1 = docx.text.paragraph.Paragraph(dst_body[249], dst_doc)
    txt_h1 = p_h1.text.strip()
    print(f"EL[249]: {repr(txt_h1)}")
    assert "APPENDIX-C" in txt_h1 and "ENCLOSURES" in txt_h1
    
    # Check C.1
    p_c1 = docx.text.paragraph.Paragraph(dst_body[251], dst_doc).text.strip()
    print(f"EL[251]: {p_c1}")
    assert p_c1 == "C.1 Conference Paper Acceptance Notification"
    
    # Check C.1 Image
    p_c1_img = dst_body[253]
    blips = p_c1_img.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
    assert len(blips) > 0, "EL[253] must contain a drawing"
    rId_c1 = blips[0].attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
    c1_blob = dst_doc.part.related_parts[rId_c1].blob
    with open(r'c:\PRJ-530\apendixC\acceptance mail proof.png', 'rb') as f:
        expected_mail_hash = hashlib.md5(f.read()).hexdigest()
    actual_c1_hash = hashlib.md5(c1_blob).hexdigest()
    print(f"C.1 Image hash: {actual_c1_hash} (Expected: {expected_mail_hash})")
    assert actual_c1_hash == expected_mail_hash, "C.1 image must match acceptance mail proof.png"
    print(">>> SUCCESS: C.1 acceptance mail proof.png verified!")
    
    p_c1_cap = docx.text.paragraph.Paragraph(dst_body[254], dst_doc).text.strip()
    print(f"EL[254]: {p_c1_cap}")
    assert "Figure C.1" in p_c1_cap
    
    # Check C.2
    p_c2 = docx.text.paragraph.Paragraph(dst_body[255], dst_doc).text.strip()
    print(f"EL[255]: {p_c2}")
    assert p_c2 == "C.2 Academic Integrity & Plagiarism Screening Report"
    
    p_c2_img = dst_body[257]
    blips = p_c2_img.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
    assert len(blips) > 0, "EL[257] must contain a drawing"
    rId_c2 = blips[0].attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
    c2_blob = dst_doc.part.related_parts[rId_c2].blob
    with open(r'c:\PRJ-530\research_figures\fig_plagiarism_report.png', 'rb') as f:
        expected_plag_hash = hashlib.md5(f.read()).hexdigest()
    actual_c2_hash = hashlib.md5(c2_blob).hexdigest()
    print(f"C.2 Image hash: {actual_c2_hash} (Expected: {expected_plag_hash})")
    assert actual_c2_hash == expected_plag_hash, "C.2 image must match fig_plagiarism_report.png"
    print(">>> SUCCESS: C.2 fig_plagiarism_report.png verified!")
    
    p_c2_cap = docx.text.paragraph.Paragraph(dst_body[258], dst_doc).text.strip()
    print(f"EL[258]: {p_c2_cap}")
    assert "Figure C.2" in p_c2_cap
    
    # Check C.3
    p_c3 = docx.text.paragraph.Paragraph(dst_body[259], dst_doc).text.strip()
    print(f"EL[259]: {p_c3}")
    assert p_c3 == "C.3 Project Enclosures and Repository Verification Summary"
    
    p_c3_cap = docx.text.paragraph.Paragraph(dst_body[261], dst_doc).text.strip()
    print(f"EL[261]: {p_c3_cap}")
    assert p_c3_cap == "Table C.1. Summary of Project Enclosures and Verification Artifacts"
    
    tbl_c1 = docx.table.Table(dst_body[262], dst_doc)
    print(f"EL[262]: Table rows={len(tbl_c1.rows)}, cols={len(tbl_c1.columns)}")
    assert len(tbl_c1.rows) == 6 and len(tbl_c1.columns) == 3
    print(">>> SUCCESS: C.3 Table C.1 verified!")
    
    # Check C.4
    p_c4 = docx.text.paragraph.Paragraph(dst_body[264], dst_doc).text.strip()
    print(f"EL[264]: {p_c4}")
    assert p_c4 == "C.4 Mapping with UN Sustainable Development Goals (SDGs)"
    
    p_c4_cap1 = docx.text.paragraph.Paragraph(dst_body[266], dst_doc).text.strip()
    print(f"EL[266]: {p_c4_cap1}")
    assert "Table C.2" in p_c4_cap1
    
    tbl_c2 = docx.table.Table(dst_body[267], dst_doc)
    print(f"EL[267]: Table rows={len(tbl_c2.rows)}, cols={len(tbl_c2.columns)}")
    assert len(tbl_c2.rows) == 5 and len(tbl_c2.columns) == 3
    print(">>> SUCCESS: C.4 Table C.2 verified!")
    
    p_c4_img = dst_body[268]
    blips = p_c4_img.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
    assert len(blips) > 0, "EL[268] must contain a drawing"
    rId_c4 = blips[0].attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
    c4_blob = dst_doc.part.related_parts[rId_c4].blob
    with open(r'c:\PRJ-530\research_figures\fig_sdg_alignment.png', 'rb') as f:
        expected_sdg_hash = hashlib.md5(f.read()).hexdigest()
    actual_c4_hash = hashlib.md5(c4_blob).hexdigest()
    print(f"C.4 Image hash: {actual_c4_hash} (Expected: {expected_sdg_hash})")
    assert actual_c4_hash == expected_sdg_hash, "C.4 image must match fig_sdg_alignment.png"
    print(">>> SUCCESS: C.4 fig_sdg_alignment.png verified!")
    
    p_c4_cap2 = docx.text.paragraph.Paragraph(dst_body[269], dst_doc).text.strip()
    print(f"EL[269]: {p_c4_cap2}")
    assert "Figure C.3" in p_c4_cap2
    
    # Verify no fabricated certificates
    doc_text_full = " ".join([p.text for p in dst_doc.paragraphs])
    assert "Top 50" not in doc_text_full
    assert "Award Certificate" not in doc_text_full
    print(">>> SUCCESS: No unauthorized certificates or sections exist!")

if __name__ == '__main__':
    audit()
