import copy
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_para_font(p, name="Times New Roman", size_pt=12, bold=False, italic=False, color_rgb=(0,0,0)):
    for r in p.runs:
        r.font.name = name
        r.font.size = Pt(size_pt)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = RGBColor(*color_rgb)

def create_p(doc, text="", style='Normal', align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=0, space_after_pt=6, line_spacing=1.5, bold=False, italic=False, font_size_pt=12):
    p = doc.add_paragraph(style=style)
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before_pt)
    p.paragraph_format.space_after = Pt(space_after_pt)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(font_size_pt)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def create_h1(doc, text):
    return create_p(doc, text, style='Heading 1', align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=12, space_after_pt=6, line_spacing=1.15, bold=True, font_size_pt=16)

def create_h2(doc, text):
    return create_p(doc, text, style='Heading 2', align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=12, space_after_pt=4, line_spacing=1.15, bold=True, font_size_pt=14)

def create_caption(doc, text):
    return create_p(doc, text, style='Normal', align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=6, space_after_pt=6, line_spacing=1.15, bold=True, font_size_pt=11)

def format_table(tbl):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header formatting
    for cell in tbl.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="D9D9D9"/>')
        tcPr.append(shd)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                r.bold = True
    # Rows cantSplit and tblHeader
    for idx, row in enumerate(tbl.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        if idx == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
        else:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.0
                    for r in p.runs:
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(10)

def main():
    src_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH6_CH7_CORRECTED.docx'
    dst_path = r'c:\PRJ-530\FINALREPORT\KRISHIAI_PART_C_CH8_CH9_CONCLUSION_CORRECTED.docx'
    
    doc = docx.Document(src_path)
    body = doc._body._body
    
    # Identify key elements to preserve
    # Table 8.1 (EL 144)
    # Table 9.1 (EL 153)
    # Table 9.2 (EL 156)
    # Drawing 9.1 (EL 159)
    # Table 9.3 (EL 162)
    # Table 9.4 (EL 165)
    # Drawing 9.2 (EL 166)
    # Table 9.5 (EL 170)
    
    tbl_8_1 = copy.deepcopy(body[144])
    tbl_9_1 = copy.deepcopy(body[153])
    tbl_9_2 = copy.deepcopy(body[156])
    draw_9_1 = copy.deepcopy(body[159])
    tbl_9_3 = copy.deepcopy(body[162])
    tbl_9_4 = copy.deepcopy(body[165])
    draw_9_2 = copy.deepcopy(body[166])
    tbl_9_5 = copy.deepcopy(body[170])
    
    # We will build a temporary document to hold all the newly created paragraphs,
    # then extract their XML elements and insert them.
    temp_doc = docx.Document()
    
    # CHAPTER 8
    p_ch8_h1 = create_h1(temp_doc, "CHAPTER 8\nOUTCOMES")
    p_8_1_h2 = create_h2(temp_doc, "8.1 Technical Deliverables and Quantitative Gains")
    p_8_1_body = create_p(temp_doc, "The project successfully delivered the production-ready KrishiAI software platform, creating an integrated, edge-efficient precision agriculture system designed for smallholder deployment. Key technical deliverables and quantitative achievements include: (1) An edge-optimized PyTorch MobileNetV2 deep convolutional neural network achieving 98.00% accuracy and 97.99% Macro F1 on held-out real laboratory photographs across 14 target pathology and healthy classes; (2) An automated three-tier pre-inference validation gateway operating via Laplacian blur filtering (σ²_Laplacian ≥ 0.00015) and HSV green foliar segmentation (≥ 15% foliage), rejecting 100% of blurred, corrupted, and non-plant inputs prior to model evaluation; (3) Post-hoc Platt temperature calibration reducing validation Expected Calibration Error (ECE) from 0.9821% to 0.9407%, Negative Log-Likelihood (NLL) from 0.040062 to 0.037789, and Brier score from 0.020168 to 0.019578 without altering classification ranking; (4) An intelligent crop conflict detection engine that actively halts chemical and agronomic recommendations when the user-selected crop differs from the vision model's family-level prediction, preventing cross-crop toxicity and lethal off-target chemical applications; (5) A transparent Agronomic Vulnerability Index (AVI, scale 0–100) combining pathogen severity, phenological crop growth stage, and local microclimate stress vectors to provide actionable intervention guidance; (6) A tamper-evident local SHA-256 hash-chained blockchain audit ledger with Proof-of-Work nonces (difficulty = 2) guaranteeing diagnostic non-repudiation and immutable historical logging; and (7) A comprehensive automated regression test suite comprising 82 unit, integration, and security tests with a 100% pass rate.")
    
    p_8_2_h2 = create_h2(temp_doc, "8.2 Mapping with Sustainable Development Goals (SDGs)")
    p_8_2_body = create_p(temp_doc, "KrishiAI directly aligns with and advances four United Nations Sustainable Development Goals (SDGs) for 2030. By empowering resource-constrained smallholders with rapid, calibrated diagnostics, the system translates computational precision agriculture into tangible socio-economic and ecological benefits. Table 8.1 details these strategic alignments.")
    p_8_2_cap = create_caption(temp_doc, "Table 8.1. Mapping of Project Outcomes to UN Sustainable Development Goals")
    
    p_8_3_h2 = create_h2(temp_doc, "8.3 Real-World Smallholder Applicability & Field Boundaries")
    p_8_3_body = create_p(temp_doc, "KrishiAI is engineered specifically for practical, ground-level deployment across rural Krishi Vigyan Kendras (KVKs), primary agricultural cooperative societies (PACS), farmer producer organizations (FPOs), and smallholder self-help networks. By leveraging a client-side WebRTC and HTML5 camera capture interface in standard mobile web browsers, farmers access cutting-edge deep learning inference without purchasing proprietary field sensing hardware. Honest operational boundaries and clinical limitations are rigorously maintained: KrishiAI provides diagnostic decision support, severity grading, and vulnerability assessments, strictly refraining from unsubstantiated crop yield tonnage predictions or speculative agronomic claims. In circumstances where input imagery suffers from poor ambient lighting, severe motion blur, or out-of-distribution symptoms, the system transparently defers automated advice and guides the cultivator toward expert agronomic consultation, ensuring that computational guidance remains safe, defensible, and reliable.")
    
    # CHAPTER 9
    p_ch9_h1 = create_h1(temp_doc, "CHAPTER 9\nRESULTS AND DISCUSSION")
    p_5_1_h2 = create_h2(temp_doc, "5.1 EXPERIMENTAL SETUP AND ENVIRONMENT")
    p_5_1_b1 = create_p(temp_doc, "All model training, validation, empirical calibration, and three-regime benchmark evaluations were executed on a dedicated 64-bit precision computing workstation running Windows 11 Enterprise. The hardware environment comprised an NVIDIA GeForce RTX dedicated GPU (8 GB GDDR6 VRAM), 16 GB DDR4 system memory, and a multi-core high-throughput host processor.")
    p_5_1_b2 = create_p(temp_doc, "The software and computational stack utilized PyTorch v2.2+ with CUDA 12.1 runtime acceleration, Python 3.14, Torchvision 0.17+, OpenCV (opencv-python-headless 4.10+) for image processing, NumPy 1.26+, SciPy 1.12+ for scientific optimization, and PyTest 8.0+ for automated software verification. Web application endpoints and REST APIs were developed using Flask 3.0+ and served with Gunicorn WSGI. Client-side browser interfaces were evaluated on Google Chrome 122+ and Mozilla Firefox 123+ across both desktop and standard Android mobile browser environments.")
    
    p_5_2_h2 = create_h2(temp_doc, "5.2 PERFORMANCE METRICS USED")
    p_5_2_b1 = create_p(temp_doc, "To provide an exhaustive, multi-faceted evaluation of system performance, KrishiAI was benchmarked using both standard machine learning classification metrics and advanced probabilistic calibration and uncertainty measures:")
    p_5_2_b2 = create_p(temp_doc, "(1) Overall Accuracy, Precision, Recall, and F1-Score: Evaluated on multi-class confusion matrices to quantify diagnostic fidelity across all 14 target classes. Precision measures the proportion of true positive predictions among all positive calls; Recall quantifies the sensitivity in capturing actual pathological foliage; and Macro F1-Score computes the unweighted harmonic mean across all classes to guarantee equal penalty across rare and common diseases alike.")
    p_5_2_b3 = create_p(temp_doc, "(2) Expected Calibration Error (ECE): Quantifies the empirical gap between model confidence and actual diagnostic correctness by partitioning predictions into M = 15 equally spaced confidence bins. ECE computes the weighted average absolute difference between bin accuracy and bin confidence.")
    p_5_2_b4 = create_p(temp_doc, "(3) Negative Log-Likelihood (NLL) and Brier Score: NLL evaluates the quality of probabilistic outputs via cross-entropy loss, heavily penalizing overconfident incorrect predictions. The Brier score measures the mean squared difference between predicted class probability vectors and one-hot ground-truth encodings.")
    p_5_2_b5 = create_p(temp_doc, "(4) Normalized Shannon Entropy and Inference Latency: Predictive entropy quantifies the dispersion of the softmax distribution across all 14 classes, normalized by log₂(14). Inference latency measures the total wall-clock runtime across pre-validation, forward pass, calibration, and gating.")
    p_5_2_b6 = create_p(temp_doc, "Table 9.1 summarizes the per-class performance metrics (Precision, Recall, F1) achieved on the held-out test distribution of 350 genuine leaf photographs.")
    p_9_1_cap = create_caption(temp_doc, "Table 9.1. Per-Class Performance Metrics (Precision, Recall, F1) on 350 Held-Out Real Photographs")
    
    p_5_3_h2 = create_h2(temp_doc, "5.3 COMPARATIVE RESULTS")
    p_5_3_b1 = create_p(temp_doc, "To rigorously assess operational viability beyond idealized laboratory conditions, KrishiAI was subjected to a three-regime empirical diagnostic evaluation:")
    p_5_3_b2 = create_p(temp_doc, "(1) Regime 1: Controlled Laboratory Benchmark (PlantVillage): Evaluated on 350 genuine leaf photographs (25 per class across 14 classes, strictly isolated with zero duplicate data leakage). As detailed in Table 9.1, the model achieved 98.00% accuracy (343/350 correct) and 97.99% Macro F1. Only 7 images were misclassified across challenging early-stage foliar blights.")
    p_5_3_b3 = create_p(temp_doc, "(2) Regime 2: Unconstrained Field Benchmark (PlantDoc): Evaluated on 90 field photographs captured in natural outdoor environments featuring complex backgrounds, variable illumination, and multiple overlapping leaves. Under unconstrained 14-class prediction, accuracy dropped to 46.67% (42/90 correct, 44.52% Macro F1), reflecting severe background domain shift. When conditioned on the verified crop family, accuracy recovered to 66.67% (60/90), validating the need for multi-tier safeguards.")
    p_5_3_b4 = create_p(temp_doc, "(3) Regime 3: Smartphone Ambient Field Probe: Evaluated on 22 smartphone images captured under natural outdoor lighting. The model achieved 77.27% accuracy (17/22). Crucially, the probe exposed empirical confidence inversion: misclassified images exhibited a higher average uncalibrated confidence (90.76%) than correct predictions (89.67%), underscoring the vital necessity for temperature scaling and uncertainty gating.")
    p_9_2_cap = create_caption(temp_doc, "Table 9.2. Three-Regime Empirical Benchmark Comparison")
    
    p_5_3_b5 = create_p(temp_doc, "To correct overconfidence, post-hoc Platt temperature scaling was evaluated on the held-out validation distribution. Figure 9.1 displays the calibration reliability diagram. The learned temperature parameter T* = 0.9075 improved probability calibration, reducing validation ECE from 0.9821% to 0.9407%, NLL from 0.040062 to 0.037789, and Brier score from 0.020168 to 0.019578 while strictly preserving class ranking and 98.00% top-1 accuracy (Table 9.3).")
    p_9_1_fig_cap = create_caption(temp_doc, "Figure 9.1. Empirical Calibration Reliability Diagram (Optimal Temperature T* = 0.9075)")
    p_9_3_cap = create_caption(temp_doc, "Table 9.3. Validation Set Calibration Comparison")
    
    p_5_4_h2 = create_h2(temp_doc, "5.4 ANALYSIS AND INTERPRETATION OF RESULTS")
    p_5_4_b1 = create_p(temp_doc, "The comparative findings across the three evaluation regimes reveal that laboratory accuracy is an inadequate metric for operational agricultural deployment. The significant performance drop from 98.00% to 46.67% when transitioning from PlantVillage to PlantDoc demonstrates that standard convolutional backbones overfit to laboratory background cues rather than true botanical pathologies.")
    p_5_4_b2 = create_p(temp_doc, "More critically, the empirical confidence inversion identified in Regime 3 proves that uncalibrated deep neural networks fail silently and catastrophically: when presented with unconstrained field imagery, erroneous predictions are delivered with extreme overconfidence (mean 90.76%). In an automated agricultural setting, such unwarranted confidence would lead to lethal chemical misapplications.")
    p_5_4_b3 = create_p(temp_doc, "Dual uncertainty screening combining normalized entropy (H_norm > 0.72) and Maximum Softmax Probability (c_AI < 45.0%) successfully isolates ambiguous and out-of-distribution inputs (Table 9.4). Figure 9.2 illustrates the domain shift analytics across the three regimes, confirming that multi-tier gating effectively catches failure modes before erroneous agronomic advice can be dispensed.")
    p_9_4_cap = create_caption(temp_doc, "Table 9.4. Out-of-Distribution Gating Matrix")
    p_9_2_fig_cap = create_caption(temp_doc, "Figure 9.2. Three-Regime Domain Shift & Evaluation Analytics")
    
    p_5_5_h2 = create_h2(temp_doc, "5.5 DISCUSSION ON OUTCOMES")
    p_5_5_b1 = create_p(temp_doc, "The experimental outcomes demonstrate that KrishiAI's multi-layered architecture successfully mitigates the vulnerabilities of conventional agricultural computer vision. By decoupling input quality verification, vision inference, probability calibration, and agronomic advisory generation into discrete, auditable stages, the platform enforces clinical agronomic safety.")
    p_5_5_b2 = create_p(temp_doc, "The Crop Family Conflict Protocol provides an essential safeguard against cross-crop misclassification: by verifying that the user-selected crop matches the botanical family predicted by the vision core, the system immediately halts chemical recommendations upon detection of a mismatch, issuing a mandatory Chemical Hold alert. This mechanism protects smallholder investments from toxic chemical cross-applications.")
    p_5_5_b3 = create_p(temp_doc, "The automated PyTest regression suite executed 82 unit, integration, and security tests across all system modules with a 100% pass rate (Table 9.5), confirming total operational stability across the vision inference core, validation filters, calibration math, conflict auditor, AVI engine, and blockchain audit ledger.")
    p_9_5_cap = create_caption(temp_doc, "Table 9.5. Automated Software Test Suite Execution Summary")
    
    p_5_6_h2 = create_h2(temp_doc, "5.6 SUMMARY")
    p_5_6_b1 = create_p(temp_doc, "Chapter 9 presented an exhaustive empirical evaluation of the KrishiAI platform. The MobileNetV2 architecture achieved 98.00% accuracy and 97.99% Macro F1 on held-out controlled laboratory benchmarks across 14 classes. Three-regime evaluations exposed real-world domain shift (46.67% unconstrained accuracy) and empirical confidence inversion (90.76% error confidence), which were rigorously addressed and resolved through Platt temperature scaling (T* = 0.9075), dual uncertainty gating (entropy > 0.72, MSP < 45%), and automated crop conflict protocols. Supported by an 82-test automated regression suite with a 100% pass rate, KrishiAI proves that reliable precision agriculture demands multi-tier probabilistic calibration and clinical governance alongside deep learning accuracy.")
    
    # CONCLUSION AND FUTURE WORK
    p_conc_h1 = create_h1(temp_doc, "CONCLUSION AND FUTURE WORK")
    p_c1_h2 = create_h2(temp_doc, "SUMMARY OF CONTRIBUTIONS")
    p_c1_b1 = create_p(temp_doc, "This project successfully engineered, validated, and documented KrishiAI, an integrated precision agriculture system designed to overcome smallholder diagnostic latency and overconfident diagnostic failures. KrishiAI addresses the critical flaws of legacy agricultural AI tools through five core engineering contributions: (1) An edge-efficient MobileNetV2 architecture achieving 98.00% accuracy and 97.99% Macro F1 on held-out controlled laboratory benchmark images across 14 pathology and healthy classes; (2) An automated pre-inference validation gateway that rejects blurred (σ²_Laplacian < 0.00015) and non-plant (< 15% foliar) inputs; (3) Post-hoc temperature scaling (T* = 0.9075) and dual uncertainty gating (entropy > 0.72, MSP < 45%) to correct overconfidence; (4) An intelligent crop conflict auditing protocol that prevents silent logit slicing and catastrophic off-target pesticide applications; and (5) A transparent Agronomic Vulnerability Index (AVI, 0–100) integrated with a local SHA-256 hash-chained blockchain audit ledger with Proof-of-Work nonces.")
    
    p_c2_h2 = create_h2(temp_doc, "KEY FINDINGS")
    p_c2_b1 = create_p(temp_doc, "Crucially, our three-regime empirical evaluation revealed that unconstrained field accuracy drops to 46.67% on PlantDoc and exposed an empirical confidence inversion on smartphone field captures (misclassified confidence of 90.76% exceeding correct confidence of 89.67%). These rigorous findings demonstrate that high laboratory benchmark accuracy alone is insufficient for field deployment, validating the indispensable necessity of KrishiAI's multi-tier uncertainty gating, pre-inference validation, and cryptographic auditability.")
    p_c2_b2 = create_p(temp_doc, "The quantitative evaluation demonstrated: (1) 98.00% overall accuracy and 97.99% Macro F1 across 14 pathology and healthy classes on 350 held-out laboratory photographs; (2) Recovery of field accuracy from 46.67% to 66.67% under crop conditioning; (3) Validation ECE reduction from 0.9821% to 0.9407% via temperature scaling (T* = 0.9075) with zero change to class ranking; (4) 100% pass rate across 82 automated software tests; and (5) Fast inference latency under 650 ms on edge computing hardware.")
    
    p_c3_h2 = create_h2(temp_doc, "LIMITATIONS OF THE STUDY")
    p_c3_b1 = create_p(temp_doc, "While KrishiAI establishes a robust framework for reliable digital agriculture, several operational boundaries remain: (1) The current model is bounded to 14 target pathology and healthy classes across five staple crops (Corn, Grape, Pepper, Potato, Tomato), excluding other regional grains and legumes; (2) The pre-inference Laplacian blur gate can be sensitive to extreme low-light camera noise, occasionally rejecting salvageable images; (3) The Agronomic Vulnerability Index relies on heuristic FAO/ICAR weighting rather than real-time in-situ soil nitrogen/phosphorus telemetry; and (4) The local Proof-of-Work ledger, while tamper-evident, operates on an edge node and requires periodic synchronization with regional agricultural cloud servers.")
    
    p_c4_h2 = create_h2(temp_doc, "SUGGESTIONS FOR FUTURE RESEARCH")
    p_c4_b1 = create_p(temp_doc, "Future work will focus on: (1) Expanding model capacity to 40+ crop pathology categories using multi-task vision transformers; (2) Integrating edge-compatible multi-spectral foliar imaging; (3) Incorporating local IoT soil moisture and canopy microclimate sensors into the AVI calculation engine; (4) Deploying decentralized federated learning to allow regional agricultural extension centers to collaboratively fine-tune models on local pathogen strains without centralizing raw farmer images; and (5) Incorporating vernacular voice-based conversational AI assistants in regional Indian languages (Kannada, Hindi, Telugu) to democratize accessibility for illiterate smallholders.")
    
    p_c5_h2 = create_h2(temp_doc, "SUMMARY")
    p_c5_b1 = create_p(temp_doc, "In conclusion, KrishiAI delivers a clinically governed, academically grounded, and production-tested precision agriculture platform. By bridging the fundamental divide between laboratory deep learning and real-world agricultural conditions, the platform equips smallholder farmers with rapid, reliable, and auditable diagnostic guidance, safeguarding crop yields and advancing United Nations Sustainable Development Goals 2, 9, 12, and 13.")
    
    # Format the copied tables
    format_table(docx.table.Table(tbl_8_1, doc))
    format_table(docx.table.Table(tbl_9_1, doc))
    format_table(docx.table.Table(tbl_9_2, doc))
    format_table(docx.table.Table(tbl_9_3, doc))
    format_table(docx.table.Table(tbl_9_4, doc))
    format_table(docx.table.Table(tbl_9_5, doc))
    
    # Ensure drawing paragraphs are centered
    p_draw_9_1 = docx.text.paragraph.Paragraph(draw_9_1, doc)
    p_draw_9_1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_draw_9_1.paragraph_format.space_before = Pt(6)
    p_draw_9_1.paragraph_format.space_after = Pt(6)
    
    p_draw_9_2 = docx.text.paragraph.Paragraph(draw_9_2, doc)
    p_draw_9_2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_draw_9_2.paragraph_format.space_before = Pt(6)
    p_draw_9_2.paragraph_format.space_after = Pt(6)

    # Now construct the sequence of replacement elements
    replacement_elements = [
        # Chapter 8
        p_ch8_h1._p,
        p_8_1_h2._p,
        p_8_1_body._p,
        p_8_2_h2._p,
        p_8_2_body._p,
        p_8_2_cap._p,
        tbl_8_1,
        p_8_3_h2._p,
        p_8_3_body._p,
        
        # Chapter 9
        p_ch9_h1._p,
        p_5_1_h2._p,
        p_5_1_b1._p,
        p_5_1_b2._p,
        p_5_2_h2._p,
        p_5_2_b1._p,
        p_5_2_b2._p,
        p_5_2_b3._p,
        p_5_2_b4._p,
        p_5_2_b5._p,
        p_5_2_b6._p,
        p_9_1_cap._p,
        tbl_9_1,
        p_5_3_h2._p,
        p_5_3_b1._p,
        p_5_3_b2._p,
        p_5_3_b3._p,
        p_5_3_b4._p,
        p_9_2_cap._p,
        tbl_9_2,
        p_5_3_b5._p,
        draw_9_1,
        p_9_1_fig_cap._p,
        p_9_3_cap._p,
        tbl_9_3,
        p_5_4_h2._p,
        p_5_4_b1._p,
        p_5_4_b2._p,
        p_5_4_b3._p,
        p_9_4_cap._p,
        tbl_9_4,
        draw_9_2,
        p_9_2_fig_cap._p,
        p_5_5_h2._p,
        p_5_5_b1._p,
        p_5_5_b2._p,
        p_5_5_b3._p,
        p_9_5_cap._p,
        tbl_9_5,
        p_5_6_h2._p,
        p_5_6_b1._p,
        
        # Conclusion and Future Work
        p_conc_h1._p,
        p_c1_h2._p,
        p_c1_b1._p,
        p_c2_h2._p,
        p_c2_b1._p,
        p_c2_b2._p,
        p_c3_h2._p,
        p_c3_b1._p,
        p_c4_h2._p,
        p_c4_b1._p,
        p_c5_h2._p,
        p_c5_b1._p
    ]

    # Replace body[138:178] with replacement_elements
    # First, delete existing elements 138 to 177 from body
    # We delete body[138] 40 times (since 178 - 138 = 40)
    ref_element = body[178] # This is REFERENCES
    for _ in range(40):
        el_to_remove = body[138]
        body.remove(el_to_remove)
    
    # Now insert replacement elements right before ref_element
    for repl in replacement_elements:
        body.insert(body.index(ref_element), repl)
        
    doc.save(dst_path)
    print(f"Successfully generated {dst_path}")

if __name__ == '__main__':
    main()
