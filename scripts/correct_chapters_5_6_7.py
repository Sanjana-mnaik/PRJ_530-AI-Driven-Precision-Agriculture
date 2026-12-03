# -*- coding: utf-8 -*-
"""
correct_chapters_5_6_7.py
Executes the structural and content correction of Chapters 5, 6, and 7
for the KrishiAI Final Project Report (PRJ-530) to strictly comply with
the Part B Table of Contents heading hierarchy and reduce page expansion.

Source: FINALREPORT/PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx
Output: FINALREPORT/PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx
"""

import os
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SOURCE_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH4_FINAL_CORRECTED.docx"
TARGET_DOC = r"c:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_CH5_CH6_CH7_CORRECTED.docx"

def create_paragraph(doc, text="", style='Normal', align=WD_ALIGN_PARAGRAPH.JUSTIFY,
                     bold=False, size_pt=12.0, font_name="Times New Roman",
                     space_before_pt=None, space_after_pt=10.0, line_spacing=1.5,
                     keep_with_next=False, page_break_before=False):
    """Creates and returns an oxml paragraph element with precise formatting."""
    p = doc.add_paragraph(style=style)
    p.alignment = align
    p.paragraph_format.keep_with_next = keep_with_next
    p.paragraph_format.page_break_before = page_break_before
    if space_before_pt is not None:
        p.paragraph_format.space_before = Pt(space_before_pt)
    else:
        p.paragraph_format.space_before = None
    if space_after_pt is not None:
        p.paragraph_format.space_after = Pt(space_after_pt)
    else:
        p.paragraph_format.space_after = None
    p.paragraph_format.line_spacing = line_spacing

    if text:
        run = p.add_run(text)
        run.bold = bold
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        rPr = run._r.get_or_add_rPr()
        rFonts = OxmlElement('w:rFonts')
        rFonts.set(qn('w:ascii'), font_name)
        rFonts.set(qn('w:hAnsi'), font_name)
        rFonts.set(qn('w:cs'), font_name)
        rPr.append(rFonts)

    p_element = p._p
    p_element.getparent().remove(p_element)
    return p_element

def style_table_compact(tbl_elem, doc, font_size_pt=9.0, space_after_pt=1.0, line_spacing=1.05):
    """Styles a table element with compact padding, cantSplit rows, and clean typography."""
    tbl = docx.table.Table(tbl_elem, doc)
    for row in tbl.rows:
        trPr = row._tr.get_or_add_trPr()
        # cantSplit prevents awkward intra-row page breaks
        cantSplit = OxmlElement('w:cantSplit')
        trPr.append(cantSplit)
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            # remove existing tcMar if present and add compact padding
            for old_mar in tcPr.findall(qn('w:tcMar')):
                tcPr.remove(old_mar)
            tcMar = OxmlElement('w:tcMar')
            for m, val in [('top', '30'), ('bottom', '30'), ('left', '60'), ('right', '60')]:
                node = OxmlElement(f'w:{m}')
                node.set(qn('w:w'), val)
                node.set(qn('w:type'), 'dxa')
                tcMar.append(node)
            tcPr.append(tcMar)
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(space_after_pt)
                p.paragraph_format.line_spacing = line_spacing
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(font_size_pt)

