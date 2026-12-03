import docx

def audit():
    src_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx'
    
    src_doc = docx.Document(src_path)
    dst_doc = docx.Document(dst_path)
    
    src_body = src_doc._body._body
    dst_body = dst_doc._body._body
    
    print(f"Source elements: {len(src_body)}, Dest elements: {len(dst_body)}")
    
    # 1. Verify Elements 0 to 137 (Chapters 1-7)
    mismatches_ch1_7 = 0
    for i in range(138):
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
            mismatches_ch1_7 += 1
    
    if mismatches_ch1_7 == 0:
        print(">>> SUCCESS: Elements 0 to 137 (Chapters 1 to 7) are 100% IDENTICAL!")
    else:
        print(f">>> FAILURE: Found {mismatches_ch1_7} mismatches in Chapters 1 to 7!")

    # 2. Find REFERENCES in dst_body
    dst_ref_idx = None
    for i, el in enumerate(dst_body):
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            p_text = docx.text.paragraph.Paragraph(el, dst_doc).text.strip()
            if p_text == "REFERENCES":
                dst_ref_idx = i
                break
            
    print(f"Dest REFERENCES element index: {dst_ref_idx}")
    
    # Verify References and Appendices
    src_ref_idx = 178
    mismatches_ref = 0
    src_tail = src_body[src_ref_idx:]
    dst_tail = dst_body[dst_ref_idx:]
    
    if len(src_tail) != len(dst_tail):
        print(f"Length mismatch in tail: src has {len(src_tail)} elements, dst has {len(dst_tail)} elements")
        mismatches_ref += 1
    
    for j in range(min(len(src_tail), len(dst_tail))):
        s_el = src_tail[j]
        d_el = dst_tail[j]
        s_tag = s_el.tag.split('}')[-1]
        d_tag = d_el.tag.split('}')[-1]
        if s_tag == 'p':
            s_txt = docx.text.paragraph.Paragraph(s_el, src_doc).text.strip()
            d_txt = docx.text.paragraph.Paragraph(d_el, dst_doc).text.strip()
        elif s_tag == 'tbl':
            s_txt = "TABLE"
            d_txt = "TABLE"
        else:
            s_txt = ""
            d_txt = ""
            
        if s_tag != d_tag or s_txt != d_txt:
            print(f"Tail mismatch at offset {j}: src=[{s_tag}] {s_txt[:40]} vs dst=[{d_tag}] {d_txt[:40]}")
            mismatches_ref += 1
            
    if mismatches_ref == 0:
        print(">>> SUCCESS: References and Appendices are 100% IDENTICAL!")
    else:
        print(f">>> FAILURE: Found {mismatches_ref} mismatches in References/Appendices!")

    # 3. Check headings and captions in Chapter 8, Chapter 9, Conclusion
    ch_slice = dst_body[138:dst_ref_idx]
    slice_p_texts = []
    slice_tags = []
    for el in ch_slice:
        t = el.tag.split('}')[-1]
        slice_tags.append(t)
        if t == 'p':
            slice_p_texts.append(docx.text.paragraph.Paragraph(el, dst_doc).text.strip())
        else:
            slice_p_texts.append("")
    
    required_headings = [
        "CHAPTER 8\nOUTCOMES",
        "8.1 Technical Deliverables and Quantitative Gains",
        "8.2 Mapping with Sustainable Development Goals (SDGs)",
        "Table 8.1. Mapping of Project Outcomes to UN Sustainable Development Goals",
        "8.3 Real-World Smallholder Applicability & Field Boundaries",
        "CHAPTER 9\nRESULTS AND DISCUSSION",
        "5.1 EXPERIMENTAL SETUP AND ENVIRONMENT",
        "5.2 PERFORMANCE METRICS USED",
        "Table 9.1. Per-Class Performance Metrics (Precision, Recall, F1) on 350 Held-Out Real Photographs",
        "5.3 COMPARATIVE RESULTS",
        "Table 9.2. Three-Regime Empirical Benchmark Comparison",
        "Figure 9.1. Empirical Calibration Reliability Diagram (Optimal Temperature T* = 0.9075)",
        "Table 9.3. Validation Set Calibration Comparison",
        "5.4 ANALYSIS AND INTERPRETATION OF RESULTS",
        "Table 9.4. Out-of-Distribution Gating Matrix",
        "Figure 9.2. Three-Regime Domain Shift & Evaluation Analytics",
        "5.5 DISCUSSION ON OUTCOMES",
        "Table 9.5. Automated Software Test Suite Execution Summary",
        "5.6 SUMMARY",
        "CONCLUSION AND FUTURE WORK",
        "SUMMARY OF CONTRIBUTIONS",
        "KEY FINDINGS",
        "LIMITATIONS OF THE STUDY",
        "SUGGESTIONS FOR FUTURE RESEARCH",
        "SUMMARY"
    ]
    
    print("\n--- Verifying Heading & Caption Checklist ---")
    all_found = True
    for item in required_headings:
        found = False
        for t in slice_p_texts:
            if t == item:
                found = True
                break
        if found:
            print(f" [PASS] {item.replace(chr(10), ' -- ')}")
        else:
            print(f" [FAIL] MISSING: {item.replace(chr(10), ' -- ')}")
            all_found = False
            
    if all_found:
        print(">>> SUCCESS: All prescribed headings, subheadings, and captions are PRESENT and exact!")
    else:
        print(">>> FAILURE: Some prescribed items were not found!")

    # 4. Check tables
    tbl_indices = [i for i, t in enumerate(slice_tags) if t == 'tbl']
    print(f"\nTotal tables in Chapter 8-Conclusion slice: {len(tbl_indices)} (Expected: 6)")
    for idx in tbl_indices:
        tbl = docx.table.Table(ch_slice[idx], dst_doc)
        hdr = [c.text.strip().replace('\n', ' ') for c in tbl.rows[0].cells]
        print(f"  Table with {len(tbl.rows)} rows, {len(tbl.columns)} cols. Header: {hdr}")
        
    # 5. Check drawings
    drawings_found = 0
    for el in ch_slice:
        if el.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing'):
            drawings_found += 1
    print(f"\nTotal drawings found in Chapter 8-Conclusion slice: {drawings_found} (Expected: 2)")

if __name__ == '__main__':
    audit()
