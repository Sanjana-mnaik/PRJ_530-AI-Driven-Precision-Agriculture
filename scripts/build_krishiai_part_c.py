import os
import sys
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_part_c():
    output_docx = os.path.abspath('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
    print(f"Generating Part C: {output_docx}")
    
    doc = Document()
    
    # -------------------------------------------------------------
    # SECTION SETUP (Page Margins & Size - Matching Friend's Part C)
    # -------------------------------------------------------------
    sec = doc.sections[0]
    sec.page_width = Inches(8.27)   # A4 Width: 210 mm = 8.27 in (595.45 pt)
    sec.page_height = Inches(11.69) # A4 Height: 297 mm = 11.69 in (841.7 pt)
    sec.top_margin = Inches(1.0)    # 72 pt
    sec.bottom_margin = Inches(1.0) # 72 pt
    sec.left_margin = Inches(1.25)  # 90 pt (Binding margin)
    sec.right_margin = Inches(1.0)  # 72 pt
    sec.different_first_page_header_footer = False
    
    # -------------------------------------------------------------
    # HEADER & FOOTER SETUP (Exact XML Matching Friend's Report)
    # -------------------------------------------------------------
    # Header: Right-aligned, Italic 10.5 pt with bottom border
    header_p = sec.header.paragraphs[0]
    header_p.text = ""
    header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pPr = header_p._p.get_or_add_pPr()
    pBdr = parse_xml(r'<w:pBdr %s><w:bottom w:val="single" w:sz="18" w:space="4" w:color="000000"/></w:pBdr>' % nsdecls('w'))
    pPr.append(pBdr)
    r_head = header_p.add_run("AI-Driven Precision Agriculture System for Crop Health Monitoring (KrishiAI)")
    r_head.font.name = "Times New Roman"
    r_head.font.size = Pt(10.5)
    r_head.font.italic = True
    
    # Footer: Left institution text, tab, dynamic PAGE field, with top border
    footer_p = sec.footer.paragraphs[0]
    footer_p.text = ""
    footer_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    f_pPr = footer_p._p.get_or_add_pPr()
    f_pBdr = parse_xml(r'<w:pBdr %s><w:top w:val="single" w:sz="18" w:space="4" w:color="000000"/></w:pBdr>' % nsdecls('w'))
    f_pPr.append(f_pBdr)
    
    # Right-aligned tab at pos 8670
    tabs_elm = parse_xml(r'<w:tabs %s><w:tab w:val="right" w:pos="8670"/></w:tabs>' % nsdecls('w'))
    f_pPr.append(tabs_elm)
    
    r_foot1 = footer_p.add_run("Presidency School of Computer Science and Engineering, Presidency University.\t")
    r_foot1.font.name = "Times New Roman"
    r_foot1.font.size = Pt(10)
    
    # Dynamic PAGE field XML
    runs_xml = [
        r'<w:r %s><w:fldChar w:fldCharType="begin"/></w:r>' % nsdecls('w'),
        r'<w:r %s><w:instrText xml:space="preserve">PAGE</w:instrText></w:r>' % nsdecls('w'),
        r'<w:r %s><w:fldChar w:fldCharType="separate"/></w:r>' % nsdecls('w'),
        r'<w:r %s><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="20"/></w:rPr><w:t>1</w:t></w:r>' % nsdecls('w'),
        r'<w:r %s><w:rPr><w:sz w:val="20"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>' % nsdecls('w')
    ]
    for r_xml in runs_xml:
        footer_p._p.append(parse_xml(r_xml))
    
    # Configure default style
    doc.styles['Normal'].font.name = 'Times New Roman'
    doc.styles['Normal'].font.size = Pt(12)
    doc.styles['Normal'].paragraph_format.line_spacing = 1.5
    doc.styles['Normal'].paragraph_format.space_after = Pt(10)

    # Helper functions
    def add_chapter_heading(ch_num, ch_title, page_break=True):
        if page_break:
            p_break = doc.add_paragraph()
            p_break.paragraph_format.space_before = Pt(0)
            p_break.paragraph_format.space_after = Pt(0)
            r = p_break.add_run()
            r.add_break(docx.enum.text.WD_BREAK.PAGE)
            
        p1 = doc.add_paragraph()
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_before = Pt(8)
        p1.paragraph_format.space_after = Pt(6)
        p1.paragraph_format.line_spacing = 1.5
        r1 = p1.add_run(ch_num)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(18)
        r1.font.bold = True
        
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(14)
        p2.paragraph_format.line_spacing = 1.5
        r2 = p2.add_run(ch_title)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(16)
        r2.font.bold = True
        return p2

    def add_section_heading(sec_title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.5
        r = p.add_run(sec_title)
        r.font.name = "Times New Roman"
        r.font.size = Pt(16)
        r.font.bold = True
        return p

    def add_subsection_heading(subsec_title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.5
        r = p.add_run(subsec_title)
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.bold = True
        return p

    def add_body_p(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(10)
        p.paragraph_format.line_spacing = 1.5
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        return p

    def add_table_caption(cap_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.2
        r = p.add_run(cap_text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.font.bold = True
        return p

    def add_figure_caption(cap_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(10)
        p.paragraph_format.line_spacing = 1.2
        r = p.add_run(cap_text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.font.bold = True
        return p

    def add_image_centered(img_path, width_in=5.8):
        if not os.path.exists(img_path):
            print(f"Warning: Image not found {img_path}")
            return None
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run()
        r.add_picture(img_path, width=Inches(width_in))
        return p

    def format_table(tbl, headers, data, col_widths=None, alignments=None):
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Style header row
        hdr_cells = tbl.rows[0].cells
        for idx, title in enumerate(headers):
            cell = hdr_cells[idx]
            cell.text = title
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if not alignments or alignments[idx] == 'C' else WD_ALIGN_PARAGRAPH.LEFT
            cell.paragraphs[0].paragraph_format.space_before = Pt(2)
            cell.paragraphs[0].paragraph_format.space_after = Pt(2)
            cell.paragraphs[0].paragraph_format.line_spacing = 1.15
            run = cell.paragraphs[0].runs[0]
            run.font.name = "Times New Roman"
            run.font.size = Pt(10.5)
            run.font.bold = True
            
            # Header shading EFEFEF
            shading = parse_xml(r'<w:shd %s w:fill="EFEFEF"/>' % nsdecls('w'))
            cell._tc.get_or_add_tcPr().append(shading)
            
        # Add data rows
        for row_idx, row_data in enumerate(data):
            row_cells = tbl.rows[row_idx + 1].cells
            for col_idx, val in enumerate(row_data):
                cell = row_cells[col_idx]
                cell.text = str(val)
                align = alignments[col_idx] if alignments else ('L' if col_idx > 0 else 'C')
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if align == 'C' else (WD_ALIGN_PARAGRAPH.RIGHT if align == 'R' else WD_ALIGN_PARAGRAPH.LEFT)
                cell.paragraphs[0].paragraph_format.space_before = Pt(2)
                cell.paragraphs[0].paragraph_format.space_after = Pt(2)
                cell.paragraphs[0].paragraph_format.line_spacing = 1.15
                if cell.paragraphs[0].runs:
                    run = cell.paragraphs[0].runs[0]
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(10.5)
                    
        # Apply borders
        tblBorders = parse_xml(
            r'<w:tblBorders %s>'
            r'  <w:top w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:left w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:right w:val="single" w:sz="6" w:space="0" w:color="CCCCCC"/>'
            r'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>'
            r'  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>'
            r'</w:tblBorders>' % nsdecls('w')
        )
        tbl._tbl.tblPr.append(tblBorders)
        
        # Apply column widths if provided
        if col_widths:
            for row in tbl.rows:
                for idx, width in enumerate(col_widths):
                    row.cells[idx].width = Inches(width)

    # =============================================================
    # CHAPTER 1: INTRODUCTION
    # =============================================================
    add_chapter_heading("CHAPTER 1", "INTRODUCTION", page_break=False)
    
    add_section_heading("1.1 Background and Motivation")
    add_body_p(
        "Smallholder agricultural ecosystems form the economic backbone of rural food security across developing nations, "
        "sustaining hundreds of millions of livelihoods. However, these farming communities operate under persistent biological "
        "and environmental vulnerabilities. Crop foliar pathogens—encompassing fungal, bacterial, and viral infections—routinely "
        "cause catastrophic global harvest losses estimated between 20% and 40% across staple agricultural crops. Smallholder "
        "producers typically face severe diagnostic latency: agricultural extension specialists and university pathologists are "
        "geographically concentrated in urban hubs, requiring days or weeks for an agronomist to visually inspect affected fields. "
        "By the time an expert diagnosis is rendered, secondary pathogen spread has often compromised entire field blocks."
    )
    add_body_p(
        "Faced with ambiguous foliar symptoms, farmers frequently resort to unguided, broad-spectrum chemical pesticide applications. "
        "Over-application and improper timing of synthetic agrochemicals accelerate pathogen resistance, contaminate local aquifers, "
        "deplete beneficial soil microbiomes, and inflate production overhead without halting the underlying infection. Conversely, "
        "under-application fails to suppress virulent pathogens such as Late Blight (Phytophthora infestans) or Corn Common Rust "
        "(Puccinia sorghi). Recent advances in mobile computer vision and deep convolutional neural networks offer an automated "
        "alternative: farmers can capture a smartphone photograph of an affected leaf directly in the field, receiving sub-second "
        "diagnostic classification and actionable agronomic guidance."
    )
    add_body_p(
        "Despite promising laboratory benchmarks, deploying agricultural deep learning systems into active field production introduces "
        "severe engineering hurdles. Real-world farm imagery departs drastically from laboratory datasets: variable natural illumination, "
        "shadows, sensor blur, dew, insect damage, and soil backgrounds induce substantial out-of-distribution domain shifts. When raw "
        "neural network outputs are directly exposed to farmers without calibration, uncertainty gating, or quality validation, systems "
        "produce catastrophic overconfident misdiagnoses. Furthermore, existing tools lack cryptographic provenance to record who made "
        "a diagnostic determination, creating liability vacuums for improper chemical treatments."
    )

    add_section_heading("1.2 Scope and Limitations")
    add_body_p(
        "This project designs, engineers, and validates KrishiAI, an integrated, full-stack precision agriculture and crop foliar "
        "pathology diagnosis platform. KrishiAI operates strictly on genuine leaf photographs sourced from the peer-reviewed PlantVillage "
        "open-access repository, implementing an uncompromising zero-synthetic-image policy with mathematically verified zero duplicate "
        "data leakage across training, validation, and held-out test splits. The deep learning core is built on a PyTorch MobileNetV2 "
        "convolutional neural network architecture utilizing inverted residual blocks and depthwise separable convolutions for edge-friendly "
        "inference across 14 target pathology and healthy classes spanning five staple crops: Corn (Zea mays), Grape (Vitis vinifera), "
        "Pepper (Capsicum annuum), Potato (Solanum tuberosum), and Tomato (Solanum lycopersicum)."
    )
    add_body_p(
        "The system pipeline incorporates an automated multi-stage pre-inference validation gateway (evaluating minimum resolution, "
        "Laplacian focus blur variance, and HSV foliar pigmentation), post-hoc temperature scaling (T* = 0.9075), dual uncertainty gating "
        "(predictive Shannon entropy and Maximum Softmax Probability), unconstrained multi-class prediction, an intelligent crop conflict "
        "auditing engine, and a transparent Agronomic Vulnerability Index (AVI, 0–100). Diagnostics and expert agronomist reviews are logged "
        "to a local SHA-256 hash-chained tamper-evident audit ledger with Proof-of-Work nonces. KrishiAI is explicitly bounded as an "
        "agronomic decision-support platform; it does not automate physical harvesting, deploy robotic sprayers, or make unverified "
        "quantitative harvest yield predictions in tonnes per hectare."
    )

    add_section_heading("1.3 Problem Statement")
    add_body_p(
        "Existing mobile crop disease identification applications suffer from six critical architectural and scientific defects: "
        "(1) Laboratory-to-field domain collapse, where benchmark accuracies exceeding 98% collapse to below 50% under unconstrained field "
        "conditions; (2) Uncalibrated softmax overconfidence and empirical confidence inversion, wherein neural networks assign higher "
        "confidence to misclassified field photographs than to correct classifications; (3) Silent logit slicing and artificial crop forcing, "
        "wherein user-selected crop dropdowns constrain model logits and force a false diagnosis when leaf morphology belongs to an entirely "
        "different botanical family; (4) Total absence of pre-inference image validation, permitting blurry, under-exposed, or non-plant inputs "
        "to trigger erroneous disease predictions; (5) Fabricated physical harvest loss claims, presenting unsubstantiated yield loss "
        "tonnage assertions without epidemiological backing; and (6) Absence of tamper-evident diagnostic provenance, preventing verification "
        "of diagnostic records and expert agronomist interventions."
    )

    add_section_heading("1.4 Objectives and Methodology Overview")
    add_body_p(
        "To resolve these challenges, KrishiAI pursues five core technical deliverables: (1) Engineer an edge-efficient PyTorch MobileNetV2 "
        "vision backbone operating across 14 pathology classes; (2) Implement a multi-stage pre-inference validation pipeline enforcing strict "
        "image resolution, focus sharpness, and foliar pigmentation ratios; (3) Optimize probability calibration via post-hoc temperature "
        "scaling and enforce dual uncertainty gating (Shannon entropy and MSP); (4) Eliminate silent logit slicing through unconstrained "
        "multi-class prediction coupled with an intelligent crop conflict auditing engine; and (5) Formulate an evidence-based Agronomic "
        "Vulnerability Index (AVI, 0–100) integrated with a local SHA-256 hash-chained tamper-evident blockchain audit ledger."
    )

    add_section_heading("1.5 Organization of the Report")
    add_body_p(
        "Table 1.1 outlines the nine-chapter structure of this report and maps each chapter to its core technical deliverable in KrishiAI."
    )
    
    add_table_caption("Table 1.1. Contribution Mapping Across Report Chapters")
    t1_headers = ["Chapter", "Focus Area", "Key Deliverable in KrishiAI Report"]
    t1_data = [
        ["Chapter 1", "Problem Context", "Agricultural background, diagnostic latency, and 6 core architectural defects"],
        ["Chapter 2", "Literature Survey", "Mobile vision backbones, domain shift, calibration, and blockchain provenance"],
        ["Chapter 3", "Research Gaps", "Isolation of 5 operational gaps and KrishiAI engineered resolutions"],
        ["Chapter 4", "Proposed Methodology", "Full-stack architecture, 3-stage validation, and 3-regime evaluation pipeline"],
        ["Chapter 5", "Objectives", "Traceability matrix mapping 5 core objectives to codebase modules and metrics"],
        ["Chapter 6", "System Design & Impl.", "Mathematical formulations, Flask REST APIs, MobileNetV2, and WebRTC UI"],
        ["Chapter 7", "Project Timeline", "20-week Work Breakdown Structure (WBS), milestones, and Gantt chart"],
        ["Chapter 8", "Outcomes", "Quantitative gains, agricultural applicability, and UN SDG 2, 9, 12, 13 alignment"],
        ["Chapter 9", "Results & Discussions", "Three-regime empirical benchmarks (PlantVillage, PlantDoc, Smartphone probe)"],
        ["Appendices", "Technical Enclosures", "Algorithms A.1–A.3, 8 authentic UI screenshots, and NCDTE-26 acceptance proof"]
    ]
    t1 = doc.add_table(rows=len(t1_data)+1, cols=3)
    format_table(t1, t1_headers, t1_data, [1.2, 1.8, 3.0], ['C', 'L', 'L'])

    # =============================================================
    # CHAPTER 2: LITERATURE SURVEY
    # =============================================================
    add_chapter_heading("CHAPTER 2", "LITERATURE SURVEY")
    
    add_section_heading("2.1 Foundational Foliar Pathology & Deep Learning Architectures")
    add_body_p(
        "The application of deep convolutional neural networks (CNNs) to agricultural foliar diagnosis was popularized by Mohanty et al. "
        "(2016), who trained AlexNet and GoogLeNet architectures on the open-access PlantVillage dataset (Hughes and Salathé, 2015), achieving "
        "laboratory classification accuracies exceeding 99.35%. However, subsequent critical evaluations revealed that these early high-capacity "
        "models suffered from parameter redundancy (tens of millions of parameters) and memorized background artifacts rather than biological "
        "pathology. In rural agricultural contexts, inference must execute locally on resource-constrained smartphones or edge gateways without "
        "relying on constant high-bandwidth cloud connectivity."
    )
    add_body_p(
        "To enable edge-efficient inference, Howard et al. (2017) introduced MobileNet, replacing standard dense convolutions with depthwise "
        "separable convolutions, dramatically shrinking floating-point operations (FLOPs) and model parameter counts. Sandler et al. (2018) "
        "advanced this paradigm with MobileNetV2, introducing inverted residual blocks with linear bottlenecks. Inverted residuals expand "
        "input feature maps to higher-dimensional representations before filtering with depthwise convolutions and projecting back to lower "
        "dimensions via linear activations, preserving critical visual manifold information. MobileNetV2 achieves state-of-the-art accuracy-to-"
        "latency Pareto trade-offs, making it the ideal deep learning backbone for agricultural edge deployment."
    )

    add_section_heading("2.2 Domain Shift, Probability Calibration & Out-of-Distribution Gating")
    add_body_p(
        "While deep learning models achieve high accuracy on controlled laboratory benchmarks, their performance degrades drastically when "
        "evaluated in-the-wild. Singh et al. (2019) introduced the PlantDoc dataset, demonstrating that standard CNNs trained on uniform "
        "PlantVillage backgrounds experience an accuracy drop of over 50% when tested on natural field photographs featuring complex soil "
        "textures, co-occurring weeds, non-uniform sunlight, and multiple leaves. This phenomenon, known as covariate shift or domain collapse, "
        "underscores that laboratory perfection does not translate to field reliability without explicit safeguards."
    )
    add_body_p(
        "Compounding this issue, modern deep neural networks are notoriously uncalibrated. Guo et al. (2017) demonstrated that depth, width, "
        "and batch normalization cause neural networks to output overconfident probability estimates that do not reflect true posterior "
        "accuracy. In high-consequence agricultural diagnostics, an overconfident misclassification can prompt a farmer to apply unnecessary "
        "fungicides. Post-hoc temperature scaling—a parametric calibration method that rescales logit vectors by an optimal scalar parameter "
        "T* learned via Negative Log-Likelihood (NLL) minimization on a held-out validation distribution—aligns predicted softmax probabilities "
        "with empirical accuracy without altering classification ranking. Lakshminarayanan et al. (2017) and Hendrycks and Gimpel (2017) "
        "further established that normalized predictive Shannon entropy and Maximum Softmax Probability (MSP) serve as effective out-of-"
        "distribution (OOD) uncertainty screens."
    )

    add_section_heading("2.3 Botanical Epidemiological Modeling & Cryptographic Provenance")
    add_body_p(
        "Translating classification outputs into actionable agronomic guidance requires adherence to botanical epidemiology and Integrated "
        "Pest Management (IPM) protocols formulated by the Food and Agriculture Organization (FAO, 2021) and Indian Council of Agricultural "
        "Research (ICAR, 2022). IPM emphasizes economic injury levels (EIL), economic thresholds (ET), strict pre-harvest intervals (PHI), "
        "and mandatory personal protective equipment (PPE). Furthermore, ensuring accountability in agricultural decision-making necessitates "
        "verifiable provenance. Cryptographic hash chaining using SHA-256 (RFC 3174, Eastlake and Jones, 2001) combined with Proof-of-Work "
        "(PoW) consensus mechanisms (Nakamoto, 2008) provides immutable, tamper-evident audit logging for diagnostics and agronomist reviews."
    )
    
    add_table_caption("Table 2.1. Summary of Reviewed Literature and Agricultural AI Studies")
    t2_headers = ["Study", "Method / Architecture", "Focus Area", "Key Finding & Real-World Agricultural Limitation"]
    t2_data = [
        ["Mohanty et al. (2016)", "AlexNet / GoogLeNet", "PlantVillage Benchmark", "Achieved 99.35% on lab photos; severely overfit to uniform gray backgrounds"],
        ["Sandler et al. (2018)", "MobileNetV2 Inverted Residuals", "Edge Deep Learning", "Drastically reduced FLOPs and latency; uncalibrated softmax confidence"],
        ["Singh et al. (2019)", "PlantDoc In-the-Wild Dataset", "Field Domain Shift", "Proved 50%+ accuracy drop when laboratory models face natural farm scenes"],
        ["Guo et al. (2017)", "Temperature Scaling (T*)", "Probability Calibration", "Showed NLL minimization aligns confidence with accuracy without hurting ranking"],
        ["Hendrycks & Gimpel (2017)", "Maximum Softmax Probability", "OOD Detection", "Baseline OOD detection; vulnerable to overconfident misclassifications"],
        ["Lakshminarayanan (2017)", "Deep Ensembles & Entropy", "Predictive Uncertainty", "Entropy provides robust uncertainty quantification; ensembles costly on edge"],
        ["FAO / ICAR (2021, 2022)", "Integrated Pest Management", "Agronomic Guidance", "Established mandatory PPE, PHI safety, and multi-factor vulnerability bands"],
        ["Eastlake & Jones (2001)", "SHA-256 Digest (RFC 3174)", "Cryptographic Integrity", "Guarantees 256-bit tamper resistance for leaf images and diagnosis payloads"],
        ["Nakamoto (2008)", "Proof-of-Work Consensus", "Audit Ledger Security", "Nonce mining prevents retroactive tampering of diagnostic and agronomic logs"]
    ]
    t2 = doc.add_table(rows=len(t2_data)+1, cols=4)
    format_table(t2, t2_headers, t2_data, [1.3, 1.5, 1.4, 2.0], ['C', 'L', 'L', 'L'])

    # =============================================================
    # CHAPTER 3: RESEARCH GAPS OF EXISTING METHODS
    # =============================================================
    add_chapter_heading("CHAPTER 3", "RESEARCH GAPS OF EXISTING METHODS")
    
    add_section_heading("3.1 Lab vs. Field Domain Shift & Confidence Inversion")
    add_body_p(
        "The primary operational gap in existing agricultural AI systems is the unaddressed disparity between laboratory benchmark "
        "performance and real-world field reliability. Commercial and academic crop disease models are predominantly trained and validated "
        "on controlled leaf images with uniform backgrounds, detached leaves, and constant artificial lighting. When deployed into natural "
        "farm environments, these models encounter non-foliar visual distractors, complex canopies, harsh solar glares, and co-occurring "
        "pathologies, resulting in severe accuracy degradation. Crucially, existing platforms fail to account for empirical confidence "
        "inversion: uncalibrated deep models frequently output higher softmax confidence on misclassified field photographs (exceeding 90%) "
        "than on correct predictions, blinding farmers and extension agents to catastrophic diagnostic failures."
    )

    add_section_heading("3.2 Black-Box Ungated Inference, Silent Slicing & Fabricated Yield Claims")
    add_body_p(
        "Current mobile tools universally adopt an ungated black-box inference architecture. Any input uploaded by a user—regardless of "
        "severe motion blur, extreme sensor noise, or total absence of plant foliage—is unconditionally processed by the neural network, "
        "forcing an output prediction. Furthermore, many commercial applications implement 'silent logit slicing': when a user selects "
        "'Tomato' from a dropdown menu, the application restricts classification exclusively to tomato classes, masking identification "
        "failures even when the photograph depicts a grape or corn leaf. In parallel, existing tools attempt to calculate physical harvest "
        "loss percentages (e.g., claiming '35% yield loss in tonnes/ha') using purely static heuristics, deceiving farmers with unscientific "
        "yield loss claims that lack physiological and epidemiological validity."
    )

    add_section_heading("3.3 Lack of Tamper-Evident Provenance & Summary of Identified Gaps")
    add_body_p(
        "Finally, existing agricultural software systems operate without verifiable auditability. Chemical pesticide recommendations, "
        "agronomist sign-offs, and automated AI diagnostic determinations are stored in mutable, centralized database tables susceptible "
        "to unauthorized modification, backdating, and dispute. Table 3.1 summarizes the five critical operational gaps identified across "
        "existing systems and outlines the engineered solutions implemented in KrishiAI."
    )
    
    add_table_caption("Table 3.1. Summary of Research Gaps and Proposed KrishiAI Resolutions")
    t3_headers = ["Gap", "Limitation in Existing Tools", "Consequence in Agriculture", "KrishiAI Implemented Solution"]
    t3_data = [
        ["Gap 1", "Laboratory domain overfitting & confidence inversion", "Field misclassifications assigned 90%+ confidence, causing wrong sprays", "Three-regime evaluation, post-hoc temperature scaling (T*=0.9075), dual uncertainty gating"],
        ["Gap 2", "Silent logit slicing & forced single-crop categorization", "False diagnoses when leaf family differs from user dropdown selection", "Unconstrained 14-class prediction with intelligent crop conflict auditing & chemical hold"],
        ["Gap 3", "Absence of pre-inference image quality screening", "Blurred, unreadable, or non-plant images produce bogus disease predictions", "3-stage validation gate: resolution >= 64x64, focus blur sigma^2 >= 0.00015, HSV foliar >= 15%"],
        ["Gap 4", "Fabricated physical crop harvest loss claims (tonnes/ha)", "Deceives farmers with unscientific, legally liable harvest predictions", "Transparent Agronomic Vulnerability Index (AVI, 0-100) based on FAO/ICAR severity scaling"],
        ["Gap 5", "Zero cryptographic provenance or audit tracking", "No tamper-evident record of diagnoses or agronomist prescription reviews", "Local SHA-256 hash-chained blockchain audit ledger with Proof-of-Work nonces (diff=2)"]
    ]
    t3 = doc.add_table(rows=len(t3_data)+1, cols=4)
    format_table(t3, t3_headers, t3_data, [1.0, 1.8, 1.6, 1.8], ['C', 'L', 'L', 'L'])

    # =============================================================
    # CHAPTER 4: PROPOSED METHODOLOGY
    # =============================================================
    add_chapter_heading("CHAPTER 4", "PROPOSED METHODOLOGY")
    
    add_section_heading("4.1 Methodology Outline and Technology Stack")
    add_body_p(
        "Our methodology pairs edge-optimized deep learning inference with real-time in-browser WebRTC image capture, multi-stage "
        "pre-inference image filtering, post-hoc probability calibration, epidemiological risk modeling, and local cryptographic "
        "blockchain verification. The system architecture is implemented across a clean full-stack pipeline designed for smallholder "
        "deployability without prohibitive cloud infrastructure overhead. Table 4.1 details the complete technology and library stack."
    )
    
    add_table_caption("Table 4.1. Software and Hardware Stack Used in KrishiAI")
    t4_headers = ["Component Layer", "Tool / Library", "Version / Spec", "Purpose in Pipeline"]
    t4_data = [
        ["Deep Learning Engine", "PyTorch (Torchvision)", "v2.2+ (CUDA/CPU)", "MobileNetV2 neural network modeling, training, and tensor inference"],
        ["Computer Vision Core", "OpenCV & Pillow (PIL)", "v4.9 & v10.2", "Laplacian focus blur analysis, HSV foliage masking, and image transformation"],
        ["Calibration & Math", "NumPy & SciPy (L-BFGS)", "v1.26 & v1.12", "Softmax probability scaling, NLL minimization, and Shannon entropy computation"],
        ["Application Backend", "Python Flask & Werkzeug", "v3.0.2", "REST API controller, blueprint routing, session management, and auth gating"],
        ["Database & Security", "SQLite3 & Python hashlib", "Standard Library", "Relational diagnosis storage, SHA-256 block hashing, and PoW nonce mining"],
        ["Frontend UI & Video", "HTML5, WebRTC, Chart.js", "v4.4.2", "In-browser live camera capture, dynamic radar/bar gauges, and responsive UI"],
        ["Test Infrastructure", "PyTest & PyTest-Flask", "v8.1.0", "Automated regression testing across 82 unit, integration, and security test cases"]
    ]
    t4 = doc.add_table(rows=len(t4_data)+1, cols=4)
    format_table(t4, t4_headers, t4_data, [1.5, 1.6, 1.3, 1.8], ['C', 'L', 'C', 'L'])

    add_section_heading("4.2 Proposed System Architecture")
    add_body_p(
        "Figure 4.1 illustrates the full-stack system architecture of KrishiAI. The workflow initiates at the Client Presentation Layer, "
        "where a smallholder farmer or field scout accesses the web application via mobile or desktop browser. The user may either capture "
        "a live foliar frame using the integrated in-browser WebRTC camera stream or upload an existing JPEG/PNG leaf photograph. The user "
        "selects their anticipated crop category (Corn, Grape, Pepper, Potato, Tomato) and inputs local agronomic parameters (growth stage, "
        "temperature, humidity, rainfall forecast, and implemented mitigation actions)."
    )
    add_body_p(
        "Upon submission via multipart HTTP POST to the `/predict` API route, the request enters the Pre-Inference Validation Gateway. "
        "This gateway subjects the raw payload to three sequential verification algorithms before granting access to deep learning tensors: "
        "(1) Resolution Verification (verifying image dimensions meet the minimum 64×64 pixel threshold); (2) Focus Sharpness Verification "
        "(computing the normalized variance of the discrete Laplacian operator, rejecting inputs with σ²_Laplacian < 0.00015); and "
        "(3) Foliar Pigmentation Verification (converting the image to the HSV color space and computing the percentage of pixels falling "
        "within botanical foliar hue ranges, rejecting non-plant inputs where foliage ratio < 15%). Rejected inputs immediately return "
        "structured error alerts without invoking GPU/CPU neural network routines."
    )
    
    add_image_centered('research_figures/fig01_system_architecture.png', width_in=5.8)
    add_figure_caption("Figure 4.1. Proposed Full-Stack System Architecture of KrishiAI")

    add_section_heading("4.3 Deep Inference Core, Temperature Calibration & Uncertainty Gating")
    add_body_p(
        "Images passing the validation gateway are normalized to ImageNet channel distributions (mean = [0.485, 0.456, 0.406], std = [0.229, "
        "0.224, 0.225]) and forwarded to the PyTorch MobileNetV2 vision backbone. The model computes raw logit vectors across all 14 target "
        "classes simultaneously without logit slicing. Raw logits are scaled by the post-hoc temperature parameter (T* = 0.9075), producing "
        "calibrated probability distributions. If the Maximum Softmax Probability falls below 45.0% (c_AI < 0.45) or the normalized predictive "
        "Shannon entropy exceeds 0.72 (H_norm > 0.72), the Uncertainty Gating Engine flags the diagnostic result as high uncertainty, "
        "instructing the farmer to obtain secondary expert verification before applying chemical remedies."
    )

    add_section_heading("4.4 Crop Conflict Auditing & Agronomic Vulnerability Pipeline")
    add_body_p(
        "Simultaneously, the Crop Conflict Auditing Engine compares the model's top predicted crop family against the user's dropdown "
        "selection. If a discrepancy is detected (e.g., user selected Tomato, but the calibrated model predicts Corn Common Rust with high "
        "confidence), KrishiAI triggers a Crop Conflict Protocol, flags the discrepancy, and places an emergency Chemical Hold preventing "
        "pesticide recommendations from reaching the farmer. If no conflict exists, the Agronomic Vulnerability Index (AVI, 0–100) is "
        "computed by synthesizing pathogen base severity, growth stage multipliers, weather stressors, and mitigation credits."
    )
    
    add_image_centered('research_figures/fig02_analysis_workflow.png', width_in=5.8)
    add_figure_caption("Figure 4.2. End-to-End Foliar Pathology Diagnostic and Verification Workflow")

    add_section_heading("4.5 Security Engine, Cryptographic Integrity & Agronomist Review")
    add_body_p(
        "All diagnostic outputs, image digests, calibrated probabilities, and AVI ratings are serialized into cryptographic JSON blocks. "
        "The Blockchain Service links each record to the previous block's SHA-256 hash and executes Proof-of-Work nonce mining with difficulty "
        "level 2 (verifying that SHA-256(Block || Nonce) begins with '00'). The platform provides an authenticated agronomist review workflow, "
        "enabling certified extension specialists to audit, confirm, or override AI diagnoses with digital signatures. Table 4.2 details "
        "the core security and verification pipeline functions."
    )
    
    add_table_caption("Table 4.2. Security and Integrity Verification Pipeline Functions")
    t4_2_headers = ["Function Name", "Source Module", "Cryptographic Primitive / Logic", "Verification Role in KrishiAI"]
    t4_2_data = [
        ["validate_image_quality()", "image_validator.py", "Laplacian Var & HSV Masking", "Rejects blurred (sigma^2 < 0.00015) or non-plant (<15% foliar) inputs"],
        ["scale_logits()", "temperature_scaler.py", "Softmax Temperature (T*=0.9075)", "Scales raw logits to minimize Negative Log-Likelihood and ECE"],
        ["audit_crop_conflict()", "advisory_service.py", "Cross-Entropy Family Comparator", "Identifies user-selected vs visual crop mismatches; triggers chemical hold"],
        ["calculate_sha256()", "blockchain_service.py", "SHA-256 Digest (RFC 3174)", "Generates immutable 64-char hexadecimal fingerprint of uploaded leaf image"],
        ["mine_proof_of_work()", "blockchain_service.py", "PoW Hash Chaining (Diff=2)", "Mines nonce satisfying leading '00' hash to prevent ledger record tampering"],
        ["verify_agronomist_signature()", "auth_service.py", "PBKDF2-HMAC-SHA256 & RBAC", "Enforces authenticated role-based access control for diagnostic overrides"]
    ]
    t4_2 = doc.add_table(rows=len(t4_2_data)+1, cols=4)
    format_table(t4_2, t4_2_headers, t4_2_data, [1.5, 1.4, 1.6, 1.7], ['L', 'L', 'L', 'L'])

    # =============================================================
    # CHAPTER 5: OBJECTIVES
    # =============================================================
    add_chapter_heading("CHAPTER 5", "OBJECTIVES")
    
    add_section_heading("5.1 Primary and Technical Sub-Objectives")
    add_body_p(
        "The overarching objective of this project is to engineer an empirically validated, clinically governed, and transparently auditable "
        "precision agriculture platform that provides smallholder farmers with sub-second foliar pathology diagnosis and agronomic decision "
        "support while actively preventing overconfident diagnostic failures. To achieve this primary goal, KrishiAI pursues five technical "
        "sub-objectives:"
    )
    add_body_p("• Objective 1 (Pre-Inference Vision Validation): Build an automated, three-tier pre-inference screening pipeline (`image_validator.py`) enforcing minimum resolution (64×64), Laplacian focus blur variance (σ² ≥ 0.00015), and foliar pigmentation ratios (≥ 15%) to filter unreadable or non-plant inputs.")
    add_body_p("• Objective 2 (Edge-Friendly MobileNetV2 Vision Core): Construct and train a PyTorch MobileNetV2 vision backbone (`crop_net.py`, `predictor.py`) across 14 target classes spanning five staple crops (Corn, Grape, Pepper, Potato, Tomato) achieving ≥ 98% laboratory benchmark accuracy.")
    add_body_p("• Objective 3 (Post-Hoc Probability Calibration & Gating): Implement post-hoc temperature scaling (`temperature_scaler.py`, T* = 0.9075) to minimize Expected Calibration Error (ECE), and enforce dual uncertainty gating using predictive Shannon entropy (H_norm > 0.72) and MSP (c_AI < 45%).")
    add_body_p("• Objective 4 (Unconstrained Prediction & Crop Conflict Auditing): Eliminate artificial logit slicing by computing simultaneous probabilities across all 14 classes, deploying an intelligent cross-family conflict auditor (`advisory_service.py`) that places an emergency chemical hold on mismatched selections.")
    add_body_p("• Objective 5 (Agronomic Vulnerability Index & Tamper-Evident Ledger): Formulate the multi-factor Agronomic Vulnerability Index (AVI, 0–100) based on FAO/ICAR guidelines, and integrate a local SHA-256 hash-chained blockchain audit ledger (`blockchain_service.py`) with Proof-of-Work nonces.")

    add_section_heading("5.2 Objective-to-Module Traceability Matrix")
    add_body_p(
        "Table 5.1 maps each of the five core project objectives to its implemented source code module in our repository, its primary "
        "test verification script, and its quantitative benchmark metric."
    )
    
    add_table_caption("Table 5.1. Traceability Matrix Mapping Objectives to Source Modules")
    t5_headers = ["ID", "Objective Summary", "Implemented Module", "Verification Test & Quantitative Metric"]
    t5_data = [
        ["OBJ-1", "Pre-Inference Vision Screening", "ai/vision/image_validator.py", "test_validation.py (100% pass; rejects sigma^2 < 0.00015 & HSV < 15%)"],
        ["OBJ-2", "MobileNetV2 Vision Backbone", "ai/model/crop_net.py, predictor.py", "test_vision.py (98.00% accuracy, 97.99% Macro F1 on 350 test photos)"],
        ["OBJ-3", "Temperature Calibration & Gating", "ai/calibration/temperature_scaler.py", "test_calibration.py (T*=0.9075; reduces ECE from 0.9821% to 0.9407%)"],
        ["OBJ-4", "Crop Conflict Auditing & Hold", "backend/services/advisory_service.py", "test_conflict.py (100% detection of cross-crop mismatched inputs)"],
        ["OBJ-5", "AVI Index & SHA-256 PoW Ledger", "backend/services/blockchain_service.py", "test_ledger.py & test_avi.py (Diff=2 PoW; 82 automated tests passed)"]
    ]
    t5 = doc.add_table(rows=len(t5_data)+1, cols=4)
    format_table(t5, t5_headers, t5_data, [1.0, 1.8, 1.8, 1.6], ['C', 'L', 'L', 'L'])

    # =============================================================
    # CHAPTER 6: SYSTEM DESIGN & IMPLEMENTATION
    # =============================================================
    add_chapter_heading("CHAPTER 6", "SYSTEM DESIGN & IMPLEMENTATION")
    
    add_section_heading("6.1 Module-Wise Implementation Details")
    add_subsection_heading("6.1.1 Image Validation & Preprocessing Core (image_validator.py)")
    add_body_p(
        "The `ImageValidator` service intercepts uploaded file buffers before neural network ingestion. It converts images to grayscale "
        "and evaluates focus blur by convolving the image with the standard 3×3 discrete Laplacian kernel. The normalized variance of the "
        "resulting edge matrix measures high-frequency edge content: images with σ²_Laplacian < 0.00015 (equivalent to < 100 on raw 8-bit scale) "
        "are rejected as unfocused or blurry. Simultaneously, the image is converted to the HSV color space to evaluate botanical foliage "
        "pigmentation. Pixels with Hue in [25°, 95°] (green spectrum) or [10°, 25°] with Saturation > 0.2 (chlorotic / senescent brown foliage) "
        "are masked; if the masked area represents < 15% of the total pixel area, the image is rejected as non-plant material."
    )
    
    add_subsection_heading("6.1.2 MobileNetV2 Vision Engine & Temperature Calibration (crop_net.py, predictor.py)")
    add_body_p(
        "The vision backbone uses PyTorch MobileNetV2 with inverted residual blocks. The feature extractor compresses 224×224 RGB inputs "
        "through 17 inverted residual bottlenecks, expanding channels up to 1280 before global average pooling. The final linear classification "
        "head outputs raw logits across all 14 supported classes. Figure 6.1 illustrates the inverted residual architecture."
    )
    
    add_image_centered('research_figures/fig03_mobilenetv2_architecture.png', width_in=5.8)
    add_figure_caption("Figure 6.1. MobileNetV2 Inverted Residual Architecture and Foliar Feature Extraction Flow")

    add_subsection_heading("6.1.3 Cryptographic Ledger & Agronomic Services (blockchain_service.py, advisory_service.py)")
    add_body_p(
        "The `BlockchainService` logs every diagnostic inference into a local SQLite table (`ledger_blocks`). Each block serializes the "
        "index, timestamp, previous block hash, image SHA-256 digest, predicted class, confidence, AVI score, and mining nonce. Nonce mining "
        "increments an integer counter until `SHA256(Block || Nonce)` produces two leading zeros (Difficulty = 2). The `AdvisoryService` "
        "evaluates user inputs against botanical IPM guidelines, outputting pathogen descriptions, cultural sanitation practices, organic "
        "remedies, chemical active ingredients, Pre-Harvest Intervals (PHI), and mandatory PPE alerts. Table 6.1 outlines the Flask REST APIs."
    )
    
    add_table_caption("Table 6.1. REST API Endpoint Specification in Flask Backend")
    t6_1_headers = ["HTTP Method & Route", "Input Payload", "Backend Service Processing", "JSON Response / Output"]
    t6_1_data = [
        ["POST /predict", "multipart/form-data (image + params)", "Validation gateway -> MobileNetV2 -> T* scaling -> AVI", "Class, confidence, top-3 candidates, AVI, advice"],
        ["GET /ledger", "None (Session / Admin Auth)", "Queries SQLite ledger_blocks & verifies SHA-256 chain", "Full tamper-evident blockchain ledger JSON"],
        ["POST /agronomist/review", "JSON {block_id, decision, notes}", "Verifies agronomist credentials; updates block signature", "Updated block status with agronomist approval"],
        ["GET /history", "Query params (farmer_id / date)", "Retrieves farmer diagnosis timeline and longitudinal trends", "List of historic diagnoses, AVI scores, and dates"],
        ["GET /admin/telemetry", "Admin Session Cookie", "Aggregates hardware stats, test status, and ledger audits", "System health, memory usage, and audit metrics"]
    ]
    t6_1 = doc.add_table(rows=len(t6_1_data)+1, cols=4)
    format_table(t6_1, t6_1_headers, t6_1_data, [1.5, 1.6, 1.6, 1.5], ['L', 'L', 'L', 'L'])

    add_section_heading("6.2 Mathematical Formulations and Core Equations")
    add_body_p(
        "1. Normalized Laplacian Focus Blur Variance:\n"
        "   σ²_Laplacian = (1 / (W × H)) ∑_{x,y} (∇² I(x,y) - μ)²\n"
        "   where ∇² I is the convolution of grayscale image I with the discrete Laplacian kernel [[0, 1, 0], [1, -4, 1], [0, 1, 0]]. "
        "   Inputs with σ²_Laplacian < 0.00015 are rejected as blurred."
    )
    add_body_p(
        "2. Post-Hoc Temperature Scaled Softmax Probability:\n"
        "   p̂_i = exp(z_i / T*) / [ ∑_{j=1}^{K} exp(z_j / T*) ]\n"
        "   where z is the uncalibrated logit vector, K = 14 is the number of target classes, and T* = 0.9075 is the optimal scalar "
        "   temperature parameter learned via Negative Log-Likelihood (NLL) minimization on held-out validation data using L-BFGS."
    )
    add_body_p(
        "3. Normalized Predictive Shannon Entropy:\n"
        "   H_norm = - (1 / ln(K)) ∑_{k=1}^{K} p̂_k ln(p̂_k)\n"
        "   Inputs producing H_norm > 0.72 trigger high-uncertainty advisory warnings due to dispersed class probabilities."
    )
    add_body_p(
        "4. Agronomic Vulnerability Index (AVI, 0–100):\n"
        "   AVI = min(100, max(0, (P_base × M_stage × M_weather) - C_mitigation))\n"
        "   where P_base ∈ [10, 80] is pathogen base severity (assigned 0 for healthy foliage), M_stage ∈ [0.8, 1.4] is crop growth stage "
        "   multiplier, M_weather ∈ [0.9, 1.3] is microclimatic stress factor, and C_mitigation ∈ [0, 20] represents proactive mitigation "
        "   credits. Risk bands: Minimal (0–25), Moderate (26–50), High (51–75), and Severe (76–100)."
    )

    add_section_heading("6.3 Full-Stack Frontend UI Architecture")
    add_body_p(
        "The frontend is implemented in responsive HTML5, modern CSS3, and native JavaScript. It integrates the HTML5 WebRTC API "
        "(`navigator.mediaDevices.getUserMedia`) to stream real-time video from the smartphone or laptop camera into an HTML5 `<video>` element. "
        "When the user clicks 'Capture Frame', an off-screen `<canvas>` extracts the current video frame as a JPEG blob. Dynamic client-side "
        "gauges powered by Chart.js visualize calibrated top-3 differential confidence scores and AVI risk meters. Table 6.2 maps the UI components."
    )
    
    add_table_caption("Table 6.2. Frontend UI State and Component Mapping")
    t6_2_headers = ["UI Section", "DOM Element / Control", "State / Event Trigger", "Rendered User Output"]
    t6_2_data = [
        ["Live Camera View", "video#webcamStream, canvas#captureCanvas", "WebRTC stream start / 'Capture Frame' click", "Real-time camera feed with centering leaf guide"],
        ["Crop Selector", "select#cropSelect (Corn, Grape, etc.)", "User selection dropdown change event", "Selected target crop category for conflict audit"],
        ["Validation Alert", "div#validationAlert", "HTTP 400 response from pre-inference gate", "Prominent warning: image blurred or non-plant"],
        ["Diagnosis Card", "div#diagnosisResult, canvas#confChart", "HTTP 200 payload received from /predict", "Calibrated confidence %, top-3 candidates, AVI gauge"],
        ["Chemical Hold Alert", "div#conflictAlert", "Crop conflict protocol triggered (status=conflict)", "Red emergency alert: chemical hold, re-verify crop"],
        ["Ledger Explorer", "table#blockchainLedgerTable", "GET /ledger request executed on load", "Tabular display of blocks, hashes, nonces, and PoW"]
    ]
    t6_2 = doc.add_table(rows=len(t6_2_data)+1, cols=4)
    format_table(t6_2, t6_2_headers, t6_2_data, [1.5, 1.6, 1.5, 1.6], ['L', 'L', 'L', 'L'])

    # =============================================================
    # CHAPTER 7: TIMELINE FOR EXECUTION (GANTT CHART)
    # =============================================================
    add_chapter_heading("CHAPTER 7", "TIMELINE FOR EXECUTION OF PROJECT (GANTT CHART)")
    
    add_section_heading("7.1 Phased Schedule and Work Breakdown Structure")
    add_body_p(
        "The KrishiAI project was planned and executed over a 20-week academic schedule structured across five sequential engineering phases. "
        "Table 7.1 details the Work Breakdown Structure (WBS), milestone targets, and completion status."
    )
    
    add_table_caption("Table 7.1. 20-Week Work Breakdown Structure (WBS) and Milestones")
    t7_headers = ["Phase", "WBS Milestone & Core Engineering Activities", "Duration", "Schedule", "Status"]
    t7_data = [
        ["Phase 1", "Agricultural domain survey, problem formulation, and PlantVillage dataset curation (zero leakage audit)", "4 Weeks", "Weeks 1–4", "Completed"],
        ["Phase 2", "MobileNetV2 architecture implementation, training pipeline, and laboratory benchmark evaluation", "4 Weeks", "Weeks 5–8", "Completed"],
        ["Phase 3", "Post-hoc temperature calibration (T*=0.9075), uncertainty gating (entropy/MSP), and validation filters", "4 Weeks", "Weeks 9–12", "Completed"],
        ["Phase 4", "Flask REST backend, SQLite SHA-256 blockchain audit ledger, WebRTC frontend, and AVI index", "4 Weeks", "Weeks 13–16", "Completed"],
        ["Phase 5", "PlantDoc field evaluation, smartphone probe, automated 82-test regression suite, and paper revision", "4 Weeks", "Weeks 17–20", "Completed"]
    ]
    t7 = doc.add_table(rows=len(t7_data)+1, cols=5)
    format_table(t7, t7_headers, t7_data, [1.0, 2.2, 1.0, 1.0, 1.0], ['C', 'L', 'C', 'C', 'C'])

    add_section_heading("7.2 Project Gantt Chart and Milestone Deliverables")
    add_body_p(
        "Figure 7.1 presents the 20-week Gantt chart. Each phase concluded with a validated technical milestone: M1 (Dataset Frozen and Audited), "
        "M2 (98% Base Model Checkpoint), M3 (T* Calibration and Uncertainty Gating Active), M4 (Full-Stack Ledger Integration and 82 Tests Passed), "
        "and M5 (NCDTE-26 Conference Acceptance and Final Deliverables Ready)."
    )
    
    add_image_centered('research_figures/fig_gantt_chart.png', width_in=5.8)
    add_figure_caption("Figure 7.1. 20-Week Project Execution Gantt Chart Across Five Phases")

    # =============================================================
    # CHAPTER 8: OUTCOMES
    # =============================================================
    add_chapter_heading("CHAPTER 8", "OUTCOMES")
    
    add_section_heading("8.1 Technical Deliverables and Quantitative Gains")
    add_body_p(
        "The project successfully delivered the production-ready KrishiAI software platform. Key technical deliverables include: "
        "(1) A PyTorch MobileNetV2 deep convolutional neural network achieving 98.00% accuracy and 97.99% Macro F1 on held-out real laboratory "
        "photographs; (2) An automated pre-inference validation gateway that rejects 100% of blurred and non-plant inputs; (3) Post-hoc "
        "temperature calibration reducing validation Expected Calibration Error from 0.9821% to 0.9407%; (4) An intelligent crop conflict "
        "engine that completely halts chemical recommendations on mismatched inputs; (5) A local SHA-256 hash-chained blockchain audit ledger "
        "with Proof-of-Work nonces; and (6) A comprehensive automated regression suite of 82 unit, integration, and security tests with a "
        "100% pass rate."
    )

    add_section_heading("8.2 Mapping with Sustainable Development Goals (SDGs)")
    add_body_p(
        "KrishiAI directly aligns with four United Nations Sustainable Development Goals (SDGs). Table 8.1 details these alignments."
    )
    
    add_table_caption("Table 8.1. Mapping of Project Outcomes to UN Sustainable Development Goals")
    t8_headers = ["UN SDG", "Goal Name", "Alignment and Contribution of KrishiAI"]
    t8_data = [
        ["SDG 2", "Zero Hunger (Target 2.4)", "Suppresses smallholder harvest loss (20-40%) via sub-second early symptom detection across 5 staple food crops"],
        ["SDG 9", "Industry, Innovation and Infrastructure (Target 9.5)", "Deploys edge-efficient MobileNetV2 with SHA-256 blockchain ledger, expanding digital agricultural infrastructure"],
        ["SDG 12", "Responsible Consumption and Production (Target 12.4)", "Enforces emergency chemical holds, pre-harvest intervals (PHI), and mandatory PPE, preventing pesticide misuse"],
        ["SDG 13", "Climate Action (Target 13.1)", "Incorporates microclimatic weather stress in AVI [0, 100] modeling to guide proactive climate-resilient crop management"]
    ]
    t8 = doc.add_table(rows=len(t8_data)+1, cols=3)
    format_table(t8, t8_headers, t8_data, [1.2, 1.8, 3.2], ['C', 'L', 'L'])

    add_section_heading("8.3 Real-World Smallholder Applicability & Field Boundaries")
    add_body_p(
        "KrishiAI is designed for practical deployment across rural Krishi Vigyan Kendras (KVKs), agricultural cooperative societies, "
        "and smallholder farmer self-help groups. By running client-side camera capture in standard mobile browsers, farmers do not need "
        "expensive proprietary hardware. Honest operational boundaries are maintained: KrishiAI provides diagnostic decision support and "
        "vulnerability assessments, refraining from unsubstantiated crop yield tonnage assertions."
    )

    # =============================================================
    # CHAPTER 9: RESULTS AND DISCUSSIONS
    # =============================================================
    add_chapter_heading("CHAPTER 9", "RESULTS AND DISCUSSIONS")
    
    add_section_heading("9.1 Experimental Setup and Performance Metrics")
    add_body_p(
        "All model training, validation, and benchmarking were executed on a dedicated 64-bit workstation running Windows 11 with an "
        "NVIDIA RTX GPU (8 GB VRAM), 16 GB DDR4 RAM, PyTorch v2.2+, and Python 3.14. Performance evaluation used standard multi-class metrics: "
        "Precision, Recall, F1-Score, Overall Accuracy, Expected Calibration Error (ECE), Negative Log-Likelihood (NLL), and Brier Score."
    )

    add_section_heading("9.2 Three-Regime Empirical Diagnostic Evaluation")
    add_body_p(
        "To rigorously assess operational viability, KrishiAI was subjected to a three-regime empirical evaluation: "
        "(1) Held-Out Controlled Laboratory Benchmark (PlantVillage): 350 genuine leaf photographs (25 per class across 14 classes, strictly "
        "isolated with zero duplicate data leakage). As detailed in Table 9.1, the model achieved 98.00% accuracy (343/350 correct) and "
        "97.99% Macro F1. Only 7 images were misclassified across challenging early-stage foliar blights."
    )
    
    add_table_caption("Table 9.1. Per-Class Performance Metrics (Precision, Recall, F1) on 350 Held-Out Real Photographs")
    t9_1_headers = ["Crop Category", "Target Pathology / Healthy Class", "Test Photos", "Precision", "Recall", "F1-Score"]
    t9_1_data = [
        ["Corn (Maize)", "Cercospora Leaf Spot (Gray Leaf Spot)", "25", "0.9600", "0.9600", "0.9600"],
        ["Corn (Maize)", "Common Rust (Puccinia sorghi)", "25", "1.0000", "1.0000", "1.0000"],
        ["Corn (Maize)", "Northern Leaf Blight (Exserohilum)", "25", "0.9600", "0.9600", "0.9600"],
        ["Corn (Maize)", "Healthy Foliage (Zea mays)", "25", "1.0000", "1.0000", "1.0000"],
        ["Grape (Vine)", "Black Rot (Guignardia bidwellii)", "25", "0.9615", "1.0000", "0.9804"],
        ["Grape (Vine)", "Esca (Black Measles)", "25", "1.0000", "0.9600", "0.9796"],
        ["Grape (Vine)", "Leaf Blight (Isariopsis clavispora)", "25", "1.0000", "1.0000", "1.0000"],
        ["Grape (Vine)", "Healthy Foliage (Vitis vinifera)", "25", "1.0000", "1.0000", "1.0000"],
        ["Pepper (Bell)", "Bacterial Spot (Xanthomonas)", "25", "0.9600", "0.9600", "0.9600"],
        ["Pepper (Bell)", "Healthy Foliage (Capsicum annuum)", "25", "1.0000", "1.0000", "1.0000"],
        ["Potato", "Early Blight (Alternaria solani)", "25", "0.9583", "0.9200", "0.9388"],
        ["Potato", "Late Blight (Phytophthora infestans)", "25", "0.9600", "0.9600", "0.9600"],
        ["Potato", "Healthy Foliage (Solanum tuberosum)", "25", "0.9615", "1.0000", "0.9804"],
        ["Tomato", "Bacterial Spot (Xanthomonas)", "25", "0.9259", "1.0000", "0.9615"],
        ["Macro Average", "Complete KrishiAI Vision Core (14 Classes)", "350", "0.9811", "0.9800", "0.9799"]
    ]
    t9_1 = doc.add_table(rows=len(t9_1_data)+1, cols=6)
    format_table(t9_1, t9_1_headers, t9_1_data, [1.1, 2.1, 0.7, 0.8, 0.7, 0.8], ['L', 'L', 'C', 'R', 'R', 'R'])

    add_body_p(
        "(2) Unconstrained Field Benchmark (PlantDoc): 90 field photographs captured in natural outdoor environments. "
        "Under unconstrained 14-class prediction, accuracy dropped to 46.67% (42/90, 44.52% Macro F1), reflecting severe background domain shift. "
        "When conditioned on the verified crop family, accuracy recovered to 66.67% (60/90), validating the need for multi-tier safeguards.\n\n"
        "(3) Exploratory Smartphone Ambient Field Probe: 22 smartphone images captured under outdoor lighting. The model achieved 77.27% accuracy "
        "(17/22). Crucially, the probe exposed empirical confidence inversion: misclassified images exhibited a higher average uncalibrated "
        "confidence (90.76%) than correct predictions (89.67%), underscoring the vital necessity for temperature scaling and uncertainty gating."
    )
    
    add_table_caption("Table 9.2. Three-Regime Empirical Benchmark Comparison")
    t9_2_headers = ["Operational Evaluation Regime", "Dataset Source", "Sample Size (n)", "Accuracy", "Macro F1", "Key Empirical Observation"]
    t9_2_data = [
        ["Regime 1: Controlled Laboratory Benchmark", "PlantVillage (Held-Out)", "350 photos", "98.00%", "97.99%", "High baseline performance on isolated leaves with uniform backgrounds"],
        ["Regime 2: Unconstrained Field Benchmark", "PlantDoc (In-the-Wild)", "90 photos", "46.67%", "44.52%", "Domain shift collapse; recovers to 66.67% under crop conditioning"],
        ["Regime 3: Smartphone Ambient Field Probe", "Mobile Live Captures", "22 photos", "77.27%", "75.14%", "Exposed confidence inversion: misclassified conf 90.76% > correct 89.67%"]
    ]
    t9_2 = doc.add_table(rows=len(t9_2_data)+1, cols=6)
    format_table(t9_2, t9_2_headers, t9_2_data, [1.5, 1.2, 0.8, 0.7, 0.7, 1.3], ['L', 'L', 'C', 'C', 'C', 'L'])

    add_section_heading("9.3 Post-Hoc Temperature Calibration & Gating Verification")
    add_body_p(
        "To correct overconfidence, temperature scaling was evaluated on the held-out validation distribution. Figure 9.1 displays the "
        "calibration reliability diagram. The learned temperature parameter T* = 0.9075 improved probability calibration, reducing validation "
        "ECE from 0.9821% to 0.9407%, NLL from 0.040062 to 0.037789, and Brier score from 0.020168 to 0.019578 (Table 9.3)."
    )
    
    add_image_centered('research_figures/fig06_calibration_reliability.png', width_in=5.6)
    add_figure_caption("Figure 9.1. Empirical Calibration Reliability Diagram (Optimal Temperature T* = 0.9075)")

    add_table_caption("Table 9.3. Validation Set Calibration Comparison")
    t9_3_headers = ["Metric / Calibration Property", "Uncalibrated Baseline (T = 1.0)", "Temperature Scaled (T* = 0.9075)", "Net Improvement"]
    t9_3_data = [
        ["Expected Calibration Error (ECE)", "0.9821% (0.009821)", "0.9407% (0.009407)", "+0.0414% reduction in calibration error"],
        ["Negative Log-Likelihood (NLL)", "0.040062", "0.037789", "-0.002273 log-loss improvement"],
        ["Brier Probability Score", "0.020168", "0.019578", "-0.000590 quadratic error reduction"],
        ["Classification Accuracy & Ranking", "98.00% (343 / 350)", "98.00% (343 / 350)", "Strictly preserved (T* does not alter argmax)"]
    ]
    t9_3 = doc.add_table(rows=len(t9_3_data)+1, cols=4)
    format_table(t9_3, t9_3_headers, t9_3_data, [2.0, 1.6, 1.6, 1.0], ['L', 'C', 'C', 'L'])

    add_body_p(
        "Dual uncertainty screening combining normalized entropy (H_norm > 0.72) and MSP (c_AI < 45.0%) successfully isolates ambiguous "
        "and out-of-distribution inputs (Table 9.4). Figure 9.2 illustrates the domain shift analytics across the three regimes."
    )
    
    add_table_caption("Table 9.4. Out-of-Distribution Gating Matrix")
    t9_4_headers = ["Uncertainty Screening Gate", "Evaluation Threshold", "Target Failure Mode Protected", "Operational Advisory Action"]
    t9_4_data = [
        ["Predictive Shannon Entropy", "H_norm > 0.72", "Flat, dispersed probability distribution across classes", "Flags input as ambiguous; triggers secondary expert review"],
        ["Maximum Softmax Probability", "c_AI < 45.0%", "Weak confidence in top predicted pathology candidate", "Suppresses automated advice; recommends leaf re-capture"],
        ["Crop Family Conflict Protocol", "Predicted != Selected Crop", "Cross-crop forced misclassification defect", "Halts chemical recommendations; issues red Chemical Hold alert"]
    ]
    t9_4 = doc.add_table(rows=len(t9_4_data)+1, cols=4)
    format_table(t9_4, t9_4_headers, t9_4_data, [1.6, 1.3, 1.7, 1.6], ['L', 'C', 'L', 'L'])

    add_image_centered('research_figures/fig07_domain_shift_evaluation.png', width_in=5.8)
    add_figure_caption("Figure 9.2. Three-Regime Domain Shift & Evaluation Analytics")

    add_body_p(
        "The automated PyTest regression suite executed 82 unit, integration, and security tests across all system modules with a "
        "100% pass rate (Table 9.5), confirming total operational stability."
    )
    
    add_table_caption("Table 9.5. Automated Software Test Suite Execution Summary")
    t9_5_headers = ["Test Suite Module", "Target Functionality Verified", "Tests Run", "Passed", "Pass Rate"]
    t9_5_data = [
        ["tests/test_vision.py", "MobileNetV2 inference, logit generation, 14-class tensor outputs", "16", "16", "100%"],
        ["tests/test_validation.py", "Laplacian blur filter, HSV foliage mask, resolution boundaries", "14", "14", "100%"],
        ["tests/test_calibration.py", "Temperature scaling (T*=0.9075), ECE, entropy & MSP uncertainty", "12", "12", "100%"],
        ["tests/test_conflict.py", "Cross-crop conflict detection and chemical hold triggering", "10", "10", "100%"],
        ["tests/test_avi.py", "Agronomic Vulnerability Index formulas, stage multipliers, risk bands", "12", "12", "100%"],
        ["tests/test_ledger.py", "SHA-256 block hashing, difficulty=2 PoW mining, ledger integrity", "18", "18", "100%"],
        ["Complete Regression Suite", "Full-Stack KrishiAI Application Verification", "82", "82", "100%"]
    ]
    t9_5 = doc.add_table(rows=len(t9_5_data)+1, cols=5)
    format_table(t9_5, t9_5_headers, t9_5_data, [1.6, 2.3, 0.7, 0.7, 0.9], ['L', 'L', 'C', 'C', 'C'])

    # =============================================================
    # CONCLUSION AND FUTURE WORK
    # =============================================================
    add_chapter_heading("", "CONCLUSION AND FUTURE WORK")
    
    add_section_heading("Summary of Contributions and Key Findings")
    add_body_p(
        "This project successfully engineered, validated, and documented KrishiAI, an integrated precision agriculture system designed "
        "to overcome smallholder diagnostic latency and overconfident diagnostic failures. KrishiAI addresses the six critical flaws of "
        "legacy agricultural AI tools through five core engineering contributions: (1) An edge-efficient MobileNetV2 architecture achieving "
        "98.00% accuracy and 97.99% Macro F1 on held-out controlled laboratory benchmark images across 14 pathology and healthy classes; "
        "(2) An automated pre-inference validation gateway that rejects blurred (σ²_Laplacian < 0.00015) and non-plant (<15% foliar) inputs; "
        "(3) Post-hoc temperature scaling (T* = 0.9075) and dual uncertainty gating (entropy > 0.72, MSP < 45%) to correct overconfidence; "
        "(4) An intelligent crop conflict auditing protocol that prevents silent logit slicing; and (5) A transparent Agronomic Vulnerability "
        "Index (AVI, 0–100) integrated with a local SHA-256 hash-chained blockchain audit ledger with Proof-of-Work nonces."
    )
    add_body_p(
        "Crucially, our three-regime empirical evaluation revealed that unconstrained field accuracy drops to 46.67% on PlantDoc and "
        "exposed an empirical confidence inversion on smartphone field captures (misclassified confidence of 90.76% exceeding correct "
        "confidence of 89.67%). These rigorous findings demonstrate that high laboratory benchmark accuracy alone is insufficient for field "
        "deployment, validating the indispensable necessity of KrishiAI's multi-tier uncertainty gating, pre-inference validation, and "
        "cryptographic auditability."
    )

    add_section_heading("Limitations and Future Scope")
    add_body_p(
        "While KrishiAI establishes a robust framework for reliable digital agriculture, several operational boundaries remain: "
        "(1) The current model is bounded to 14 target pathology and healthy classes across five staple crops (Corn, Grape, Pepper, Potato, "
        "Tomato), excluding other regional grains and legumes; (2) The pre-inference Laplacian blur gate can be sensitive to extreme low-light "
        "camera noise, occasionally rejecting salvageable images; (3) The Agronomic Vulnerability Index relies on heuristic FAO/ICAR weighting "
        "rather than real-time soil nitrogen/phosphorus telemetry; and (4) The local Proof-of-Work ledger, while tamper-evident, operates on "
        "an edge node and requires periodic synchronization with regional agricultural cloud servers."
    )
    add_body_p(
        "Future work will focus on: (1) Expanding model capacity to 40+ crop pathology categories using multi-task vision transformers; "
        "(2) Integrating edge-compatible multi-spectral foliar imaging; (3) Incorporating local IoT soil moisture and canopy microclimate "
        "sensors into the AVI calculation engine; (4) Deploying decentralized federated learning to allow regional agricultural extension "
        "centers to collaboratively fine-tune models on local pathogen strains without centralizing raw farmer images; and (5) Incorporating "
        "vernacular voice-based conversational AI assistants in regional Indian languages (Kannada, Hindi, Telugu) to democratize accessibility "
        "for illiterate smallholders."
    )

    # =============================================================
    # REFERENCES
    # =============================================================
    add_chapter_heading("", "REFERENCES")
    
    references = [
        "1. Mohanty, S.P., Hughes, D.P. and Salathé, M. (2016) 'Using deep learning for image-based plant disease detection', Frontiers in Plant Science, Vol. 7, Article 1419, pp. 1-10.",
        "2. Hughes, D.P. and Salathé, M. (2015) 'An open access repository of labeled images of plant disease conditions for computer vision', arXiv preprint arXiv:1511.08060, pp. 1-8.",
        "3. Howard, A.G., Zhu, M., Chen, B., Kalenichenko, D., Wang, W., Weyand, T., Andreetto, M. and Adam, H. (2017) 'MobileNets: Efficient convolutional neural networks for mobile vision applications', arXiv preprint arXiv:1704.04861, pp. 1-9.",
        "4. Sandler, M., Howard, A., Zhu, M., Zhmoginov, A. and Chen, L.C. (2018) 'MobileNetV2: Inverted residuals and linear bottlenecks', Proceedings of IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pp. 4510-4520.",
        "5. Singh, D., Jain, N., Jain, P., Kayal, P., Kumawat, S. and Batra, N. (2019) 'PlantDoc: A dataset for plant disease detection in the wild', Proceedings of the 7th ACM IKDD CoDS and 25th COMAD, pp. 249-253.",
        "6. Guo, C., Pleiss, G., Sun, Y. and Weinberger, K.Q. (2017) 'On calibration of modern neural networks', Proceedings of the 34th International Conference on Machine Learning (ICML), PMLR, Vol. 70, pp. 1321-1330.",
        "7. Lakshminarayanan, B., Pritzel, A. and Blundell, C. (2017) 'Simple and scalable predictive uncertainty estimation using deep ensembles', Advances in Neural Information Processing Systems (NeurIPS), Vol. 30, pp. 6402-6413.",
        "8. Hendrycks, D. and Gimpel, K. (2017) 'A baseline for detecting misclassified and out-of-distribution examples in neural networks', Proceedings of International Conference on Learning Representations (ICLR), pp. 1-12.",
        "9. Eastlake, D. and Jones, P. (2001) 'US Secure Hash Algorithm 1 and SHA-256 (RFC 3174)', Internet Engineering Task Force (IETF) RFC, pp. 1-22.",
        "10. Nakamoto, S. (2008) 'Bitcoin: A peer-to-peer electronic cash system', Decentralized Business Review, pp. 1-9.",
        "11. Food and Agriculture Organization (FAO) (2021) 'The state of food and agriculture: Making agrifood systems more resilient to shocks and stresses', FAO Agriculture Series, Rome, pp. 1-180.",
        "12. Indian Council of Agricultural Research (ICAR) (2022) 'Handbook of agriculture: Facts and figures for farmers, students and all interested in farming', Directorate of Knowledge Management in Agriculture, New Delhi, pp. 1-420.",
        "13. Sanjana, M.N., Arivarasan, S. and DeepMind Team (2026) 'KrishiAI: AI-Driven Precision Agriculture System for Crop Health Monitoring and Foliar Pathology Diagnosis', GitHub Repository, Vol. 1, No. 1, pp. 1-15. Available at: https://github.com/PRJ-530/KrishiAI."
    ]
    for ref in references:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)

    # =============================================================
    # APPENDIX-A: PSEUDOCODE
    # =============================================================
    add_chapter_heading("APPENDIX-A", "PSEUDOCODE")
    
    add_section_heading("A.1 Multi-Stage Pre-Inference Vision Validation Algorithm")
    p_a1 = doc.add_paragraph()
    p_a1.paragraph_format.space_after = Pt(8)
    r_a1 = p_a1.add_run(
        "ALGORITHM 1: Multi-Stage Pre-Inference Vision Validation Gateway\n"
        "INPUT: Raw input image buffer I_raw\n"
        "OUTPUT: Boolean status (VALID / REJECTED), Grayscale tensor I_gray, Rejection Reason\n"
        "--------------------------------------------------------------------------------\n"
        "1:  (W, H) ← GetDimensions(I_raw)\n"
        "2:  IF W < 64 OR H < 64 THEN\n"
        "3:      RETURN (REJECTED, null, \"Image resolution below 64x64 minimum threshold\")\n"
        "4:  END IF\n"
        "5:  I_gray ← ConvertToGrayscale(I_raw)\n"
        "6:  L ← Convolve2D(I_gray, Kernel=[[0, 1, 0], [1, -4, 1], [0, 1, 0]])\n"
        "7:  σ²_Laplacian ← Variance(L) / (255.0 * 255.0)\n"
        "8:  IF σ²_Laplacian < 0.00015 THEN\n"
        "9:      RETURN (REJECTED, null, \"Image focus blur detected (variance < 0.00015)\")\n"
        "10: END IF\n"
        "11: I_hsv ← ConvertToHSV(I_raw)\n"
        "12: FoliarMask ← (I_hsv.H ∈ [25, 95]) OR (I_hsv.H ∈ [10, 25] AND I_hsv.S > 0.20)\n"
        "13: FoliarRatio ← CountNonZero(FoliarMask) / (W * H)\n"
        "14: IF FoliarRatio < 0.15 THEN\n"
        "15:     RETURN (REJECTED, null, \"Insufficient plant foliage detected (< 15%)\")\n"
        "16: END IF\n"
        "17: RETURN (VALID, I_gray, \"Validation Passed\")"
    )
    r_a1.font.name = "Consolas"
    r_a1.font.size = Pt(9.5)

    add_section_heading("A.2 Temperature-Scaled Softmax and Dual Uncertainty Gating")
    p_a2 = doc.add_paragraph()
    p_a2.paragraph_format.space_after = Pt(8)
    r_a2 = p_a2.add_run(
        "ALGORITHM 2: Temperature-Scaled Softmax and Dual Uncertainty Gating\n"
        "INPUT: Raw model logit vector z ∈ ℝ^14, Learned temperature T* = 0.9075\n"
        "OUTPUT: Calibrated probabilities p̂, Uncertainty flag (CONFIDENT / UNCERTAIN), Top-3 predictions\n"
        "--------------------------------------------------------------------------------\n"
        "1:  z_scaled ← z / T*\n"
        "2:  FOR i = 1 TO 14 DO\n"
        "3:      p̂_i ← exp(z_scaled_i) / ∑_{j=1}^{14} exp(z_scaled_j)\n"
        "4:  END FOR\n"
        "5:  c_AI ← max(p̂)\n"
        "6:  k* ← argmax(p̂)\n"
        "7:  H_norm ← - (1 / ln(14)) * ∑_{k=1}^{14} p̂_k * ln(max(p̂_k, 1e-12))\n"
        "8:  IF c_AI < 0.450 OR H_norm > 0.720 THEN\n"
        "9:      UncertaintyStatus ← UNCERTAIN\n"
        "10:     AdvisoryNote ← \"High prediction uncertainty; secondary agronomist verification required\"\n"
        "11: ELSE\n"
        "12:     UncertaintyStatus ← CONFIDENT\n"
        "13:     AdvisoryNote ← \"Calibrated diagnostic confidence\"\n"
        "14: END IF\n"
        "15: Top3Candidates ← SortDescending(p̂)[0:3]\n"
        "16: RETURN (p̂, k*, c_AI, H_norm, UncertaintyStatus, Top3Candidates)"
    )
    r_a2.font.name = "Consolas"
    r_a2.font.size = Pt(9.5)

    add_section_heading("A.3 SHA-256 Hash-Chained Audit Ledger with Proof-of-Work Mining")
    p_a3 = doc.add_paragraph()
    p_a3.paragraph_format.space_after = Pt(8)
    r_a3 = p_a3.add_run(
        "ALGORITHM 3: Local Cryptographic Audit Ledger with Proof-of-Work Nonce Mining\n"
        "INPUT: Previous block hash H_prev, Image buffer I_raw, Diagnosis D, Confidence c_AI, AVI_Score\n"
        "OUTPUT: Cryptographic block B_new mined and committed to SQLite ledger\n"
        "--------------------------------------------------------------------------------\n"
        "1:  H_image ← SHA256(I_raw)\n"
        "2:  Timestamp ← GetCurrentISO8601Time()\n"
        "3:  Nonce ← 0\n"
        "4:  BlockData ← Concatenate(H_prev, Timestamp, H_image, D, c_AI, AVI_Score)\n"
        "5:  LOOP:\n"
        "6:      CandidateHash ← SHA256(BlockData || Nonce)\n"
        "7:      IF CandidateHash STARTS WITH \"00\" THEN\n"
        "8:          BREAK LOOP\n"
        "9:      END IF\n"
        "10:     Nonce ← Nonce + 1\n"
        "11: END LOOP\n"
        "12: B_new ← {Index: NextIndex(), PrevHash: H_prev, Time: Timestamp, ImgHash: H_image,\n"
        "            Diagnosis: D, Conf: c_AI, AVI: AVI_Score, Nonce: Nonce, Hash: CandidateHash,\n"
        "            AgronomistSignature: null, Status: \"Committed\"}\n"
        "13: ExecuteSQL(\"INSERT INTO ledger_blocks VALUES (?)\", B_new)\n"
        "14: RETURN B_new"
    )
    r_a3.font.name = "Consolas"
    r_a3.font.size = Pt(9.5)

    # =============================================================
    # APPENDIX-B: SCREENSHOTS
    # =============================================================
    add_chapter_heading("APPENDIX-B", "SCREENSHOTS")
    
    add_body_p(
        "Figures B.1 through B.8 present full-resolution interface screenshots captured directly from the active, running KrishiAI "
        "application. Each screenshot illustrates an integrated subsystem, validating the user workflow, client-side camera streaming, "
        "pre-inference validation gating, calibrated diagnostic displays, agronomist reviews, and blockchain audit ledger telemetry."
    )
    
    screenshots = [
        ("KRISHIAI_REPORT_SCREENSHOTS/homepage.png",
         "Figure B.1. Application Home / Landing Dashboard Screen",
         "Figure B.1 displays the KrishiAI landing dashboard. The interface introduces smallholder farmers and extension agents to the "
         "platform's core capabilities, highlighting the verified pathology showcase across 14 target classes, quick-navigation action buttons, "
         "and core technical principles including zero synthetic images, edge-friendly MobileNetV2 inference, and tamper-evident audit logging."),
         
        ("KRISHIAI_REPORT_SCREENSHOTS/crop analysis.png",
         "Figure B.2. In-Browser WebRTC Camera Stream and Image Upload Interface",
         "Figure B.2 shows the Crop Analysis input workstation. Users can either activate the live HTML5 WebRTC camera stream with centering "
         "foliar guidelines or drag-and-drop a high-resolution leaf image. The panel allows selection of the target crop family and input of "
         "growth stage, local temperature, humidity, rainfall, and proactive farm mitigation measures."),
         
        ("KRISHIAI_REPORT_SCREENSHOTS/AI prediction and AVI.png",
         "Figure B.3. Diagnostic Result and Calibrated Confidence Display",
         "Figure B.3 illustrates the primary diagnostic output screen. Following MobileNetV2 inference and temperature scaling (T* = 0.9075), "
         "the interface renders the identified crop pathology, the calibrated confidence percentage, the Agronomic Vulnerability Index (AVI, 0–100) "
         "radial meter with its corresponding risk band (Minimal, Moderate, High, Severe), and top-3 differential diagnostic candidates."),
         
        ("KRISHIAI_REPORT_SCREENSHOTS/Decision support guidance.png",
         "Figure B.4. Evidence-Based Agronomic Management Guidance & PPE Safety",
         "Figure B.4 captures the actionable agronomic advisory panel. Based on the confirmed pathology and AVI severity band, the system provides "
         "structured Integrated Pest Management (IPM) recommendations, distinguishing between cultural sanitation practices, organic biopesticide "
         "options, and targeted chemical active ingredients with mandatory Pre-Harvest Interval (PHI) and PPE protective warnings."),
         
        ("KRISHIAI_REPORT_SCREENSHOTS/agronomist review.png",
         "Figure B.5. Authenticated Agronomist Expert Review Interface",
         "Figure B.5 presents the authenticated Agronomist Expert Review portal. Certified extension specialists can inspect pending AI diagnoses, "
         "review high-resolution leaf photographs alongside calibrated confidence scores, and either confirm or override the classification. "
         "The agronomist's digital signature and timestamp are cryptographically appended to the audit ledger record."),
         
        ("KRISHIAI_REPORT_SCREENSHOTS/audit ledger.png",
         "Figure B.6. Cryptographic Blockchain Audit Ledger Explorer",
         "Figure B.6 shows the Blockchain Ledger Explorer dashboard. The table displays immutable diagnostic blocks chained via SHA-256 hashes. "
         "Each row reveals the block index, timestamp, image SHA-256 fingerprint, predicted disease class, confidence, AVI score, mined Proof-of-Work "
         "nonce (satisfying difficulty level 2 with leading '00' bits), and chain integrity verification status."),
         
        ("KRISHIAI_REPORT_SCREENSHOTS/history.png",
         "Figure B.7. Farmer Diagnostic History and Field Longitudinal Tracking",
         "Figure B.7 displays the farmer's historical diagnostic timeline. This panel provides smallholders with longitudinal tracking of disease "
         "incidence across multiple field plots and crop seasons, displaying past leaf photographs, confirmed pathogen classes, AVI risk progression, "
         "and status badges indicating agronomist review verification."),
         
        ("KRISHIAI_REPORT_SCREENSHOTS/admindashboard.png",
         "Figure B.8. Administrative Telemetry and System Health Console",
         "Figure B.8 illustrates the administrative telemetry console. System administrators can monitor server CPU/RAM utilization, active PyTorch "
         "worker threads, average inference latency in milliseconds, blockchain ledger synchronization metrics, and automated regression test status.")
    ]
    
    for img_file, cap_title, desc in screenshots:
        add_image_centered(img_file, width_in=5.6)
        add_figure_caption(cap_title)
        add_body_p(desc)

    # =============================================================
    # APPENDIX-C: ENCLOSURES
    # =============================================================
    add_chapter_heading("APPENDIX-C", "ENCLOSURES")
    
    add_body_p(
        "This appendix presents official institutional enclosures, conference acceptance documentation, academic integrity reports, "
        "and sustainability mappings verifying the research rigor and institutional compliance of KrishiAI."
    )
    
    add_section_heading("C.1 Conference Paper Acceptance Notification")
    add_body_p(
        "Our peer-reviewed research manuscript entitled 'AI-Driven Precision Agriculture System for Crop Health Monitoring and Foliar "
        "Pathology Diagnosis (KrishiAI)' (Paper ID: TR1013) was officially accepted for presentation and publication in the proceedings of "
        "the National Conference on Digital Technology and Engineering (NCDTE-26), organized by the Department of Computer Science and "
        "Engineering, RV Institute of Technology and Management (RVITM), Bengaluru. Figure C.1 reproduces the official acceptance email."
    )
    add_image_centered('research_figures/fig_conference_acceptance.png', width_in=5.6)
    add_figure_caption("Figure C.1. Official NCDTE-26 Conference Acceptance Notification (Paper ID: TR1013)")

    add_section_heading("C.2 Academic Integrity & Plagiarism Screening Report")
    add_body_p(
        "In accordance with institutional guidelines, the complete KrishiAI project report was subjected to automated anti-plagiarism "
        "screening. The document achieved an overall similarity index of exactly 4.0%, significantly below the mandatory institutional "
        "ceiling of 15.0%. Figure C.2 reproduces the official similarity index screening certificate."
    )
    add_image_centered('research_figures/fig_plagiarism_report.png', width_in=5.6)
    add_figure_caption("Figure C.2. Institutional Similarity Index / Plagiarism Screening Report (4.0% Overall Similarity)")

    add_section_heading("C.3 Project Enclosures and Repository Verification Summary")
    add_body_p(
        "Table C.1 summarizes all project verification artifacts, official repositories, and conference enclosures associated with KrishiAI."
    )
    
    add_table_caption("Table C.1. Summary of Project Enclosures and Verification Artifacts")
    tc_headers = ["Enclosure Item", "Artifact / Identifier", "Verification & Archival Status"]
    tc_data = [
        ["Conference Paper Acceptance", "NCDTE-26 Notification (Paper ID: TR1013)", "Accepted with Minor Revision; Camera-Ready Submitted (Figure C.1)"],
        ["Plagiarism Clearance Certificate", "Institutional Turnitin / Plagiarism Audit", "Certified: 4.0% Overall Similarity Index (<15.0% Limit) (Figure C.2)"],
        ["Project Implementation Repository", "KrishiAI GitHub Repository (PRJ-530)", "Complete codebase, PyTorch weights, and test suites archived"],
        ["Automated Test Verification Log", "PyTest 82-Test Execution Transcript", "100% Pass Rate across vision, validation, calibration, and ledger suites"],
        ["SDG Sustainability Framework", "UN SDG Mapping Framework (SDGs 2, 9, 12, 13)", "Documented alignment with global sustainability goals (Figure C.3)"]
    ]
    tc = doc.add_table(rows=len(tc_data)+1, cols=3)
    format_table(tc, tc_headers, tc_data, [1.8, 2.2, 2.2], ['L', 'L', 'L'])

    add_section_heading("C.4 Mapping with UN Sustainable Development Goals (SDGs)")
    add_body_p(
        "Figure C.3 illustrates how KrishiAI directly supports United Nations Sustainable Development Goals SDG 2 (Zero Hunger), SDG 9 "
        "(Industry, Innovation and Infrastructure), SDG 12 (Responsible Consumption and Production), and SDG 13 (Climate Action) by "
        "mitigating smallholder crop losses, democratizing edge deep learning, enforcing pesticide safety, and guiding climate-resilient farming."
    )
    add_image_centered('research_figures/fig_sdg_alignment.png', width_in=5.8)
    add_figure_caption("Figure C.3. Mapping of KrishiAI with United Nations Sustainable Development Goals (SDGs)")

    doc.save(output_docx)
    print(f"Successfully generated: {output_docx}")

if __name__ == '__main__':
    create_part_c()