def main():
    print(f"Loading source document: {SOURCE_DOC}")
    doc = docx.Document(SOURCE_DOC)
    body = doc._body._body

    # Locate Chapter 5 start and Chapter 8 start in body children
    ch5_start_idx = None
    ch8_start_idx = None

    for idx, child in enumerate(body):
        tag = child.tag.split('}')[-1]
        if tag == 'p':
            p = docx.text.paragraph.Paragraph(child, doc)
            txt = p.text.strip()
            if txt == 'CHAPTER 5' and ch5_start_idx is None:
                ch5_start_idx = idx
            elif txt == 'CHAPTER 8' and ch8_start_idx is None:
                ch8_start_idx = idx

    print(f"ch5_start_idx: {ch5_start_idx}, ch8_start_idx: {ch8_start_idx}")
    assert ch5_start_idx is not None, "CHAPTER 5 not found"
    assert ch8_start_idx is not None, "CHAPTER 8 not found"

    # Identify existing tables and figure drawings between Chapter 5 and Chapter 8
    target_slice = list(body)[ch5_start_idx:ch8_start_idx]
    tbl_5_1 = None
    tbl_6_1 = None
    tbl_6_2 = None
    tbl_7_1 = None
    fig_6_1_p = None
    fig_7_1_p = None

    for elem in target_slice:
        tag = elem.tag.split('}')[-1]
        if tag == 'tbl':
            tbl = docx.table.Table(elem, doc)
            c00 = tbl.cell(0, 0).text.strip()
            if c00 == 'ID':
                tbl_5_1 = elem
                print("Found Table 5.1 (Traceability Matrix)")
            elif 'HTTP Method' in c00:
                tbl_6_1 = elem
                print("Found Table 6.1 (REST API Endpoints)")
            elif 'UI Section' in c00:
                tbl_6_2 = elem
                print("Found Table 6.2 (Frontend UI State Mapping)")
            elif 'Phase' in c00:
                tbl_7_1 = elem
                print("Found Table 7.1 (20-Week WBS)")
        elif tag == 'p':
            p = docx.text.paragraph.Paragraph(elem, doc)
            if any('w:drawing' in r._r.xml for r in p.runs):
                if fig_6_1_p is None:
                    fig_6_1_p = elem
                    print("Found Figure 6.1 drawing paragraph")
                else:
                    fig_7_1_p = elem
                    print("Found Figure 7.1 drawing paragraph")

    assert tbl_5_1 is not None, "Table 5.1 not found"
    assert tbl_6_1 is not None, "Table 6.1 not found"
    assert tbl_6_2 is not None, "Table 6.2 not found"
    assert tbl_7_1 is not None, "Table 7.1 not found"
    assert fig_6_1_p is not None, "Figure 6.1 drawing not found"
    assert fig_7_1_p is not None, "Figure 7.1 drawing not found"

    # Style tables compactly to eliminate awkward page breaks and unnecessary expansion
    style_table_compact(tbl_5_1, doc, font_size_pt=9.0, space_after_pt=1.0, line_spacing=1.05)
    style_table_compact(tbl_6_1, doc, font_size_pt=8.5, space_after_pt=1.0, line_spacing=1.0)
    style_table_compact(tbl_6_2, doc, font_size_pt=8.5, space_after_pt=1.0, line_spacing=1.0)
    style_table_compact(tbl_7_1, doc, font_size_pt=9.0, space_after_pt=1.0, line_spacing=1.05)

    # Format figure drawing paragraphs
    p_f61 = docx.text.paragraph.Paragraph(fig_6_1_p, doc)
    p_f61.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_f61.paragraph_format.space_before = Pt(2.0)
    p_f61.paragraph_format.space_after = Pt(2.0)
    p_f61.paragraph_format.keep_with_next = True

    p_f71 = docx.text.paragraph.Paragraph(fig_7_1_p, doc)
    p_f71.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_f71.paragraph_format.space_before = Pt(2.0)
    p_f71.paragraph_format.space_after = Pt(2.0)
    p_f71.paragraph_format.keep_with_next = True

    ch8_p_elem = body[ch8_start_idx]

    # Build new elements for Chapters 5, 6, 7
    new_elements = []

    # ==========================================
    # CHAPTER 5: OBJECTIVES (EXACT PART B HEADING)
    # ==========================================
    p_ch5 = create_paragraph(doc, text="CHAPTER 5", align=WD_ALIGN_PARAGRAPH.CENTER,
                             bold=True, size_pt=16.0, space_before_pt=4.0, space_after_pt=2.0,
                             keep_with_next=True, page_break_before=True)
    new_elements.append(p_ch5)

    p_t5 = create_paragraph(doc, text="OBJECTIVES", align=WD_ALIGN_PARAGRAPH.CENTER,
                            bold=True, size_pt=16.0, space_before_pt=2.0, space_after_pt=4.0,
                            keep_with_next=True)
    new_elements.append(p_t5)

    p_5_intro = create_paragraph(
        doc,
        text="The primary objective of KrishiAI is to engineer an empirically validated, edge-deployable, and clinically governed precision agriculture decision-support system delivering real-time foliar pathology diagnostics and actionable Integrated Pest Management (IPM) advisories to smallholder farming communities. To fulfill this goal, KrishiAI executes five core technical objectives: (1) automated three-tier vision validation (image_validator.py) enforcing resolution (\u2265 64\u00d764), Laplacian focus blur (\u03c3\u00b2_Laplacian \u2265 0.00015), and foliar pigmentation (\u2265 15.0%) thresholds to intercept corrupt or non-plant inputs; (2) an edge-optimized MobileNetV2 vision backbone across 14 foliar classes achieving \u2265 98% laboratory benchmark accuracy with sub-100 ms mobile latency; (3) post-hoc probability calibration (T* = 0.9075) with dual uncertainty gating (c_AI < 0.45, H_norm > 0.72) to route ambiguous field samples to expert agronomists; (4) cross-crop conflict auditing with emergency chemical recommendation holds upon botanical mismatches; and (5) multi-factor Agronomic Vulnerability Index (AVI, scale 0\u2013100) risk quantification with an immutable SHA-256 blockchain audit ledger. Table 5.1 maps each objective to its repository module, verification test suite, and quantitative target metric.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=10.5, space_after_pt=3.0, line_spacing=1.2,
        keep_with_next=True
    )
    new_elements.append(p_5_intro)

    p_cap_t51 = create_paragraph(
        doc, text="Table 5.1. Traceability Matrix Mapping Objectives to Source Modules",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=10.5,
        space_before_pt=2.0, space_after_pt=2.0, keep_with_next=True
    )
    new_elements.append(p_cap_t51)
    new_elements.append(tbl_5_1)

    p_sp5 = create_paragraph(doc, text="", space_after_pt=0.0, line_spacing=1.0)
    new_elements.append(p_sp5)

    # ==========================================
    # CHAPTER 6: SYSTEM DESIGN AND IMPLEMENTATION (EXACT PART B HEADING)
    # ==========================================
    p_ch6 = create_paragraph(doc, text="CHAPTER 6", align=WD_ALIGN_PARAGRAPH.CENTER,
                             bold=True, size_pt=16.0, space_before_pt=6.0, space_after_pt=3.0,
                             keep_with_next=True, page_break_before=True)
    new_elements.append(p_ch6)

    p_t6 = create_paragraph(doc, text="SYSTEM DESIGN AND IMPLEMENTATION", align=WD_ALIGN_PARAGRAPH.CENTER,
                            bold=True, size_pt=16.0, space_before_pt=3.0, space_after_pt=5.0,
                            keep_with_next=True)
    new_elements.append(p_t6)

    p_6_intro = create_paragraph(
        doc,
        text="This chapter presents the concrete system design, software engineering implementation, algorithmic formulations, and component integration underpinning the KrishiAI platform. The architecture is engineered around a modular, edge-compatible paradigm connecting low-latency client acquisition directly to a robust Flask application backend, PyTorch computer vision pipelines, post-hoc statistical calibration routines, and an immutable cryptographic audit ledger.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=6.0, line_spacing=1.35
    )
    new_elements.append(p_6_intro)

    # 6.1 MODULE-WISE IMPLEMENTATION DETAILS (EXACT PART B HEADING)
    p_6_1 = create_paragraph(doc, text="6.1 MODULE-WISE IMPLEMENTATION DETAILS", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=14.0, space_before_pt=8.0, space_after_pt=3.0,
                             keep_with_next=True)
    new_elements.append(p_6_1)

    # 6.1.1 Data Preparation and Encoding Module (EXACT PART B HEADING)
    p_6_1_1 = create_paragraph(doc, text="6.1.1 Data Preparation and Encoding Module", align=WD_ALIGN_PARAGRAPH.LEFT,
                                bold=True, size_pt=13.0, space_before_pt=6.0, space_after_pt=2.0,
                                keep_with_next=True)
    new_elements.append(p_6_1_1)

    p_6_1_1_b1 = create_paragraph(
        doc,
        text="The Data Preparation and Encoding Module, encapsulated within ai/inference/image_validator.py and preprocessing utilities, intercepts raw media streams submitted via WebRTC or HTTP multipart uploads. Incoming images are decoded and subjected to sequential defensive verification filters: (1) dimension checking enforcing minimum 64 \u00d7 64 pixel resolution; (2) focus sharpness evaluation via discrete 2D Laplacian operator convolution, rejecting inputs with \u03c3\u00b2_Laplacian < 0.00015; and (3) chromatic foliar masking in the HSV color space, requiring at least 15.0% foliar pigmentation within the botanical hue spectrum (H \u2208 [25\u00b0, 85\u00b0] with S \u2265 0.15). Validated candidate frames are subsequently encoded into standardized PyTorch tensors: images are resized to 224 \u00d7 224 \u00d7 3 via bilinear interpolation, normalized to floating-point values in [0.0, 1.0], and standardized using ImageNet distribution parameters (\u03bc = [0.485, 0.456, 0.406], \u03c3 = [0.229, 0.224, 0.225]).",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=6.0, line_spacing=1.35
    )
    new_elements.append(p_6_1_1_b1)

    # 6.1.2 Sequence Construction and Windowing Module (EXACT PART B HEADING)
    p_6_1_2 = create_paragraph(doc, text="6.1.2 Sequence Construction and Windowing Module", align=WD_ALIGN_PARAGRAPH.LEFT,
                                bold=True, size_pt=13.0, space_before_pt=6.0, space_after_pt=2.0,
                                keep_with_next=True)
    new_elements.append(p_6_1_2)

    p_6_1_2_b1 = create_paragraph(
        doc,
        text="To transition from static single-frame diagnosis to longitudinal epidemiological monitoring, KrishiAI incorporates a temporal observation sequence and windowing pipeline. Implemented across advisory_service.py and diagnostic tracking routines, this module aggregates recurring field scans over time, organizing successive observations into temporal analysis windows. Each window captures the progression of calibrated pathogen probability distributions, informational Shannon entropy fluctuations, phenological growth stage transitions (from vegetative to fruiting), and cumulative microclimatic stressors (ambient temperature, relative humidity duration, and precipitation forecasts). Structuring diagnostic evidence into temporal sequences enables the Agronomic Vulnerability Index (AVI) engine to distinguish between acute transient foliar stress and progressive pathogen outbreaks, forecasting risk trajectories and evaluating the effectiveness of applied farm mitigations.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=6.0, line_spacing=1.35
    )
    new_elements.append(p_6_1_2_b1)

    # 6.1.3 Model Architecture and Model Training (EXACT PART B HEADING)
    p_6_1_3 = create_paragraph(doc, text="6.1.3 Model Architecture and Model Training", align=WD_ALIGN_PARAGRAPH.LEFT,
                                bold=True, size_pt=13.0, space_before_pt=6.0, space_after_pt=2.0,
                                keep_with_next=True)
    new_elements.append(p_6_1_3)

    p_6_1_3_b1 = create_paragraph(
        doc,
        text="The deep learning inference core is built upon an edge-optimized MobileNetV2 architecture (ai/model/crop_net.py, ai/inference/predictor.py). MobileNetV2 utilizes 17 inverted residual bottleneck blocks with depthwise separable convolutions (3 \u00d7 3 depthwise spatial convolutions and 1 \u00d7 1 pointwise projections) and linear bottlenecks, dramatically reducing parameter complexity (3.5M parameters) and computational demand (~300 MFLOPs) while preserving high-dimensional manifold representational capacity. The classification head maps the 1280-dimensional pooled feature vector into an unconstrained 14-class logit vector z \u2208 \u211d\u00b9\u2074. Post-hoc Platt temperature scaling (T* = 0.9075) calibrates the output softmax distribution, reducing validation Negative Log-Likelihood (NLL) from 0.040062 to 0.037789, Brier score from 0.020168 to 0.019578, and Expected Calibration Error (ECE) from 0.9821% to 0.9407%. Figure 6.1 illustrates the inverted residual bottleneck structure and foliar feature extraction flow.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=4.0, line_spacing=1.35
    )
    new_elements.append(p_6_1_3_b1)

    # Figure 6.1 Drawing and Caption
    new_elements.append(fig_6_1_p)
    p_cap_f61 = create_paragraph(
        doc, text="Figure 6.1. MobileNetV2 Inverted Residual Architecture and Foliar Feature Extraction Flow",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=10.5,
        space_before_pt=2.0, space_after_pt=6.0, keep_with_next=True
    )
    new_elements.append(p_cap_f61)

    # 6.2 ALGORITHMS (EXACT PART B HEADING)
    p_6_2 = create_paragraph(doc, text="6.2 ALGORITHMS", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=14.0, space_before_pt=8.0, space_after_pt=3.0,
                             keep_with_next=True)
    new_elements.append(p_6_2)

    p_6_2_b1 = create_paragraph(
        doc,
        text="The operational execution of KrishiAI is governed by three primary algorithmic procedures executing across the defensive gateway, deep inference pipeline, and immutable audit ledger:\n"
        "1. Defensive Pre-Inference Quality Verification: Convolves grayscale image I with the discrete 2D Laplacian operator kernel to compute focus sharpness variance \u03c3\u00b2_Laplacian = 1/(WH) \u2211 (\u2207\u00b2 I - \u03bc)\u00b2. Evaluates botanical green foliage coverage \u03c1_foliage = N_foliar / N_total in HSV color space. Rejects inputs if \u03c3\u00b2_Laplacian < 0.00015 or \u03c1_foliage < 15.0%.\n"
        "2. Calibrated Inference, Uncertainty Gating, and Conflict Auditing: Evaluates unconstrained logits across all 14 classes, applies temperature scaling p\u0302_i = exp(z_i / T*) / \u2211 exp(z_j / T*) with T* = 0.9075, evaluates Maximum Softmax Probability (c_AI = max p\u0302_i) and normalized Shannon entropy (H_norm = -1/ln(14) \u2211 p\u0302_i ln p\u0302_i). If the predicted crop family conflicts with user selection, KrishiAI activates an emergency Chemical Recommendation Hold.\n"
        "3. Agronomic Vulnerability Index and Proof-of-Work Notarization: Synthesizes pathogen base severity P_base \u2208 [10, 80], phenological stage multiplier M_stage \u2208 [0.8, 1.4], meteorological factor M_weather \u2208 [0.9, 1.3], and mitigation credits C_mitigation \u2208 [0, 20] into normalized AVI score: AVI = min(100, max(0, (P_base \u00d7 M_stage \u00d7 M_weather) - C_mitigation)). Serializes the diagnostic payload and mines SHA-256 Proof-of-Work nonce satisfying leading '00' condition (Difficulty = 2) for tamper-evident storage.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=6.0, line_spacing=1.35
    )
    new_elements.append(p_6_2_b1)

    # 6.3 SCREENSHOTS (EXACT PART B HEADING)
    p_6_3 = create_paragraph(doc, text="6.3 SCREENSHOTS", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=14.0, space_before_pt=8.0, space_after_pt=3.0,
                             keep_with_next=True)
    new_elements.append(p_6_3)

    p_6_3_b1 = create_paragraph(
        doc,
        text="The KrishiAI user interface is designed for intuitive accessibility across mobile smartphones and desktop workstations in rural environments. Key operational interface modules include: (1) Farmer Crop Health Analysis Interface, providing an interactive WebRTC camera viewfinder with real-time target reticle, file upload dropzone, crop species dropdown (Corn, Grape, Pepper, Potato, Tomato), and field context sliders for phenological growth stage, temperature, humidity, rainfall forecast, and mitigation actions; (2) Diagnostic Assessment and Clinical Advisory View, displaying the primary predicted foliar condition alongside calibrated confidence scores, predictive Shannon entropy gauges, and the color-coded Agronomic Vulnerability Index meter (enforcing prominent Chemical Recommendation Hold warnings upon crop family mismatches or high uncertainty, while presenting verified cultural sanitation and biofungicide remedies); and (3) Immutable Blockchain Explorer and Agronomist Review Console, providing an authenticated portal where certified extension specialists inspect unconfirmed diagnoses, review cryptographic SHA-256 block digests, examine mined PoW nonces, and append verifiable digital signatures to confirm or override AI findings. Comprehensive full-resolution interface screenshots documenting all operational views are compiled in Appendix B.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=6.0, line_spacing=1.35
    )
    new_elements.append(p_6_3_b1)

    # 6.4 INTEGRATION OF COMPONENTS (EXACT PART B HEADING)
    p_6_4 = create_paragraph(doc, text="6.4 INTEGRATION OF COMPONENTS", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=14.0, space_before_pt=8.0, space_after_pt=3.0,
                             keep_with_next=True)
    new_elements.append(p_6_4)

    p_6_4_b1 = create_paragraph(
        doc,
        text="The KrishiAI system seamlessly integrates frontend presentation, application routing, deep vision inference, agronomic reasoning, and cryptographic persistence through asynchronous REST communication. The web client coordinates camera streaming via HTML5 WebRTC and transmits payloads via multipart HTTP POST to the backend /predict endpoint. The Flask backend coordinates image validation, MobileNetV2 inference, temperature calibration, AVI computation, and blockchain logging before returning structured JSON responses to Chart.js visualization components. Table 6.1 details the Flask backend REST API route specifications, and Table 6.2 maps the full-stack UI state machine to underlying DOM controls.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=4.0, line_spacing=1.35
    )
    new_elements.append(p_6_4_b1)

    # Table 6.1 Caption and Table 6.1
    p_cap_t61 = create_paragraph(
        doc, text="Table 6.1. REST API Endpoint Specification in Flask Backend",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=10.5,
        space_before_pt=3.0, space_after_pt=2.0, keep_with_next=True
    )
    new_elements.append(p_cap_t61)
    new_elements.append(tbl_6_1)

    # Table 6.2 Caption and Table 6.2
    p_cap_t62 = create_paragraph(
        doc, text="Table 6.2. Frontend UI State and Component Mapping",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=10.5,
        space_before_pt=4.0, space_after_pt=2.0, keep_with_next=True
    )
    new_elements.append(p_cap_t62)
    new_elements.append(tbl_6_2)

    # 6.5 SUMMARY (EXACT PART B HEADING)
    p_6_5 = create_paragraph(doc, text="6.5 SUMMARY", align=WD_ALIGN_PARAGRAPH.LEFT,
                             bold=True, size_pt=14.0, space_before_pt=8.0, space_after_pt=3.0,
                             keep_with_next=True)
    new_elements.append(p_6_5)

    p_6_5_b1 = create_paragraph(
        doc,
        text="Chapter 6 detailed the modular implementation, core algorithms, user interfaces, and full-stack integration of KrishiAI. By uniting pre-inference OpenCV validation, PyTorch MobileNetV2 deep learning, post-hoc Platt temperature scaling, agronomic conflict auditing, and SQLite blockchain notarization within an accessible web architecture, the system provides an end-to-end operational tool for verified crop health monitoring. Chapter 7 documents the project execution timeline, Work Breakdown Structure, and milestone delivery schedule across the 20-week development lifecycle.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.5, space_after_pt=6.0, line_spacing=1.35
    )
    new_elements.append(p_6_5_b1)

    p_sp6 = create_paragraph(doc, text="", space_after_pt=0.0, line_spacing=1.0)
    new_elements.append(p_sp6)

    # ==========================================
    # CHAPTER 7: TIMELINE FOR EXECUTION OF PROJECT (EXACT PART B HEADING)
    # ==========================================
    p_ch7 = create_paragraph(doc, text="CHAPTER 7", align=WD_ALIGN_PARAGRAPH.CENTER,
                             bold=True, size_pt=16.0, space_before_pt=6.0, space_after_pt=3.0,
                             keep_with_next=True, page_break_before=True)
    new_elements.append(p_ch7)

    p_t7 = create_paragraph(doc, text="TIMELINE FOR EXECUTION OF PROJECT", align=WD_ALIGN_PARAGRAPH.CENTER,
                            bold=True, size_pt=16.0, space_before_pt=3.0, space_after_pt=5.0,
                            keep_with_next=True)
    new_elements.append(p_t7)

    p_7_intro = create_paragraph(
        doc,
        text="The KrishiAI project was planned and executed across a structured 20-week academic engineering schedule organized into five sequential phases: (1) Phase 1: Problem Formulation, Dataset Curation & Literature Audit (Weeks 1\u20134, Milestone M1: Dataset Frozen & Audited); (2) Phase 2: MobileNetV2 Architecture Design, Training & Baseline Evaluation (Weeks 5\u20138, Milestone M2: Baseline Checkpoint Verified); (3) Phase 3: Post-Hoc Temperature Calibration & Uncertainty Gating (Weeks 9\u201312, Milestone M3: Calibrated Core Active with T* = 0.9075); (4) Phase 4: Full-Stack Integration, WebRTC Viewfinder & Blockchain Ledger (Weeks 13\u201316, Milestone M4: End-to-End System Integration & 82 Automated Tests Passed); and (5) Phase 5: External Benchmarking, Regression Testing & Research Publication (Weeks 17\u201320, Milestone M5: NCDTE-26 Conference Acceptance & Final Project Submission). Table 7.1 details the Work Breakdown Structure and milestone deliverables, and Figure 7.1 presents the project execution Gantt chart.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, size_pt=11.0, space_after_pt=4.0, line_spacing=1.25
    )
    new_elements.append(p_7_intro)

    # Table 7.1 Caption and Table 7.1
    p_cap_t71 = create_paragraph(
        doc, text="Table 7.1. 20-Week Work Breakdown Structure (WBS) and Milestones",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=10.5,
        space_before_pt=2.0, space_after_pt=2.0, keep_with_next=True
    )
    new_elements.append(p_cap_t71)
    new_elements.append(tbl_7_1)

    # Figure 7.1 Drawing and Caption
    new_elements.append(fig_7_1_p)
    p_cap_f71 = create_paragraph(
        doc, text="Figure 7.1. 20-Week Project Execution Gantt Chart Across Five Phases",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size_pt=10.5,
        space_before_pt=2.0, space_after_pt=6.0, keep_with_next=True
    )
    new_elements.append(p_cap_f71)

    p_sp7 = create_paragraph(doc, text="", space_after_pt=0.0, line_spacing=1.0)
    new_elements.append(p_sp7)

    # Insert new_elements before Chapter 8
    print(f"Inserting {len(new_elements)} elements before CHAPTER 8...")
    for elem in new_elements:
        ch8_p_elem.addprevious(elem)

    # Remove old elements of Chapters 5, 6, 7
    print("Removing old elements of Chapters 5, 6, 7...")
    for old_elem in target_slice:
        if old_elem.getparent() is not None and old_elem not in [tbl_5_1, tbl_6_1, tbl_6_2, tbl_7_1, fig_6_1_p, fig_7_1_p]:
            body.remove(old_elem)

    # Ensure CHAPTER 8 still has page_break_before = True
    ch8_p = docx.text.paragraph.Paragraph(ch8_p_elem, doc)
    ch8_p.paragraph_format.page_break_before = True

    # Save target document
    print(f"Saving target document to: {TARGET_DOC}")
    doc.save(TARGET_DOC)
    print("Document saved successfully!")

if __name__ == "__main__":
    main()
