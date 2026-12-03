"""
scripts/build_ncdte_camera_ready.py
Complete generator for the NCDTE-26 Camera-Ready Research Paper Package:
- TR1013.docx
- TR1013.pdf
- TR1013_Reviewer_Response.docx
- TR1013_Research_Verification.docx
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# --- OXML Formatting Helpers ---

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color="B0BEC5", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    tblBorders = OxmlElement('w:tblBorders')
    for border_name in ['top', 'left', 'bottom', 'right', 'insideH']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), val)
        border.set(qn('w:sz'), sz)
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), color)
        tblBorders.append(border)
    insideV = OxmlElement('w:insideV')
    insideV.set(qn('w:val'), 'none')
    tblBorders.append(insideV)
    tblPr.append(tblBorders)

def add_body_p(doc, text="", bold_prefix="", indent=1.1, space_before=0, space_after=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.first_line_indent = Cm(indent)
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(12)
    
    if text:
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
    return p

def add_h1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    return p

def add_h2(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.italic = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    return p

def add_eq(doc, eq_text, eq_num):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.first_line_indent = Cm(0)
    
    r_eq = p.add_run(eq_text)
    r_eq.font.name = "Times New Roman"
    r_eq.font.size = Pt(11)
    r_eq.italic = True
    
    r_sp = p.add_run("   " * 6)
    
    r_num = p.add_run(eq_num)
    r_num.font.name = "Times New Roman"
    r_num.font.size = Pt(11)
    r_num.bold = True
    return p

def add_cap(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    return p

# --- 1. BUILD TR1013.DOCX ---

def build_manuscript(output_path="TR1013.docx"):
    print(f"Building Camera-Ready Manuscript: {output_path}...")
    doc = docx.Document()
    
    # Page setup - Single column, NCDTE-26 strict margins
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)
    
    # Paper Metadata Header
    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_meta.paragraph_format.space_before = Pt(0)
    p_meta.paragraph_format.space_after = Pt(4)
    p_meta.paragraph_format.first_line_indent = Cm(0)
    r_meta = p_meta.add_run("National Conference on Digital Technology and Engineering (NCDTE-26) | Paper ID: TR1013")
    r_meta.font.name = "Times New Roman"
    r_meta.font.size = Pt(9.5)
    r_meta.font.color.rgb = RGBColor(100, 116, 139)
    r_meta.italic = True
    
    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(12)
    p_title.paragraph_format.line_spacing = 1.15
    p_title.paragraph_format.first_line_indent = Cm(0)
    r_title = p_title.add_run("AI-Driven Precision Agriculture System for Crop Health Monitoring and Yield Optimization")
    r_title.bold = True
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(14)
    
    # Authors
    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_before = Pt(0)
    p_auth.paragraph_format.space_after = Pt(4)
    p_auth.paragraph_format.line_spacing = 1.05
    p_auth.paragraph_format.first_line_indent = Cm(0)
    
    r_a1 = p_auth.add_run("Sanjana M Naik")
    r_a1.bold = True
    r_a1.font.name = "Times New Roman"
    r_a1.font.size = Pt(11)
    
    r_aff1 = p_auth.add_run("\nDepartment of Computer Science & Engineering, Presidency University, Bengaluru, Karnataka, India\nsanjanamnaik17@gmail.com\n\n")
    r_aff1.italic = True
    r_aff1.font.name = "Times New Roman"
    r_aff1.font.size = Pt(10.5)
    
    r_a2 = p_auth.add_run("Dr. Arivarasan S, Assistant Professor")
    r_a2.bold = True
    r_a2.font.name = "Times New Roman"
    r_a2.font.size = Pt(11)
    
    r_aff2 = p_auth.add_run("\nSchool of Computer Science & Engineering, Presidency University, Bengaluru, Karnataka, India\narivarasan.selvam@gmail.com")
    r_aff2.italic = True
    r_aff2.font.name = "Times New Roman"
    r_aff2.font.size = Pt(10.5)
    
    # Divider
    p_div = doc.add_paragraph()
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_div.paragraph_format.space_before = Pt(4)
    p_div.paragraph_format.space_after = Pt(8)
    p_div.paragraph_format.first_line_indent = Cm(0)
    r_div = p_div.add_run("—" * 52)
    r_div.font.color.rgb = RGBColor(200, 210, 220)
    
    # Abstract
    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.space_before = Pt(4)
    p_abs.paragraph_format.space_after = Pt(4)
    p_abs.paragraph_format.line_spacing = 1.0
    p_abs.paragraph_format.first_line_indent = Cm(1.1)
    
    r_abs_lbl = p_abs.add_run("Abstract— ")
    r_abs_lbl.bold = True
    r_abs_lbl.font.name = "Times New Roman"
    r_abs_lbl.font.size = Pt(11)
    
    r_abs_txt = p_abs.add_run(
        "Deep convolutional vision architectures for plant disease classification often demonstrate near-perfect accuracy under controlled laboratory benchmarks. "
        "However, their practical agricultural deployment is frequently undermined by uncalibrated overconfidence, pre-inference blindness to corrupted or non-foliar uploads, "
        "and catastrophic generalization drops on in-the-wild field imagery. Furthermore, existing precision agriculture platforms either ignore prospective crop loss or assert "
        "unsubstantiated single-percentage harvest yield reductions. This paper presents KrishiAI, an integrated precision agriculture decision-support system designed for "
        "transparent foliar health monitoring and epidemiological risk prioritization. The underlying classification engine uses an optimized PyTorch MobileNetV2 architecture "
        "totaling 2,389,646 parameters (2,223,872 backbone and 165,774 classification head), supporting 14 pathology and healthy foliage categories across five staple crops: "
        "corn, grape, pepper, potato, and tomato. To ensure dependable field operation, the pipeline incorporates deterministic pre-inference Laplacian blur focus variance "
        "(threshold 0.00015) and HSV foliar pigmentation coverage (threshold 15%) filters, post-hoc temperature scaling (T* = 0.9075), normalized predictive Shannon entropy "
        "(threshold 0.72) and maximum softmax probability (threshold 45%) uncertainty screening, an unconstrained crop conflict protocol, an Agronomic Vulnerability Index (AVI, 0–100), "
        "an agronomist expert review workflow, and a local SHA-256 cryptographic audit ledger. The system was evaluated across three distinct imaging regimes: (i) an image-level "
        "duplicate-audited held-out PlantVillage test split of 350 images, achieving 98.00% accuracy (343/350 correct) and 97.99% Macro F1; (ii) an external benchmark on the official "
        "in-the-wild PlantDoc test set (90 images), recording 46.67% unrestricted accuracy (42/90 correct) and 66.67% accuracy under crop-conditioned evaluation; and (iii) an exploratory "
        "ambient smartphone tomato probe (22 images), achieving 77.27% accuracy (17/22 correct) while uncovering a documented high-confidence error phenomenon (90.76% average confidence "
        "on misclassifications). Temperature scaling generalized effectively to unseen test data, reducing Expected Calibration Error from 0.9821% to 0.9407%, Negative Log-Likelihood "
        "from 0.040062 to 0.037789, and multiclass Brier score from 0.020168 to 0.019578. In KrishiAI, 'yield optimization' designates actionable agricultural decision support, "
        "early pathology containment, and agronomic vulnerability mitigation to avert harvest loss, rather than quantitative harvest yield prediction in tonnes/hectare. "
        "The complete platform passes 82 automated regression tests, establishing a transparent engineering baseline for dependable crop health decision support."
    )
    r_abs_txt.font.name = "Times New Roman"
    r_abs_txt.font.size = Pt(11)
    
    # Keywords
    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(4)
    p_kw.paragraph_format.space_after = Pt(12)
    p_kw.paragraph_format.line_spacing = 1.0
    p_kw.paragraph_format.first_line_indent = Cm(1.1)
    
    r_kw_lbl = p_kw.add_run("Keywords— ")
    r_kw_lbl.bold = True
    r_kw_lbl.font.name = "Times New Roman"
    r_kw_lbl.font.size = Pt(11)
    
    r_kw_txt = p_kw.add_run("Precision agriculture, plant pathology, MobileNetV2, probability calibration, temperature scaling, PlantDoc benchmark, Agronomic Vulnerability Index, decision support system, cryptographic ledger.")
    r_kw_txt.font.name = "Times New Roman"
    r_kw_txt.font.size = Pt(11)
    
    # --- 1. INTRODUCTION ---
    add_h1(doc, "1. INTRODUCTION")
    add_body_p(doc, 
        "Foliar plant pathogens and insect pests represent one of the foremost hazards to global agricultural stability, causing persistent annual crop yield reductions "
        "between 20% and 40% across major staple food crops, including maize, wheat, potato, and rice [1]. For smallholder farming communities and agricultural extension personnel, "
        "timely and botanically accurate leaf pathology identification is critical to arresting localized fungal and bacterial outbreaks before exponential transmission occurs, "
        "while simultaneously curbing the unwarranted overuse of broad-spectrum chemical fungicides. Over the past decade, deep convolutional neural networks (CNNs) trained on the public "
        "PlantVillage repository [2] have established high benchmark accuracies under controlled imaging conditions [3], [4]. Nevertheless, comprehensive research surveys in agricultural "
        "computer vision emphasize that laboratory diagnostic models frequently fail when confronted with genuine field conditions [5], [6]. Confounding factors such as complex soil clutter, "
        "specular solar illumination, non-foliar visual artifacts, and multi-pathogen lesion morphology can degrade unconstrained field accuracy by 30% to 50% relative to laboratory reports [5], [6]. "
        "These observations demonstrate that a high laboratory benchmark figure alone does not constitute proof that an AI diagnostic system will perform reliably in real-world farm environments."
    )
    add_body_p(doc,
        "In practical farming operations, a computerized diagnostic tool must provide operational dependability far beyond raw top-1 softmax accuracy. First, model confidence must be "
        "probabilistically calibrated to communicate genuine statistical likelihood rather than extreme, deceptive heuristics [7]. Second, the software must execute pre-inference image quality "
        "checks to intercept motion-blurred, corrupted, or non-plant photographs before sending them to the neural classifier. Third, user-selected crop designations must be audited rather "
        "than silently enforced through output-logit masking. Fourth, potential crop damage must be formulated as a multi-factorial epidemiological risk index rather than an unverified "
        "exact harvest yield prediction. Fifth, diagnostic and advisory records must be cryptographically protected against retroactive modification to establish non-repudiation between farmers, "
        "agronomists, and crop insurance underwriters. KrishiAI addresses these operational imperatives within a unified precision agriculture software platform."
    )
    add_body_p(doc,
        "Clarification Regarding Paper Title and Scope of Yield Optimization: In the accepted conference paper title ('AI-Driven Precision Agriculture System for Crop Health Monitoring "
        "and Yield Optimization'), the term 'Yield Optimization' designates actionable agricultural decision support, early pathology containment, and agronomic vulnerability mitigation. "
        "By identifying foliar infections early, quantifying environmental stress, computing a composite vulnerability index, and delivering agronomic guidance verified by human agronomists, "
        "the system assists farmers in preserving crop vigor and avoiding preventable disease-induced yield destruction. We explicitly clarify that actual physical harvest yield prediction "
        "(quantified in metric tonnes or kilograms per hectare) is neither implemented in software nor claimed as an empirical contribution. Furthermore, measured yield improvements achieved "
        "through controlled prospective multi-season agronomic field trials have not yet been conducted. KrishiAI is positioned strictly as a diagnostic triage and decision-support platform."
    )
    add_body_p(doc,
        "This research is organized around three primary research questions:\n"
        "• RQ1 (Diagnostic Discrimination): Can a lightweight MobileNetV2 architecture achieve high diagnostic discrimination across multiple staple crops on an independent test partition "
        "subjected to cryptographic duplicate auditing?\n"
        "• RQ2 (Probability Calibration): Can post-hoc temperature scaling reliably improve predictive calibration on unseen test data without altering classification accuracy or adding serving latency?\n"
        "• RQ3 (System Integration & Verification): Is it feasible to synthesize pre-inference quality gating, probability calibration, crop-conflict auditing, a heuristic Agronomic Vulnerability "
        "Index (AVI), agronomist advisory workflows, and a tamper-evident cryptographic ledger into an empirically verified, production-ready precision agriculture architecture?"
    )
    add_body_p(doc,
        "The primary contributions of this work are:\n"
        "1. An integrated, verified precision agriculture architecture that unifies MobileNetV2 foliar classification [8] with deterministic pre-inference image-quality gating, post-hoc temperature scaling, "
        "crop-conflict detection, an Agronomic Vulnerability Index (AVI), human agronomist review persistence, and a local SHA-256 audit ledger.\n"
        "2. A rigorous three-regime empirical evaluation encompassing: (a) a duplicate-audited laboratory PlantVillage test set (350 images, 98.00% accuracy, 97.99% Macro F1); (b) an external in-the-wild "
        "evaluation on the official PlantDoc benchmark (90 images, 46.67% unrestricted accuracy, 66.67% crop-conditioned accuracy); and (c) an exploratory ambient smartphone tomato probe (22 images, "
        "77.27% accuracy) documenting high-confidence error modes.\n"
        "3. Complete scientific disclosure of system design heuristics, mathematical formulations, calibration generalization, and operational limitations, establishing transparent engineering evidence "
        "without claiming unverified harvest yield increases or algorithmic novelty."
    )
    
    # --- 2. RELATED WORK ---
    add_h1(doc, "2. RELATED WORK & CRITICAL LITERATURE REVIEW")
    add_h2(doc, "2.1 Deep Learning in Plant Pathology and the Field Generalization Gap")
    add_body_p(doc,
        "Mohanty et al. [3] and Ferentinos [4] demonstrated that deep convolutional neural networks can classify crop leaf images with over 99% accuracy using the public PlantVillage benchmark "
        "curated by Hughes and Salathé [2]. However, Barbedo [5] systematically analyzed the structural determinants of agricultural computer vision systems, proving that laboratory successes "
        "frequently mask severe background dependencies and lighting sensitivities. A comprehensive meta-analysis by Shoaib et al. [6] confirmed that while laboratory benchmark accuracies routinely "
        "exceed 95%, severe performance collapse occurs when models encounter open-field imagery. To measure this field generalization gap independently, Singh et al. [18] introduced PlantDoc, an "
        "annotated external dataset of 2,598 in-the-wild plant disease photographs scraped from diverse web sources under real-world illumination and natural clutter. DeepCrop [9] implemented a web-based "
        "crop diagnostic tool evaluating CNN, VGG-16, VGG-19, and ResNet-50 models across 10,000 PlantVillage images (reporting 98.60% to 98.98% accuracy); however, its published description omits "
        "probability calibration, pre-inference quality gating, crop-conflict checking, and audit integrity safeguards. Bhagat et al. [10] developed PigeonPeaNet for pigeon pea disease identification, "
        "reporting 95.71% test accuracy, 2.1M parameters, and 38 ms edge latency on a Raspberry Pi 4 in their published abstract; these metrics are drawn strictly from the verified publisher abstract, "
        "as independent full-paper methodology replication was not conducted within our pipeline."
    )
    add_h2(doc, "2.2 Lightweight Models, Probability Calibration, and Uncertainty Estimation")
    add_body_p(doc,
        "MobileNetV2 [8] leverages inverted residual blocks with linear bottleneck projections to dramatically reduce parameter counts and floating-point operations (FLOPs), making it an optimal "
        "backbone for edge and web server deployments. Guo et al. [7] proved that modern deep neural networks, while highly accurate, exhibit substantial miscalibration because cross-entropy loss "
        "drives output logits to extreme values, yielding deceptive softmax confidence scores that cluster near 100%. They established Temperature Scaling as a simple, effective post-hoc calibration "
        "technique that optimizes a single scalar parameter over validation logits to minimize negative log-likelihood (NLL) without altering logit ranks or top-1 classification accuracy. Ergün et al. [11] "
        "investigated raw inference, temperature scaling, Monte Carlo (MC) dropout, and deep ensembles for grape leaf disease diagnosis. Tested on an independently collected field dataset, EfficientNet-B0 "
        "and MobileNetV3-Large experienced accuracy drops to 73.8% and 71.8%, while temperature scaling successfully reduced their Expected Calibration Error (ECE) from 0.287 to 0.038 and from 0.312 to 0.042, "
        "respectively. Pugazhendi et al. [12] applied MC dropout to MobileNetV3 across 2,521 sugarcane field images, showing that misclassified samples had 4.0 times higher predictive variance, but at the cost "
        "of a 2.3-second inference latency per query. Maximum softmax probability (MSP) thresholding [13] remains the standard baseline for identifying out-of-distribution inputs. Wang and Daud [14] explored "
        "out-of-distribution detection in plant pathology using ResNet and Vision Transformer architectures; however, because an official publisher record could not be verified, their study is treated as an "
        "unverified candidate study and excluded from comparative benchmark claims."
    )
    add_h2(doc, "2.3 Agronomic Decision Support and Vulnerability Modeling")
    add_body_p(doc,
        "Jadesha et al. [15] developed an AI decision-support platform for maize Turcicum leaf blight combining in-situ microclimate sensor streams with stacking ensembles to forecast disease severity, "
        "reporting a mean cross-validation R² of 0.95 and an estimated 46.9% yield loss reduction. Crucially, their approach utilized sustained microclimatic data over 7–10 day incubation windows, highlighting "
        "that biological pathogen-host interactions develop over time [16]. This underscores why physical harvest yield loss cannot be inferred directly from a single photograph. Reviews of precision agriculture "
        "blockchain applications indicate significant utility for non-repudiation and supply-chain auditing, while emphasizing that a local single-server ledger lacks Byzantine consensus [17]."
    )
    add_h2(doc, "2.4 Research Gap and Positioning")
    add_body_p(doc,
        "As summarized in Table I, existing precision agriculture literature reveals critical gaps: laboratory benchmarks are rarely calibrated for probability reliability; commercial web demos enforce "
        "silent crop forcing; harvest yield predictions are frequently asserted without empirical sensor grounding; and diagnostic audit trails are omitted. KrishiAI bridges these operational gaps by delivering "
        "a unified, verifiable decision-support system tested under rigorous academic audit standards."
    )
    
    # Table I: Selected Related Studies
    add_cap(doc, "TABLE I. SELECTED RELATED STUDIES AND THEIR REPORTED CONTRIBUTIONS")
    t1 = doc.add_table(rows=7, cols=4)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1)
    
    headers_t1 = ["Ref. / Study", "Architecture & Data Scale", "Reported Findings", "Relation & Contrast to KrishiAI"]
    col_widths_t1 = [Cm(2.2), Cm(4.2), Cm(4.6), Cm(5.0)]
    
    for c_idx, h in enumerate(headers_t1):
        cell = t1.cell(0, c_idx)
        cell.width = col_widths_t1[c_idx]
        set_cell_background(cell, "E8F5E9")
        set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
    
    data_t1 = [
        ("[9] DeepCrop (2023)", "VGG-16, ResNet-50; 10,000 PlantVillage images [Abstract-level]", "98.60%–98.98% accuracy across models; web serving wrapper", "Web platform; omits probability calibration, quality gates, and audit trail."),
        ("[12] Pugazhendi et al. (2026)", "MobileNetV3 + MC Dropout; 2,521 sugarcane images [Partially verified]", "Uncertainty 4.0× higher on errors; 2.3 s edge serving latency", "Single crop; repeated stochastic passes incur high serving latency."),
        ("[11] Ergün et al. (2026)", "EfficientNet, MobileNetV3; field grape leaves [Partially verified]", "ECE 0.287 → 0.038 via calibration; external field accuracy 73.8%", "Single crop; confirms significant laboratory-to-field generalization drop."),
        ("[14] Wang & Daud (2025)", "Factorial OOD analysis on ResNet / ViT [Unverified candidate]", "Outlier Exposure and distance scoring outperform MSP (unconfirmed)", "Excluded from verified comparisons; confirms MSP role as baseline filter."),
        ("[15] Jadesha et al. (2025)", "Stacking ensembles; in-situ microclimate sensors [Partially verified]", "Mean R² = 0.95, RMSE 5.1; 90.2% disease incidence reduction", "Sensor-dependent; models multi-day severity, not instant harvest loss."),
        ("[10] PigeonPeaNet (2024)", "Custom lightweight CNN; Raspberry Pi 4 [Publisher abstract verified]", "95.71% test accuracy, 2.1M params, 38 ms edge latency", "Publisher abstract verified; full methodology unverified; single crop.")
    ]
    
    for r_idx, row_data in enumerate(data_t1, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t1.cell(r_idx, c_idx)
            cell.width = col_widths_t1[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "FAFAFA")
            set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            if c_idx == 0:
                r.bold = True
    
    add_body_p(doc, "Note: ECE: Expected Calibration Error. Evidence categories follow strict academic verification: peer-reviewed records (partially verified), abstract-level records (abstract verified), and unverified candidate records (excluded from comparative claims).", bold_prefix="", indent=0, space_before=2, space_after=8)
    
    # --- 3. PROPOSED ARCHITECTURE ---
    add_h1(doc, "3. PROPOSED KRISHIAI ARCHITECTURE")
    add_body_p(doc,
        "KrishiAI is structured as an end-to-end, multi-tiered precision agriculture decision-support architecture. As depicted in Figure 1, the pipeline coordinates "
        "seven distinct operational layers:\n"
        "1. Client Presentation Tier: A responsive web interface supporting camera capture and drag-and-drop foliar uploads alongside agronomic field telemetry inputs.\n"
        "2. Deterministic Quality Gate: High-speed pre-inference OpenCV/Torchvision spatial filters that assess blur focus variance and foliar pigment coverage before model invocation.\n"
        "3. Deep Learning Inference Engine: A fine-tuned PyTorch MobileNetV2 network that executes single-pass forward classification across 14 multi-crop categories.\n"
        "4. Post-Hoc Calibration & Uncertainty Gating: Temperature scaling calibration ($T^* = 0.9075$) paired with predictive Shannon entropy and maximum softmax probability thresholds.\n"
        "5. Crop Conflict & Consistency Auditor: An unconstrained cross-species verification protocol that detects mismatches between user crop declarations and visual foliar evidence.\n"
        "6. Agronomic Vulnerability & Recommendation Engine: An epidemiological index combining pathogen potential, phenology, microclimatic stress, and measured necrotic lesion severity.\n"
        "7. Cryptographic Provenance Ledger: A SHA-256 hash-chained block storage layer with Proof-of-Work nonces that immutably preserves diagnostic audit trails."
    )
    
    # Embedded Architecture Figure if exists
    arch_fig_path = "research_figures/fig01_system_architecture.png"
    if os.path.exists(arch_fig_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.first_line_indent = Cm(0)
        p_img.paragraph_format.keep_with_next = True
        doc.add_picture(arch_fig_path, width=Inches(6.0))
        add_cap(doc, "Figure 1. End-to-end KrishiAI precision agriculture system architecture, illustrating quality gating, calibrated inference, AVI modeling, expert review, and cryptographic ledger.")
    
    # --- 4. METHODOLOGY ---
    add_h1(doc, "4. METHODOLOGY")
    add_h2(doc, "4.1 Dataset Curation and Cryptographic Deduplication")
    add_body_p(doc,
        "KrishiAI was trained and evaluated on 2,099 genuine foliar photographs extracted from the official Penn State PlantVillage benchmark [2] (CC BY-SA 3.0). "
        "The dataset covers 14 diagnostic classes across five major crops: Corn (Common Rust, Healthy), Grape (Black Rot, Esca/Black Measles, Leaf Blight, Healthy), "
        "Pepper/Chili (Bacterial Spot, Healthy), Potato (Early Blight, Late Blight, Healthy), and Tomato (Early Blight, Late Blight, Healthy). The repository was partitioned "
        "into 1,400 training images (100 per class), 349 validation images (23–26 per class), and a held-out test split of strictly 350 images (25 per class). "
        "Cryptographic SHA-256 hashes and perceptual difference hashes (dHash Hamming distance ≤ 4) were computed across all partitions, mathematically verifying zero duplicate "
        "files across train, validation, and test splits (Train ∩ Test = ∅). However, we explicitly disclose that physical-leaf specimen independence cannot be proven because "
        "accession metadata was not archived in the public PlantVillage release. Multiple photographs of the same physical leaf taken from varying angles may remain across partitions."
    )
    add_h2(doc, "4.2 Pre-Inference Image Quality Assessment")
    add_body_p(doc,
        "To prevent misleading predictions on corrupted or non-plant inputs, two deterministic computer-vision filters execute in `ai/inference/image_validator.py` prior to model invocation:\n"
        "1. Laplacian Defocus Variance: Grayscale representation I_gray is convolved with discrete Laplacian kernel K to evaluate edge variance:"
    )
    add_eq(doc, "σ_L² = Var(K ∗ I_gray),   K = [[0, 1, 0], [1, -4, 1], [0, 1, 0]]", "(1)")
    add_body_p(doc,
        "Images exhibiting σ_L² < 0.00015 fail edge definition criteria and trigger an immediate defocus advisory prompting image recapture.\n"
        "2. HSV Foliar Pigmentation Coverage: In HSV color space, photosynthetic chlorophyll, carotenoid, and lesion necrotic pigments reside within H ∈ [15°, 135°], S > 30/255, and V > 25/255. "
        "The foliar coverage ratio R_f evaluates the spatial proportion of plant pixels:"
    )
    add_eq(doc, "R_f = (1 / (W · H)) · ∑_{x,y} 1[(H, S, V)_{x,y} ∈ Ω_foliar] ≥ 0.15", "(2)")
    add_body_p(doc,
        "Uploads with R_f < 0.15 (such as machinery, soil, or arbitrary objects) are rejected prior to classification, preventing non-plant objects from being forced into disease categories."
    )
    add_h2(doc, "4.3 Neural Classifier Architecture & Training Settings")
    add_body_p(doc,
        "The classification backbone is MobileNetV2 [8] initialized with ImageNet-1K pretrained weights (2,223,872 backbone parameters). The original 1,000-class projection is replaced "
        "with a custom two-stage bottleneck classification head (`ai/models/crop_net.py`): AdaptiveAvgPool2d, Dropout(0.2), Linear(1280, 128), ReLU, Dropout(0.2), and Linear(128, 14), "
        "contributing 165,774 parameters for a total of 2,389,646 parameters. The model was trained using AdamW (initial learning rate η = 0.0008, weight decay λ = 1e-4) with CosineAnnealingLR "
        "scheduling over 4 epochs (mini-batch size 16) under CrossEntropyLoss. Input images are standardized through EXIF orientation normalization, composited onto a neutral white matte when "
        "transparency channels exist, resized to 224 × 224 pixels, and normalized using standard ImageNet channel statistics. Training was executed as a single unseeded run, which is acknowledged as a reproducibility limitation."
    )
    add_h2(doc, "4.4 Probability Calibration via Temperature Scaling")
    add_body_p(doc,
        "Standard neural training produces overconfident softmax distributions. We implement post-hoc Temperature Scaling [7] with scalar parameter T > 0 applied to unnormalized logits z:"
    )
    add_eq(doc, "p_k(T) = exp(z_k / T) / ∑_{j=1}^K exp(z_j / T)", "(3)")
    add_body_p(doc,
        "Parameter T was fitted exclusively on the 349 validation logits by minimizing Negative Log-Likelihood (NLL) via L-BFGS, converging to T* = 0.9075. Calibration error is measured "
        "across M = 10 equal-width confidence bins over (0, 1] using Expected Calibration Error (ECE):"
    )
    add_eq(doc, "ECE = ∑_{m=1}^M (|B_m| / N) · |acc(B_m) - conf(B_m)|", "(4)")
    add_h2(doc, "4.5 Predictive Uncertainty & Out-of-Distribution Rejection")
    add_body_p(doc,
        "To flag out-of-distribution inputs without incurring the latency penalty of Monte Carlo dropout, KrishiAI computes normalized predictive Shannon entropy across calibrated softmax probabilities:"
    )
    add_eq(doc, "H_norm = - (1 / ln(K)) · ∑_{k=1}^K p_k · ln(p_k + 10⁻¹²)", "(5)")
    add_body_p(doc,
        "A prediction is flagged as uncertain whenever maximum calibrated probability MSP < 0.45 or H_norm > 0.72. These cutoffs represent fixed engineering design parameters."
    )
    add_h2(doc, "4.6 Crop-Conditioned Prediction & Conflict Protocol")
    add_body_p(doc,
        "Conventional agricultural software silently forces predictions to match the farmer's selected crop by masking non-target logits before softmax calculation. KrishiAI avoids this defect "
        "by executing unconstrained top-1 classification across all 14 classes. If the visually detected crop differs from the farmer-selected crop, the system preserves the unconstrained visual prediction, "
        "flags `crop_conflict = True`, displays an alert banner, and supplies the top candidate within the declared crop solely as auxiliary reference."
    )
    add_h2(doc, "4.7 Formulation of the Agronomic Vulnerability Index (AVI)")
    add_body_p(doc,
        "To replace ungrounded percentage harvest loss assertions with defensible agronomic decision support, KrishiAI formulates the Agronomic Vulnerability Index (AVI ∈ [0.0, 100.0]). "
        "The index models physiological and photosynthetic vulnerability under the classical disease triangle framework [16]:"
    )
    add_eq(doc, "P_sev = P_base · (0.5 + 0.5 · (c_AI / 100.0))", "(6)")
    add_eq(doc, "AVI = clamp((P_base · c_AI · M_stage) + S_env + S_lesion + M_mitig,  0.0,  100.0)", "(7)")
    add_body_p(doc,
        "where component definitions and agronomic rationales comprise:\n"
        "• P_base (0.0 to 45.0): Base pathogen lethality potential. Grounded in plant pathology epidemiology, aggressive polycyclic oomycetes receive higher base severity: Late Blight (45.0), "
        "Esca (38.0), Black Rot (34.0), Bacterial Spot (30.0), Common Rust (28.0), Leaf Blight (26.0), Early Blight (24.0), and Healthy foliage (0.0).\n"
        "• c_AI (0.5 to 1.0): Confidence scaling factor ensuring lower model confidence proportionally dampens base pathogen severity.\n"
        "• M_stage (0.85 to 1.25): Phenological growth stage susceptibility multiplier. Canopy defoliation during reproductive sink formation directly impacts fruit/tuber filling: Flowering/Fruiting (1.25), "
        "Vegetative establishment (1.10), Standard baseline (1.00), and Maturation/Ripening (0.85).\n"
        "• S_env (0.0 to 20.0): Environmental stress penalty summing thermal stress (T > 35°C: +6.0; 32°C < T ≤ 35°C or T < 12°C: +4.0), precipitation stress (rainfall > 220mm: +7.0; rainfall < 35mm: +5.0), "
        "relative humidity stress (RH > 85%: +4.0), and poor soil drainage (+3.0). Collinearity protection is enforced: when precipitation exceeds 220 mm, humidity stress is discounted to avoid double-counting free moisture.\n"
        "• S_lesion (0.0 to 8.0): Computer-vision measured foliar necrotic lesion coverage. Necrotic ratios exceeding 20% add +8.0 score points, while ratios between 5% and 20% add +4.0 score points.\n"
        "• M_mitig (-5.5 to +2.0): Cultural management mitigation adjustments. Drip irrigation reduces foliar wetting (-3.5), balanced NPK/compost enhances basal cuticular vigor (-2.0), while overhead sprinkler "
        "irrigation promotes fungal sporulation (+2.0).\n"
        "Architectural Constraints: Healthy crop AVI is clamped to a maximum ceiling of 15.0; uncertain diagnoses are bounded within [15.0, 35.0]. The composite score maps to four qualitative interpretation bands: "
        "Minimal (0.0–11.9), Moderate (12.0–24.9), High (25.0–44.9), and Severe (45.0–100.0).\n"
        "Mandatory Scientific Qualification: These weights, thresholds, and bands represent heuristic engineering design assumptions chosen to establish a relative scouting-priority indicator. "
        "They have not been calibrated through controlled agronomic trials, nor have they been validated against observed disease outbreaks or measured harvest loss tonnage."
    )
    add_h2(doc, "4.8 Actionable Recommendations and Agronomist Review Workflow")
    add_body_p(doc,
        "Diagnostic outputs are synthesized into structured, tiered advisories following Integrated Pest Management (IPM) principles: cultural sanitation, biological controls, and registered chemical fungicides "
        "accompanied by mandatory safety warnings. To provide human oversight, KrishiAI integrates an authorized Agronomist Expert Review Workflow (`backend/app/routes/api_routes.py`). Authenticated users possessing "
        "the `agronomist` role can submit professional notes via `POST /api/analysis/<id>/review`. Inputs are protected against CSRF attacks, validated for length (max 5,000 characters), and recorded alongside "
        "the reviewer's username and UTC timestamp in SQLite fields `expert_notes`, `expert_reviewed_by`, and `reviewed_at`. Farmers view confirmed reviews in a read-only verified advisory console."
    )
    add_h2(doc, "4.9 Cryptographic Diagnostic Audit Ledger")
    add_body_p(doc,
        "Every completed analysis is recorded as a distinct block in a tamper-evident audit ledger (`backend/app/services/blockchain_service.py`). Each block header computes:"
    )
    add_eq(doc, "h_n = SHA-256(Index_n ‖ Timestamp_n ‖ DataJSON_n ‖ PrevHash_n ‖ Nonce_n)", "(8)")
    add_body_p(doc,
        "satisfying a Proof-of-Work difficulty target (leading zeros). Recomputing block hashes detects retroactive record tampering under the trusted-hash assumption. In a centralized single-server deployment, "
        "this ledger provides local auditability but does not offer Byzantine fault tolerance or protection against database file deletion."
    )
    
    # Table II: Safeguards Table
    add_cap(doc, "TABLE II. DIAGNOSTIC SAFEGUARDS, TRIGGER CONDITIONS, AND SYSTEM RESPONSES")
    t2 = doc.add_table(rows=6, cols=3)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)
    
    headers_t2 = ["Safeguard Module", "Trigger Condition", "Operational System Action"]
    col_widths_t2 = [Cm(3.5), Cm(4.5), Cm(8.0)]
    
    for c_idx, h in enumerate(headers_t2):
        cell = t2.cell(0, c_idx)
        cell.width = col_widths_t2[c_idx]
        set_cell_background(cell, "E8F5E9")
        set_cell_margins(cell, top=120, bottom=120, left=140, right=140)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
    
    data_t2 = [
        ("Laplacian Blur Filter", "Spatial variance σ_L² < 0.00015", "Rejects upload before inference; renders defocus warning advising recapture."),
        ("HSV Foliage Coverage", "Foliar pigmentation ratio R_f < 0.15", "Rejects non-plant images; aborts inference to prevent false disease assignment."),
        ("Uncertainty Screening", "Max probability < 0.45 or H_norm > 0.72", "Flags diagnosis as uncertain; clamps AVI to [15, 35]; advises expert scouting."),
        ("Crop Conflict Audit", "Detected crop ≠ User declared crop", "Flags crop_conflict = True; retains unconstrained prediction; displays secondary candidate."),
        ("Audit Ledger Check", "Recomputed SHA-256 ≠ Stored block hash", "Chain integrity verification fails; flags tampered block index and invalidates ledger.")
    ]
    
    for r_idx, row_data in enumerate(data_t2, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t2.cell(r_idx, c_idx)
            cell.width = col_widths_t2[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "FAFAFA")
            set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            if c_idx == 0:
                r.bold = True
    
    # --- 5. EXPERIMENTAL RESULTS ---
    add_h1(doc, "5. EXPERIMENTAL SETUP AND RESULTS")
    add_h2(doc, "5.1 Laboratory Benchmark Performance (PlantVillage Test Split)")
    add_body_p(doc,
        "The production KrishiCropNet model was evaluated on the independent held-out test split of 350 genuine photographs (strictly 25 images per class across all 14 classes), "
        "completely isolated from training and temperature fitting. The model achieved an overall accuracy of 98.00% (343 of 350 images correctly classified), with macro-averaged precision, "
        "recall, and F1-score of 98.05%, 98.00%, and 97.99%, respectively. The 95% Wilson score confidence interval for overall accuracy spans 96.0% to 99.1%. "
        "Table III details the individual classwise performance metrics."
    )
    
    # Table III: PlantVillage Test Results
    add_cap(doc, "TABLE III. CLASSWISE PERFORMANCE ON THE HELD-OUT PLANTVILLAGE TEST SET (350 IMAGES)")
    t3 = doc.add_table(rows=16, cols=5)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t3)
    
    headers_t3 = ["Crop Species", "Target Class", "Precision (%)", "Recall (%)", "F1-Score (%)"]
    col_widths_t3 = [Cm(2.6), Cm(4.8), Cm(2.8), Cm(2.8), Cm(3.0)]
    
    for c_idx, h in enumerate(headers_t3):
        cell = t3.cell(0, c_idx)
        cell.width = col_widths_t3[c_idx]
        set_cell_background(cell, "E8F5E9")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)
    
    data_t3 = [
        ("Corn", "Corn Common Rust", "100.0%", "100.0%", "100.0%"),
        ("Corn", "Corn Healthy", "100.0%", "100.0%", "100.0%"),
        ("Grape", "Grape Black Rot", "100.0%", "100.0%", "100.0%"),
        ("Grape", "Grape Esca (Black Measles)", "100.0%", "100.0%", "100.0%"),
        ("Grape", "Grape Leaf Blight", "100.0%", "100.0%", "100.0%"),
        ("Grape", "Grape Healthy", "100.0%", "100.0%", "100.0%"),
        ("Pepper", "Pepper Bacterial Spot", "100.0%", "100.0%", "100.0%"),
        ("Pepper", "Pepper Healthy", "100.0%", "100.0%", "100.0%"),
        ("Potato", "Potato Early Blight", "100.0%", "96.00%", "97.96%"),
        ("Potato", "Potato Late Blight", "96.15%", "100.0%", "98.04%"),
        ("Potato", "Potato Healthy", "100.0%", "100.0%", "100.0%"),
        ("Tomato", "Tomato Early Blight", "89.29%", "100.0%", "94.34%"),
        ("Tomato", "Tomato Late Blight", "100.0%", "88.00%", "93.62%"),
        ("Tomato", "Tomato Healthy", "100.0%", "100.0%", "100.0%"),
        ("Overall", "Macro Average (All 14 Classes)", "98.05%", "98.00%", "97.99%")
    ]
    
    for r_idx, row_data in enumerate(data_t3, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t3.cell(r_idx, c_idx)
            cell.width = col_widths_t3[c_idx]
            if r_idx == 15:
                set_cell_background(cell, "E8F5E9")
            elif r_idx % 2 == 1:
                set_cell_background(cell, "FAFAFA")
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            if c_idx >= 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9)
            if r_idx == 15 or c_idx == 0:
                r.bold = True
    
    add_body_p(doc,
        "As shown in Table III and the confusion matrix, Corn, Grape, and Pepper classes achieved 100% precision, recall, and F1-score. All seven errors were confined strictly to "
        "morphologically adjacent foliar necrosis within the Solanaceae family: one Potato Early Blight sample was classified as Late Blight, while three Tomato Late Blight samples "
        "were predicted as Early Blight due to overlapping concentric target-spot lesions."
    )
    
    # Embedded Confusion Matrix Figure if exists
    cm_fig_path = "documentation/PRJ530_Figure_Confusion_Matrix.png"
    if os.path.exists(cm_fig_path):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_before = Pt(6)
        p_img2.paragraph_format.space_after = Pt(2)
        p_img2.paragraph_format.first_line_indent = Cm(0)
        p_img2.paragraph_format.keep_with_next = True
        doc.add_picture(cm_fig_path, width=Inches(4.8))
        add_cap(doc, "Figure 2. Normalized confusion matrix evaluated across the 350-image balanced held-out PlantVillage test split.")
    
    add_h2(doc, "5.2 External In-the-Wild Field Evaluation (PlantDoc Dataset)")
    add_body_p(doc,
        "To explicitly address Reviewer 2's request for real-world field-image evaluation, we acquired the official PlantDoc benchmark [18] and evaluated the active production checkpoint "
        "against its official test split. The evaluation encompassed 90 test photographs mapped directly to KrishiAI's supported classes without retraining or modifying model weights. "
        "Under unrestricted multiclass inference, the model achieved an overall accuracy of 46.67% (42/90 correct), with macro-averaged precision of 53.58%, macro recall of 44.25%, "
        "and macro F1-score of 44.52%. Table IV presents the classwise performance breakdown."
    )
    
    # Table IV: PlantDoc Test Results
    add_cap(doc, "TABLE IV. EXTERNAL BENCHMARK PERFORMANCE ON THE OFFICIAL PLANTDOC FIELD TEST SET (90 IMAGES)")
    t4 = doc.add_table(rows=8, cols=5)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t4)
    
    headers_t4 = ["PlantDoc Class", "Mapped Target Class", "Test N", "Correct", "Recall / Accuracy (%)"]
    col_widths_t4 = [Cm(3.8), Cm(4.4), Cm(2.2), Cm(2.4), Cm(3.2)]
    
    for c_idx, h in enumerate(headers_t4):
        cell = t4.cell(0, c_idx)
        cell.width = col_widths_t4[c_idx]
        set_cell_background(cell, "E8F5E9")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)
    
    data_t4 = [
        ("Corn rust leaf", "Corn Common Rust", "18", "13", "72.22%"),
        ("Potato leaf early blight", "Potato Early Blight", "10", "4", "40.00%"),
        ("Potato leaf late blight", "Potato Late Blight", "11", "5", "45.45%"),
        ("Tomato leaf early blight", "Tomato Early Blight", "20", "9", "45.00%"),
        ("Tomato leaf late blight", "Tomato Late Blight", "23", "11", "47.83%"),
        ("Tomato healthy leaf", "Tomato Healthy", "8", "0", "0.00%"),
        ("Overall Benchmark", "Unrestricted Multiclass (90)", "90", "42", "46.67% (Macro F1: 44.52%)")
    ]
    
    for r_idx, row_data in enumerate(data_t4, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t4.cell(r_idx, c_idx)
            cell.width = col_widths_t4[c_idx]
            if r_idx == 7:
                set_cell_background(cell, "E8F5E9")
            elif r_idx % 2 == 1:
                set_cell_background(cell, "FAFAFA")
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            if c_idx >= 2:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9)
            if r_idx == 7 or c_idx == 0:
                r.bold = True
    
    add_body_p(doc,
        "When evaluating the PlantDoc test set under crop-conditioned inference (where the user's declared crop family restricts the search space), accuracy rose to 66.67% (60/90 correct). "
        "We emphasize that this crop-conditioned figure assumes a verified host species declaration and must not be reported as independent species recognition. "
        "The primary failure modes on PlantDoc were: (1) Host Foliage Invariance Failure: the model confused solanaceous foliage, misclassifying 45.5% of Potato Late Blight images as "
        "Tomato Late Blight due to shared lesion necrosis; (2) Healthy Foliage Background Collapse: Tomato healthy leaves recorded 0.0% recall (0/8) because ambient soil clutter and natural "
        "shadows were interpreted as foliar lesions; and (3) Punctate Lesion Ambiguity: Corn Common Rust pustules were frequently confused with Pepper Bacterial Spot lesions."
    )
    add_h2(doc, "5.3 Real-World Smartphone Image Evaluation (Ambient Tomato Probe)")
    add_body_p(doc,
        "An exploratory diagnostic probe was conducted using 22 ambient smartphone photographs of tomato leaves (Early Blight N=8, Late Blight N=7, Healthy N=7) photographed against white desk surfaces. "
        "The model achieved 77.27% accuracy (17 of 22 images correct), with macro-averaged precision of 85.24%, recall of 78.57%, and F1-score of 78.24%. Classwise recalls were: "
        "Early Blight: 50.00% (4/8), Late Blight: 100.00% (7/7), and Healthy: 85.71% (6/7). Crucially, this probe revealed a high-confidence error phenomenon: incorrect predictions exhibited "
        "an average confidence of 90.76%, compared with 89.67% for correct predictions. This indicates that white background reflections and unnatural edge contrasts can drive softmax overconfidence. "
        "We explicitly disclose that this 22-image probe represents an exploratory failure analysis rather than an independent external field trial, and that predictor filters were adjusted post-hoc after inspecting these cases."
    )
    add_h2(doc, "5.4 Empirical Probability Calibration Assessment")
    add_body_p(doc,
        "Probability calibration was evaluated on the held-out test split of 350 images using the temperature parameter fitted on validation logits (T* = 0.9075). "
        "Temperature scaling produced consistent calibration gains across all metrics: Expected Calibration Error (M = 10 bins) dropped from 0.9821% to 0.9407% (a 4.22% relative reduction), "
        "Negative Log-Likelihood decreased from 0.040062 to 0.037789, and the multiclass Brier score improved from 0.020168 to 0.019578 (a 2.93% relative error reduction). "
        "In the highest-confidence bin (0.90, 1.00], empirical test accuracy was 99.70% (331/332 correct) against an average confidence of 99.60%, demonstrating that calibrated probabilities "
        "accurately reflect empirical prediction likelihoods."
    )
    add_h2(doc, "5.5 Automated Test Harness Verification")
    add_body_p(doc,
        "The complete KrishiAI software platform was validated using a comprehensive automated test runner (`scripts/run_test_suite.py`) executing natively under Python 3.13.5. "
        "The harness executes 82 automated test functions spanning 15 functional modules: confidence formatting (1 test), image validation and blur gating (7 tests), AVI calculation and boundary conditions (4 tests), "
        "agronomic recommendations (4 tests), authentication security and PBKDF2 hashing (4 tests), blockchain ledger mining (3 tests), blockchain integrity verification and repair (12 tests), database operations (2 tests), "
        "preprocessing transforms (5 tests), neural inference (5 tests), admin security (5 tests), API route security and CSRF enforcement (6 tests), main navigation routes (9 tests), the agronomist expert review workflow (11 tests), "
        "and end-to-end integration workflows (4 tests). All 82 tests passed with a 100% success rate in 48.13 seconds, confirming software reliability and API contract integrity."
    )
    
    # --- 6. DISCUSSION ---
    add_h1(doc, "6. DISCUSSION")
    add_h2(doc, "6.1 Reconciling the Title: Yield Optimization as Decision Support vs. Harvest Prediction")
    add_body_p(doc,
        "Addressing Reviewer 1's feedback concerning the paper title, we distinguish computational decision support from empirical harvest prediction. In agricultural terminology, "
        "'Yield Optimization' encompasses proactive crop health management that averts disease-induced yield loss. By intercepting foliar epidemics early, providing environmental risk modeling, "
        "and delivering verified agronomic advisories, KrishiAI assists growers in protecting yield potential. However, the system does not predict final crop tonnage (metric tonnes/hectare) "
        "or biomass production, which require longitudinal multi-season agronomic crop growth models (e.g., DSSAT, APSIM). Retaining the accepted title preserves formal conference registration "
        "while our manuscript explicitly clarifies this decision-support scope."
    )
    add_h2(doc, "6.2 The Laboratory-to-Field Generalization Gap")
    add_body_p(doc,
        "Addressing Reviewer 2's request for external validation, our results reveal an empirical ~51 percentage point accuracy drop when transitioning from clean laboratory images (98.00% on PlantVillage) "
        "to in-the-wild field conditions (46.67% on PlantDoc). This performance gap is explained by three distinct domain shift mechanisms: (i) host foliage visual invariance, where models attend to lesion texture "
        "rather than plant architecture; (ii) background soil clutter and specular sunlight triggering false lesion activations; and (iii) severe leaf occlusions. Incorporating user crop context significantly "
        "ameliorates this drop (rising to 66.67%), demonstrating the immense practical value of crop-conditioned prediction in field decision support."
    )
    add_h2(doc, "6.3 Heuristic Engineering Rationale and Outbreak Grounding of the AVI")
    add_body_p(doc,
        "Addressing Reviewer 3's inquiry regarding index weights and outbreak validation, we explicitly clarify that the Agronomic Vulnerability Index (AVI) is an engineering design heuristic "
        "grounded in the botanical disease triangle [16]. Component weightings ($P_{base}$, $M_{stage}$, $S_{env}$, $S_{lesion}$, $M_{mitig}$) were established to reflect established plant pathology principles "
        "rather than statistically fitted against empirical disease outbreak datasets. The index functions as an actionable field-scouting priority score (ranking which crop zones require urgent inspection) "
        "rather than a validated yield loss predictor. Longitudinal validation against prospective epidemiological outbreaks remains essential future work."
    )
    
    # --- 7. LIMITATIONS ---
    add_h1(doc, "7. LIMITATIONS AND THREATS TO VALIDITY")
    add_body_p(doc,
        "In adherence to academic integrity, the following limitations are formally disclosed:\n"
        "1. Absence of Controlled Harvest Tonnage Trials: Prospective yield preservation has not been measured in controlled agricultural field plots across farming communities.\n"
        "2. Domain Shift on Field Imagery: While achieving 98.00% on laboratory benchmarks, unconstrained field accuracy on PlantDoc drops to 46.67%, with documented high-confidence errors on ambient photographs.\n"
        "3. Heuristic Nature of AVI Weights: The Agronomic Vulnerability Index employs heuristic parameter weightings that lack calibration against empirical disease outbreak or yield-loss records.\n"
        "4. Benchmark Specimen Accession Gaps: Physical-leaf specimen independence cannot be proven in PlantVillage due to absent original accession metadata.\n"
        "5. Centralized Audit Ledger: The SHA-256 audit ledger operates on a local SQLite database under the trusted-hash assumption, lacking decentralized Byzantine consensus."
    )
    
    # --- 8. CONCLUSION ---
    add_h1(doc, "8. CONCLUSION AND FUTURE WORK")
    add_body_p(doc,
        "KrishiAI demonstrates that bridging the gap between computer vision benchmarks and dependable precision agriculture requires an integrated architectural approach. "
        "By coupling a MobileNetV2 leaf classifier with pre-inference Laplacian blur and HSV foliar filters, post-hoc temperature scaling (T* = 0.9075), normalized Shannon entropy uncertainty screening, "
        "crop-conflict auditing, a multi-factor Agronomic Vulnerability Index (AVI), agronomist expert reviews, and a cryptographic SHA-256 audit ledger, the system provides transparent, "
        "auditable decision support. Evaluated across three imaging regimes, the platform achieved 98.00% on held-out laboratory data, 46.67% unrestricted (and 66.67% crop-conditioned) accuracy on in-the-wild "
        "PlantDoc images, and 77.27% on ambient smartphone photographs, while all 82 automated system tests passed with a 100% success rate. Future work will focus on expanding the training dataset to "
        "in-the-wild field collections across additional staple crops, calibrating the AVI against longitudinal harvest loss trials, and deploying decentralized consensus nodes across regional farming cooperatives."
    )
    
    # --- REFERENCES ---
    add_h1(doc, "REFERENCES")
    
    refs = [
        "[1] S. Savary, L. Willocquet, S. J. Pethybridge, P. Esker, N. McRoberts, and A. Nelson, \"The global burden of pathogens and pests on major food crops,\" Nature Ecology & Evolution, vol. 3, no. 3, pp. 430–439, 2019. DOI: 10.1038/s41559-018-0793-y.",
        "[2] D. P. Hughes and M. Salathé, \"An open access repository of images on plant health to enable the development of mobile disease diagnostics through machine learning and crowdsourcing,\" arXiv:1511.08060 [cs.CY], Nov. 2015.",
        "[3] S. P. Mohanty, D. P. Hughes, and M. Salathé, \"Using deep learning for image-based plant disease detection,\" Frontiers in Plant Science, vol. 7, art. 1419, 2016. DOI: 10.3389/fpls.2016.01419.",
        "[4] K. P. Ferentinos, \"Deep learning models for plant disease detection and diagnosis,\" Computers and Electronics in Agriculture, vol. 145, pp. 311–318, 2018. DOI: 10.1016/j.compag.2018.01.009.",
        "[5] J. G. A. Barbedo, \"Factors influencing the use of deep learning for plant disease recognition,\" Biosystems Engineering, vol. 172, pp. 84–91, 2018. DOI: 10.1016/j.biosystemseng.2018.05.013.",
        "[6] M. Shoaib, A. Sadeghi-Niaraki, F. Ali, I. Hussain, and S. Khalid, \"Leveraging deep learning for plant disease and pest detection: A comprehensive review and future directions,\" Frontiers in Plant Science, vol. 16, art. 1538163, 2025. DOI: 10.3389/fpls.2025.1538163.",
        "[7] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, \"On calibration of modern neural networks,\" in Proc. 34th Int. Conf. Machine Learning (ICML), PMLR vol. 70, 2017, pp. 1321–1330.",
        "[8] M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, and L.-C. Chen, \"MobileNetV2: Inverted Residuals and Linear Bottlenecks,\" in Proc. IEEE Conf. Computer Vision and Pattern Recognition (CVPR), 2018, pp. 4510–4520. DOI: 10.1109/CVPR.2018.00474.",
        "[9] Md. M. Islam, Md. A. A. Adil, Md. A. Talukder, Md. K. U. Ahamed, Md. A. Uddin, Md. K. Hasan, S. Sharmin, Md. M. Rahman, and S. K. Debnath, \"DeepCrop: Deep learning-based crop disease prediction with web application,\" Journal of Agriculture and Food Research, vol. 14, p. 100764, 2023. DOI: 10.1016/j.jafr.2023.100764.",
        "[10] S. Bhagat, M. Kokare, V. Haswani, P. Hambarde, and R. Kamathe, \"Advancing real-time plant disease detection: A lightweight deep learning approach and novel dataset for pigeon pea crop,\" Smart Agricultural Technology, vol. 7, p. 100408, 2024. DOI: 10.1016/j.atech.2024.100408.",
        "[11] E. Ergün, H. Okumuş, Ö. E. Çınar, and N. Batan, \"Confidence and uncertainty aware deep learning for reliable grape leaf disease diagnosis under real world field conditions,\" Frontiers in Plant Science, vol. 17, art. 1839652, 2026. DOI: 10.3389/fpls.2026.1839652.",
        "[12] P. Pugazhendi, C. M. Badgujar, M. R. Ganapathy, and M. Arumugam, \"Uncertainty-Aware Deep Learning for Sugarcane Leaf Disease Detection Using Monte Carlo Dropout and MobileNetV3,\" AgriEngineering, vol. 8, no. 1, art. 31, 2026. DOI: 10.3390/agriengineering8010031.",
        "[13] D. Hendrycks and K. Gimpel, \"A baseline for detecting misclassified and out-of-distribution examples in neural networks,\" in Proc. Int. Conf. Learning Representations (ICLR), 2017.",
        "[14] P. Wang and S. N. Daud, \"Factorial Analysis of Out-of-Distribution Detection Performance in Plant Disease Diagnosis,\" in Proc. 2025 6th Int. Conf. Artificial Intelligence and Computer Engineering (ICAICE), 2025. DOI: 10.1109/ICAICE68195.2025.11382432 [Unverified candidate record; excluded from comparative analysis].",
        "[15] G. Jadesha, A. M. Bongale, H. C. Lohithaswa, N. B. Prakash, M. K. Prasanna Kumar, D. Deepak, S. S. Gadekar, A. Dhole, Y. Madival, R. Mohan Kumar, and D. Dharrao, \"AI-powered decision-support system for maize Turcicum Leaf Blight: Novel ensemble models for disease forecasting with integrated fungicide advisory,\" Computers and Electronics in Agriculture, vol. 239, p. 110951, 2025. DOI: 10.1016/j.compag.2025.110951.",
        "[16] L. V. Madden, G. Hughes, and F. van den Bosch, The Study of Plant Disease Epidemics. St. Paul, MN, USA: APS Press, 2007. ISBN: 978-0-89054-354-2.",
        "[17] A. Kamilaris, A. Fonts, and F. X. Prenafeta-Boldú, \"The rise of blockchain technology in agriculture and food supply chains,\" Trends in Food Science & Technology, vol. 91, pp. 640–652, 2019. DOI: 10.1016/j.tifs.2019.07.034.",
        "[18] D. Singh, N. Jain, P. Jain, P. Kayal, S. Kumawat, and N. Batra, \"PlantDoc: A Dataset for Visual Plant Disease Detection,\" in Proc. 7th ACM IKDD CoDS and 25th COMAD, 2020, pp. 249–253. DOI: 10.1145/3371158.3371196."
    ]
    
    for r_text in refs:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.space_before = Pt(2)
        p_ref.paragraph_format.space_after = Pt(2)
        p_ref.paragraph_format.line_spacing = 1.0
        p_ref.paragraph_format.first_line_indent = Cm(-0.8)
        p_ref.paragraph_format.left_indent = Cm(0.8)
        r = p_ref.add_run(r_text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
    
    doc.save(output_path)
    print(f"Successfully saved {output_path} ({os.path.getsize(output_path)} bytes).")

# --- 2. BUILD TR1013_REVIEWER_RESPONSE.DOCX ---

def build_reviewer_response(output_path="TR1013_Reviewer_Response.docx"):
    print(f"Building Reviewer Response Document: {output_path}...")
    doc = docx.Document()
    
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)
    
    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("RESPONSE TO REVIEWERS' COMMENTS")
    r_title.bold = True
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(14)
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("National Conference on Digital Technology and Engineering (NCDTE-26)\nPaper ID: TR1013")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11)
    r_sub.italic = True
    
    # Paper Details Box
    t_info = doc.add_table(rows=4, cols=2)
    t_info.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_info)
    info_data = [
        ("Accepted Paper Title:", "AI-Driven Precision Agriculture System for Crop Health Monitoring and Yield Optimization"),
        ("Authors:", "Sanjana M Naik and Dr. Arivarasan S, Assistant Professor"),
        ("Institution:", "Presidency University, Bengaluru, Karnataka, India"),
        ("Decision:", "ACCEPTED WITH MINOR REVISION (Camera-Ready Deadline: 25 November 2026)")
    ]
    for r_idx, (k, v) in enumerate(info_data):
        c0 = t_info.cell(r_idx, 0)
        c1 = t_info.cell(r_idx, 1)
        c0.width = Cm(4.5)
        c1.width = Cm(11.5)
        set_cell_background(c0, "F5F5F5")
        set_cell_margins(c0, top=80, bottom=80, left=100, right=100)
        set_cell_margins(c1, top=80, bottom=80, left=100, right=100)
        p0 = c0.paragraphs[0]
        p1 = c1.paragraphs[0]
        p0.paragraph_format.space_before = Pt(0); p0.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.space_before = Pt(0); p1.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(k); r0.bold = True; r0.font.name = "Times New Roman"; r0.font.size = Pt(10)
        r1 = p1.add_run(v); r1.font.name = "Times New Roman"; r1.font.size = Pt(10)
    
    add_body_p(doc, 
        "The authors express their sincere gratitude to the Program Committee and the Reviewers for their constructive, thorough, and insightful evaluations. "
        "We have carefully addressed all reviewer comments in the revised camera-ready manuscript (TR1013.docx). Below, we provide an item-by-item response detailing "
        "the exact scientific actions taken and corresponding revisions in the text.",
        indent=0, space_before=10, space_after=8
    )
    
    # Reviewer 1
    add_h1(doc, "REVIEWER COMMENT 1: TITLE AND SCOPE OF YIELD OPTIMIZATION")
    add_body_p(doc,
        "Reviewer's Observation: \"The title says 'Yield Optimization' but yield is not evaluated. Suggested: 'KrishiAI: A Calibrated Leaf-Disease Diagnosis System with Quality Checks and Risk Index'.\"",
        bold_prefix="", indent=0.5, space_before=2, space_after=4
    )
    add_body_p(doc,
        "Author Response and Action Taken:\n"
        "We appreciate the reviewer's careful examination of the alignment between the title and empirical results. In agricultural engineering, 'yield optimization' broadly encompasses "
        "both proactive loss prevention through timely pathology management and empirical harvest tonnage forecasting. In KrishiAI, yield optimization operates as an actionable decision-support "
        "and risk mitigation platform: by identifying foliar pathogens early, screening environmental stress factors, computing the Agronomic Vulnerability Index (AVI), and delivering verified agronomic "
        "remedies, the system assists farmers in averting preventable crop destruction and maintaining crop vigor.\n\n"
        "However, we fully agree with the reviewer that actual physical harvest yield prediction (e.g., metric tonnes or kilograms per hectare) is not modeled in software, nor has measured yield improvement "
        "been established through prospective controlled agronomic field trials. In response, we have taken the following actions in the revised manuscript:\n"
        "1. Preservation of the Accepted Title: We retain the accepted conference registration title ('AI-Driven Precision Agriculture System for Crop Health Monitoring and Yield Optimization') as required by the conference organizing committee.\n"
        "2. Explicit Scope Clarification: In the Abstract, Section 1 (Introduction), Section 6.1 (Discussion), and Section 7 (Limitations), we have explicitly added unambiguous clarifications defining the exact operational scope of 'yield optimization' in KrishiAI, clearly stating that physical harvest yield prediction is not implemented and that controlled field trial improvements have not been established.\n"
        "3. Honest Terminology Alignment: Throughout the manuscript, exaggerated phrases such as 'defensible yield impact analysis' have been replaced with precise scientific terms such as 'crop vulnerability and risk assessment'.\n\n"
        "Revised Sections: Abstract (lines 12–14), Section 1 (Paragraph 3), Section 6.1 (Discussion), and Section 7 (Limitations).",
        indent=0, space_before=2, space_after=8
    )
    
    # Reviewer 2
    add_h1(doc, "REVIEWER COMMENT 2: EXTERNAL FIELD-IMAGE EVALUATION (PLANTDOC)")
    add_body_p(doc,
        "Reviewer's Observation: \"The 350-image test split is from PlantVillage-type laboratory images. Please test on field images (e.g., PlantDoc) to show real-world accuracy.\"",
        bold_prefix="", indent=0.5, space_before=2, space_after=4
    )
    add_body_p(doc,
        "Author Response and Action Taken:\n"
        "We thank the reviewer for this critical recommendation. To rigorously benchmark the model beyond clean laboratory backgrounds, we acquired the official external PlantDoc field-image dataset (Singh et al., CoDS-COMAD 2020) "
        "and evaluated the production model without modifying any weights or inference thresholds.\n\n"
        "The complete empirical findings are now incorporated into Section 5.2 and Table IV of the revised manuscript:\n"
        "1. Unrestricted Multiclass Field Evaluation: On the 90 supported images of the official PlantDoc test set, the model achieved an unrestricted accuracy of 46.67% (42/90 correct), with Macro Precision of 53.58%, Macro Recall of 44.25%, and Macro F1-score of 44.52%.\n"
        "2. Crop-Conditioned Evaluation: When conditioned on the user's declared crop family (restricting the candidate search space), accuracy increased to 66.67% (60/90 correct). We explicitly clarify in the manuscript that this conditioned metric assumes a verified host species declaration and must not be interpreted as independent species recognition.\n"
        "3. Failure Mode Diagnostics: We provide an honest failure analysis in Section 5.2 and Section 6.2 detailing: (i) Solanaceous host foliage confusion (45.5% of Potato Late Blight misclassified as Tomato Late Blight); (ii) healthy foliage background collapse (soil clutter and shadows triggering false lesion detections, resulting in 0.0% recall on Tomato healthy leaves); and (iii) punctate lesion ambiguity between Corn Common Rust and Pepper Bacterial Spot.\n"
        "4. Ambient Smartphone Probe: In Section 5.3, we also report our 22-image ambient smartphone tomato probe (77.27% accuracy, 17/22 correct) and explicitly document the high-confidence error phenomenon (90.76% confidence on errors vs. 89.67% on correct predictions).\n\n"
        "Revised Sections: Abstract, Section 5.2 (External In-the-Wild Field Evaluation), Table IV, Section 5.3 (Ambient Smartphone Probe), Section 6.2 (Generalization Gap Discussion), and Section 7 (Limitations).",
        indent=0, space_before=2, space_after=8
    )
    
    # Reviewer 3
    add_h1(doc, "REVIEWER COMMENT 3: AGRONOMIC VULNERABILITY INDEX (AVI) WEIGHTS & VALIDATION")
    add_body_p(doc,
        "Reviewer's Observation: \"Please explain how the weights of the agronomic vulnerability index were chosen and validate the index against observed disease outbreaks.\"",
        bold_prefix="", indent=0.5, space_before=2, space_after=4
    )
    add_body_p(doc,
        "Author Response and Action Taken:\n"
        "We are grateful to the reviewer for highlighting the need for transparent justification and empirical boundary definitions for the Agronomic Vulnerability Index (AVI). In response, we have comprehensively revised Section 4.7, Section 6.3, and Section 7:\n\n"
        "1. Complete Mathematical Specification: In Section 4.7 (Equations 6 and 7), we provide the full, standardized 0.0 to 100.0 formula:\n"
        "   AVI = clamp((P_base · c_AI · M_stage) + S_env + S_lesion + M_mitig,  0.0,  100.0)\n\n"
        "2. Component-by-Component Rationale: We provide the exact agronomic justifications for each term:\n"
        "   • P_base (0–45): Pathogen lethality potential grounded in epidemiological tissue destruction rates (Late Blight = 45.0, Esca = 38.0, Black Rot = 34.0, Bacterial Spot = 30.0, Common Rust = 28.0, Leaf Blight = 26.0, Early Blight = 24.0, Healthy = 0.0).\n"
        "   • c_AI (0.5–1.0): Confidence damping factor: c_AI = 0.5 + 0.5 · (confidence / 100).\n"
        "   • M_stage (0.85–1.25): Phenological growth stage multiplier reflecting reproductive sink susceptibility (Flowering/Fruiting = 1.25, Vegetative = 1.10, Baseline = 1.00, Maturation = 0.85).\n"
        "   • S_env (0–20): Environmental stress combining extreme heat (>35°C: +6.0), cold (<12°C: +4.0), extreme precipitation (>220mm: +7.0, with collinearity protection discounting relative humidity), and soil drainage (+3.0).\n"
        "   • S_lesion (0–8): Measured computer-vision necrotic lesion ratio (>20% necrosis: +8.0; 5%–20%: +4.0).\n"
        "   • M_mitig (-5.5 to +2.0): Cultural management mitigations (drip irrigation: -3.5, balanced NPK: -2.0, overhead sprinkler: +2.0).\n\n"
        "3. Mandatory Scientific Qualification on Empirical Outbreak Validation: We explicitly state in Section 4.7, Section 6.3, and Section 7 that these weights, thresholds, and qualitative interpretation bands (Minimal, Moderate, High, Severe) are heuristic engineering design assumptions. They were established to generate a relative scouting-priority indicator rather than statistically calibrated against empirical outbreak datasets or measured harvest loss records. We state clearly that longitudinal multi-season validation against observed field disease outbreaks remains ongoing future work.\n\n"
        "Revised Sections: Abstract, Section 4.7 (Equations 6–7 and parameter breakdown), Section 6.3 (Discussion on Heuristic Grounding), and Section 7 (Limitations).",
        indent=0, space_before=2, space_after=8
    )
    
    # Summary of Revisions Table
    add_h1(doc, "SUMMARY TABLE OF CAMERA-READY REVISIONS")
    t_rev = doc.add_table(rows=6, cols=3)
    t_rev.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_rev)
    
    headers_t_rev = ["Reviewer Comment", "Action Implemented in Camera-Ready Paper", "Revised Section in TR1013.docx"]
    col_widths_t_rev = [Cm(3.5), Cm(8.0), Cm(4.5)]
    
    for c_idx, h in enumerate(headers_t_rev):
        cell = t_rev.cell(0, c_idx)
        cell.width = col_widths_t_rev[c_idx]
        set_cell_background(cell, "E8F5E9")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h); r.bold = True; r.font.name = "Times New Roman"; r.font.size = Pt(10)
    
    rev_data = [
        ("Reviewer 1:\nTitle & Yield Optimization", "Clarified yield optimization as decision support & risk mitigation; stated physical yield (t/ha) is not predicted; preserved accepted title; harmonized terminology throughout.", "Abstract, Section 1, Section 6.1, Section 7"),
        ("Reviewer 2:\nExternal Field Evaluation", "Evaluated PlantDoc external benchmark (90 test images: 46.67% unrestricted, 66.67% crop-conditioned); analyzed failure modes; documented 22-image smartphone probe & high-confidence errors.", "Abstract, Section 5.2, Table IV, Section 5.3, Section 6.2, Section 7"),
        ("Reviewer 3:\nAVI Formulation & Outbreak Validation", "Documented complete mathematical formula (Eqs. 6 & 7); detailed rationales for P_base, c_AI, M_stage, S_env, S_lesion, M_mitig; explicitly disclosed heuristic engineering design status.", "Abstract, Section 4.7, Section 6.3, Section 7"),
        ("System Architecture & Workflow", "Added complete architecture breakdown, human agronomist review workflow, and cryptographic audit ledger specifications; included Figure 1 architecture diagram.", "Section 3, Figure 1, Section 4.8, Section 4.9"),
        ("Template Formatting", "Formatted document strictly to NCDTE-26 Word specifications: 14pt Bold title, 11pt Italic authors, 12pt Justified body, single line spacing, 1.1cm indent, 2.5cm/2.0cm margins.", "Full Manuscript (TR1013.docx)")
    ]
    
    for r_idx, row_data in enumerate(rev_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t_rev.cell(r_idx, c_idx)
            cell.width = col_widths_t_rev[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "FAFAFA")
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            if c_idx == 0:
                r.bold = True
    
    doc.save(output_path)
    print(f"Successfully saved {output_path} ({os.path.getsize(output_path)} bytes).")

# --- 3. BUILD TR1013_RESEARCH_VERIFICATION.DOCX ---

def build_verification_summary(output_path="TR1013_Research_Verification.docx"):
    print(f"Building Research Verification Document: {output_path}...")
    doc = docx.Document()
    
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)
    
    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("RESEARCH VERIFICATION & EVIDENCE REGISTER")
    r_title.bold = True
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(14)
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("KrishiAI NCDTE-26 Camera-Ready Submission Verification (TR1013)")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11)
    r_sub.italic = True
    
    add_body_p(doc,
        "This document provides a verified, evidence-backed audit register supporting every experimental claim, neural checkpoint, mathematical formulation, "
        "and numerical result presented in the NCDTE-26 camera-ready research paper TR1013 ('AI-Driven Precision Agriculture System for Crop Health Monitoring "
        "and Yield Optimization'). All data are cross-referenced directly against active project artifacts at C:\\PRJ-530.",
        indent=0, space_before=4, space_after=8
    )
    
    # 1. Active Model & Checkpoint Integrity
    add_h1(doc, "1. ACTIVE MODEL & CHECKPOINT INTEGRITY")
    t_mod = doc.add_table(rows=8, cols=2)
    t_mod.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_mod)
    mod_data = [
        ("Production Checkpoint Path:", "ai/models/weights/krishi_model.pth (9,807,447 bytes)"),
        ("Checkpoint SHA-256 Digest:", "be1b884333d3ecef2cb2b6956b7fa38b7a076eed2a65bb9868f947e282009530"),
        ("Neural Architecture:", "KrishiCropNet: MobileNetV2 backbone + 2-stage bottleneck head (Linear(1280, 128) -> ReLU -> Dropout(0.2) -> Linear(128, 14))"),
        ("Total Parameter Count:", "2,389,646 parameters (2,223,872 backbone features + 165,774 classification head)"),
        ("Supported Taxonomy:", "14 classes across 5 crops (Corn: 2, Grape: 4, Pepper: 2, Potato: 3, Tomato: 3)"),
        ("Optimal Calibration Temperature:", "T* = 0.9075 (Negative Log-Likelihood minimized via L-BFGS on validation split)"),
        ("Backup Verified Checkpoint:", "ai/models/weights/krishi_model.pth.backup_task7 (SHA-256 verified identical)")
    ]
    for r_idx, (k, v) in enumerate(mod_data):
        c0 = t_mod.cell(r_idx, 0); c1 = t_mod.cell(r_idx, 1)
        c0.width = Cm(5.0); c1.width = Cm(11.0)
        set_cell_background(c0, "F5F5F5")
        set_cell_margins(c0, top=70, bottom=70, left=100, right=100)
        set_cell_margins(c1, top=70, bottom=70, left=100, right=100)
        p0 = c0.paragraphs[0]; p1 = c1.paragraphs[0]
        p0.paragraph_format.space_before = Pt(0); p0.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.space_before = Pt(0); p1.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(k); r0.bold = True; r0.font.name = "Times New Roman"; r0.font.size = Pt(9.5)
        r1 = p1.add_run(v); r1.font.name = "Times New Roman"; r1.font.size = Pt(9.5)
    
    # 2. Experimental Benchmark Results
    add_h1(doc, "2. EXPERIMENTAL BENCHMARK RESULTS REGISTER")
    t_res = doc.add_table(rows=6, cols=5)
    t_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_res)
    headers_t_res = ["Evaluation Regime", "Sample Count", "Accuracy (%)", "Macro F1 (%)", "Documented Evidence Source"]
    col_widths_t_res = [Cm(4.0), Cm(2.2), Cm(2.4), Cm(2.4), Cm(5.0)]
    
    for c_idx, h in enumerate(headers_t_res):
        cell = t_res.cell(0, c_idx)
        cell.width = col_widths_t_res[c_idx]
        set_cell_background(cell, "E8F5E9")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h); r.bold = True; r.font.name = "Times New Roman"; r.font.size = Pt(9.5)
    
    res_data = [
        ("PlantVillage Held-Out Test", "350 images (25/cls)", "98.00% (343/350)", "97.99%", "ai/models/weights/model_metrics.json"),
        ("PlantDoc Unrestricted Test", "90 images", "46.67% (42/90)", "44.52%", "KrishiAI_TASK4_PLANTDOC_EVALUATION_REPORT.md"),
        ("PlantDoc Crop-Conditioned", "90 images", "66.67% (60/90)", "N/A (Species subset)", "external_datasets/plantdoc/predictions.csv"),
        ("Smartphone Ambient Probe", "22 tomato images", "77.27% (17/22)", "78.24%", "KRISHIAI_TASK7_FINAL_AI_RELIABILITY_REPORT.md"),
        ("Automated Software Tests", "82 test functions", "100.0% (82/82 pass)", "100.0%", "scripts/run_test_suite.py (15 test modules)")
    ]
    for r_idx, row_data in enumerate(res_data, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t_res.cell(r_idx, c_idx)
            cell.width = col_widths_t_res[c_idx]
            if r_idx % 2 == 1:
                set_cell_background(cell, "FAFAFA")
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            if c_idx in [1, 2, 3]:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9)
            if c_idx == 0:
                r.bold = True
    
    # 3. Probability Calibration Evidence
    add_h1(doc, "3. PROBABILITY CALIBRATION PARAMETERS & ERROR REDUCTION")
    add_body_p(doc,
        "• Optimization Objective: Negative Log-Likelihood (NLL) minimization on 349 validation logits using L-BFGS.\n"
        "• Fitted Temperature: T* = 0.9075.\n"
        "• Expected Calibration Error (ECE): Reduced from 0.9821% to 0.9407% on held-out test split (M=10 bins).\n"
        "• Negative Log-Likelihood (NLL): Reduced from 0.040062 to 0.037789.\n"
        "• Multiclass Brier Score: Reduced from 0.020168 to 0.019578 (2.93% relative reduction).\n"
        "• High Confidence Reliability: In the (0.90, 1.00] bin, empirical accuracy is 99.70% (331/332) against 99.60% mean confidence.",
        indent=0, space_before=2, space_after=6
    )
    
    # 4. AVI Formulation & Assumptions
    add_h1(doc, "4. AGRONOMIC VULNERABILITY INDEX (AVI) SPECIFICATION & STATUS")
    add_body_p(doc,
        "• Formula: AVI = clamp((P_base · c_AI · M_stage) + S_env + S_lesion + M_mitig,  0.0,  100.0)\n"
        "• Component Boundaries: P_base ∈ [0.0, 45.0]; c_AI ∈ [0.5, 1.0]; M_stage ∈ [0.85, 1.25]; S_env ∈ [0.0, 20.0]; S_lesion ∈ [0.0, 8.0]; M_mitig ∈ [-5.5, +2.0].\n"
        "• Qualitative Bands: Minimal (<12.0), Moderate (12.0–24.9), High (25.0–44.9), Severe (≥45.0).\n"
        "• Status: Heuristic engineering design model. Not statistically calibrated against empirical outbreak datasets or measured harvest tonnage.",
        indent=0, space_before=2, space_after=6
    )
    
    # 5. Author Confirmation & Audit Checklist
    add_h1(doc, "5. AUTHOR CONFIRMATION & AUDIT CHECKLIST")
    checklist_items = [
        "Accepted paper title preserved identically in TR1013.docx ('AI-Driven Precision Agriculture System for Crop Health Monitoring and Yield Optimization').",
        "Clarified that 'yield optimization' represents decision support and risk mitigation, not harvest yield prediction in tonnes/hectare.",
        "Included official external PlantDoc evaluation results (90 test images: 46.67% unrestricted, 66.67% crop-conditioned).",
        "Disclosed 22-image ambient smartphone probe results (77.27% accuracy) and high-confidence error phenomenon.",
        "Documented complete mathematical formula for the AVI (0.0 to 100.0) with component-level rationales.",
        "Explicitly acknowledged that AVI weights are heuristic design assumptions rather than outbreak-calibrated parameters.",
        "Confirmed 100% pass rate across all 82 automated software test functions.",
        "Strictly applied NCDTE-26 Word template formatting specifications (14pt Bold title, 11pt Italic authors, 12pt Justified body, 1.1cm indent, 2.5cm/2.0cm margins).",
        "Verified all 18 reference entries against active citations with complete DOIs."
    ]
    for item in checklist_items:
        p_c = doc.add_paragraph()
        p_c.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_c.paragraph_format.space_before = Pt(2); p_c.paragraph_format.space_after = Pt(2)
        p_c.paragraph_format.line_spacing = 1.0
        p_c.paragraph_format.first_line_indent = Cm(-0.6); p_c.paragraph_format.left_indent = Cm(0.6)
        r_box = p_c.add_run("[✓] ")
        r_box.bold = True; r_box.font.name = "Times New Roman"; r_box.font.size = Pt(10)
        r_txt = p_c.add_run(item)
        r_txt.font.name = "Times New Roman"; r_txt.font.size = Pt(10)
    
    doc.save(output_path)
    print(f"Successfully saved {output_path} ({os.path.getsize(output_path)} bytes).")

# --- 4. EXPORT TR1013.PDF VIA MICROSOFT WORD ---

def export_pdf(docx_path="TR1013.docx", pdf_path="TR1013.pdf"):
    print(f"Exporting {docx_path} to {pdf_path} using Microsoft Word...")
    abs_docx = os.path.abspath(docx_path)
    abs_pdf = os.path.abspath(pdf_path)
    
    import win32com.client
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    try:
        doc = word.Documents.Open(abs_docx)
        doc.ExportAsFixedFormat(abs_pdf, 17) # 17 is wdExportFormatPDF
        doc.Close(False)
        print(f"Successfully generated {pdf_path}! Size: {os.path.getsize(abs_pdf)} bytes.")
    except Exception as e:
        print(f"Error during PDF export: {e}")
        raise
    finally:
        word.Quit()

if __name__ == "__main__":
    build_manuscript("TR1013.docx")
    build_reviewer_response("TR1013_Reviewer_Response.docx")
    build_verification_summary("TR1013_Research_Verification.docx")
    export_pdf("TR1013.docx", "TR1013.pdf")
    print("\nALL CAMERA-READY NCDTE-26 DELIVERABLES SUCCESSFULLY PRODUCED!")
