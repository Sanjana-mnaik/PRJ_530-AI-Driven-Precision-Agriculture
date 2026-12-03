import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def format_heading(p, text, size_pt, align=WD_ALIGN_PARAGRAPH.LEFT, keep_with_next=True, page_break_before=False):
    p.text = text
    p.alignment = align
    p.paragraph_format.keep_with_next = keep_with_next
    p.paragraph_format.page_break_before = page_break_before
    p.paragraph_format.space_before = Pt(size_pt * 0.75)
    p.paragraph_format.space_after = Pt(size_pt * 0.35)
    p.paragraph_format.line_spacing = 1.15
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(size_pt)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

def format_body(p, text, page_break_before=False, keep_with_next=False, space_after=4):
    p.text = text
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.page_break_before = page_break_before
    p.paragraph_format.keep_with_next = keep_with_next
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = False
        r.font.color.rgb = RGBColor(0, 0, 0)

def correct_chapter_2():
    src_path = 'FINALREPORT/PART-C_KRISHIAI_FINAL.docx'
    dst_path = 'FINALREPORT/PART-C_KRISHIAI_CH2_CORRECTED.docx'

    print(f"Loading {src_path}...")
    doc = docx.Document(src_path)

    # Verify Chapter 2 and Chapter 3 paragraph positions
    ch2_idx = None
    ch3_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == 'CHAPTER 2':
            ch2_idx = i
        elif p.text.strip() == 'CHAPTER 3':
            ch3_idx = i
            break

    print(f"Original Chapter 2 starts at paragraph {ch2_idx}, Chapter 3 starts at paragraph {ch3_idx}")
    assert ch2_idx is not None and ch3_idx is not None

    # Original text blocks to preserve 100% verbatim
    p20_text = doc.paragraphs[20].text.strip()
    p21_text = doc.paragraphs[21].text.strip()
    p23_text = doc.paragraphs[23].text.strip()
    p24_text = doc.paragraphs[24].text.strip()
    p26_text = doc.paragraphs[26].text.strip()

    # 1. Heading: 2.1 INTRODUCTION TO RELATED WORK
    format_heading(doc.paragraphs[19], '2.1 INTRODUCTION TO RELATED WORK', 16)
    format_body(doc.paragraphs[20], p20_text, space_after=6)

    # 2. Heading: 2.2 SURVEY OF EXISTING SYSTEMS
    format_heading(doc.paragraphs[21], '2.2 SURVEY OF EXISTING SYSTEMS', 16)
    format_body(doc.paragraphs[22], p21_text, space_after=6)
    format_body(doc.paragraphs[23], p23_text, space_after=6)
    format_body(doc.paragraphs[24], p24_text, space_after=6)
    format_body(doc.paragraphs[25], p26_text, space_after=6)

    # Intro text for Table 2.1
    table_intro = "Table 2.1 summarizes the reviewed literature and agricultural AI studies, contrasting their core mechanisms, focus areas, and real-world agricultural implications."
    format_body(doc.paragraphs[26], table_intro, keep_with_next=True, space_after=4)

    # Paragraph 27 is the Table 2.1 caption
    p27 = doc.paragraphs[27]
    p27.text = "Table 2.1. Summary of Reviewed Literature and Agricultural AI Studies"
    p27.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p27.paragraph_format.keep_with_next = True
    p27.paragraph_format.space_before = Pt(6)
    p27.paragraph_format.space_after = Pt(4)
    for r in p27.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)

    # Now, between Table 2.1 and Chapter 3, we add:
    # 2.3 RESEARCH GAPS IDENTIFIED
    # 2.4 OBJECTIVES OF THE STUDY
    # 2.5 SUMMARY
    p_ch3 = None
    for p in doc.paragraphs:
        if p.text.strip() == 'CHAPTER 3':
            p_ch3 = p
            break

    # Paragraph 2.3 RESEARCH GAPS IDENTIFIED
    p_2_3_h = p_ch3.insert_paragraph_before()
    format_heading(p_2_3_h, '2.3 RESEARCH GAPS IDENTIFIED', 16)

    p_2_3_b1 = p_ch3.insert_paragraph_before()
    p_2_3_text1 = (
        "A critical synthesis of the surveyed foliar pathology and agricultural AI literature reveals five fundamental "
        "operational and architectural gaps in contemporary crop diagnostic systems:"
    )
    format_body(p_2_3_b1, p_2_3_text1, space_after=4)

    gap_items = [
        "1. Laboratory vs. In-the-Wild Generalization Divide: Models trained on homogeneous laboratory datasets (PlantVillage) suffer accuracy drops exceeding 50% when tested on natural field imagery (PlantDoc) featuring variable lighting, soil textures, and co-occurring weeds.",
        "2. Uncalibrated Deep Network Overconfidence: Standard deep CNN backbones output overconfident posterior probabilities on out-of-distribution foliage, damaged leaves, or non-crop photographs, creating substantial hazards for real-world smallholders.",
        "3. Arbitrary Diagnostic Constraints and Forced Predictions: Commercial tools frequently force users to pre-select a crop category and slice model logits, blinding the classifier to cross-crop botanical misidentifications and preventing open-set rejection.",
        "4. Disconnect from Clinical Agronomic and IPM Protocols: Automated diagnostics typically terminate at raw pathogen class names without providing actionable epidemiological severity ratings, Integrated Pest Management (IPM) guidelines, mandatory pre-harvest intervals, or personal protective equipment warnings.",
        "5. Lack of Verifiable Cryptographic Provenance: Diagnostic platforms fail to maintain tamper-evident audit logs of past model predictions and agronomist validations, preventing longitudinal field tracking and retrospective review."
    ]
    for g in gap_items:
        p_g = p_ch3.insert_paragraph_before()
        format_body(p_g, g, space_after=3)

    # Paragraph 2.4 OBJECTIVES OF THE STUDY
    p_2_4_h = p_ch3.insert_paragraph_before()
    format_heading(p_2_4_h, '2.4 OBJECTIVES OF THE STUDY', 16)

    p_2_4_b1 = p_ch3.insert_paragraph_before()
    p_2_4_text1 = (
        "In response to the fundamental research gaps identified in the literature, this study establishes five core technical "
        "objectives governing the architecture, mathematical modeling, and engineering of KrishiAI:"
    )
    format_body(p_2_4_b1, p_2_4_text1, space_after=4)

    obj_items = [
        "• Objective 1 (Pre-Inference Vision Validation): Construct an automated multi-stage pre-inference validation pipeline enforcing minimum resolution (64×64), Laplacian focus blur variance (σ² ≥ 0.00015), and foliar green pigmentation ratios (≥ 15%) to screen unreadable or non-plant inputs before inference.",
        "• Objective 2 (Edge-Friendly MobileNetV2 Vision Core): Design, train, and validate an edge-optimized PyTorch MobileNetV2 vision backbone across 14 target classes spanning five staple crops (Corn, Grape, Pepper, Potato, Tomato) achieving ≥ 98% laboratory benchmark classification accuracy.",
        "• Objective 3 (Post-Hoc Probability Calibration and Dual Gating): Implement post-hoc temperature scaling (T* = 0.9075) to minimize Expected Calibration Error (ECE), and enforce dual uncertainty gating using predictive Shannon entropy (H_norm > 0.72) and Maximum Softmax Probability (c_AI < 45%).",
        "• Objective 4 (Unconstrained Multi-Class Prediction & Conflict Auditing): Eliminate artificial logit slicing by computing concurrent probabilities across all 14 classes, deploying an automated cross-family conflict auditor that enforces an emergency chemical hold on mismatched crop selections.",
        "• Objective 5 (Agronomic Vulnerability Index & Tamper-Evident Ledger): Formulate a multi-factor Agronomic Vulnerability Index (AVI, 0–100) based on FAO/ICAR guidelines, and integrate an immutable local SHA-256 blockchain audit ledger with Proof-of-Work nonces for verifiable diagnostic provenance."
    ]
    for o in obj_items:
        p_o = p_ch3.insert_paragraph_before()
        format_body(p_o, o, space_after=3)

    # Paragraph 2.5 SUMMARY
    p_2_5_h = p_ch3.insert_paragraph_before()
    format_heading(p_2_5_h, '2.5 SUMMARY', 16)

    p_2_5_b = p_ch3.insert_paragraph_before()
    p_2_5_text = (
        "This chapter reviewed foundational literature spanning foliar pathology CNNs, edge-efficient vision backbones, field domain "
        "shift benchmarks, probability calibration, out-of-distribution uncertainty gating, Integrated Pest Management protocols, "
        "and cryptographic blockchain provenance. The synthesis of reviewed studies established the algorithmic and operational "
        "foundation for KrishiAI while exposing critical research gaps in current agricultural AI systems. These literature-identified "
        "gaps directly inform the five primary objectives of this study. To address these limitations systematically, Chapter 3 "
        "presents a detailed, rigorous analysis of the specific operational failure modes, domain collapse vulnerabilities, and "
        "technical deficiencies observed across contemporary crop health monitoring systems."
    )
    format_body(p_2_5_b, p_2_5_text, space_after=6)

    # Ensure Chapter 3 retains its page_break_before = True
    p_ch3.paragraph_format.page_break_before = True

    # Save to PART-C_KRISHIAI_CH2_CORRECTED.docx
    print(f"Saving corrected document to {dst_path}...")
    doc.save(dst_path)
    print("Correction successful!")

if __name__ == "__main__":
    correct_chapter_2()
