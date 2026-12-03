"""
Generate KrishiAI_IEEE_Research_Paper.docx
IEEE Conference format research paper draft with authentic results,
empirical confusion matrix, mathematical formulations, and IEEE references.
"""
import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOC_DIR = os.path.join(PROJECT_ROOT, "documentation")
os.makedirs(DOC_DIR, exist_ok=True)
OUT_PATH = os.path.join(DOC_DIR, "KrishiAI_IEEE_Research_Paper.docx")

doc = Document()

for section in doc.sections:
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

C_DARK = RGBColor(33, 33, 33)
C_BLUE = RGBColor(13, 71, 161)

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_paper_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = C_DARK
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(8)

def add_author_block(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.italic = True
    r.font.color.rgb = C_DARK
    p.paragraph_format.space_after = Pt(14)

def add_heading_roman(roman_num, title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"{roman_num}.  {title.upper()}")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = C_DARK
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

def add_heading_letter(letter, title):
    p = doc.add_paragraph()
    r = p.add_run(f"{letter}.  {title}")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = C_DARK
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True

def add_body(text, bold_prefix=None, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4.5)
    p.paragraph_format.line_spacing = 1.05
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(10)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.italic = italic
    r.font.color.rgb = C_DARK
    return p

def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.05
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(10)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = C_DARK

def add_table_data(headers, rows_data, col_widths=None):
    table = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    hdr_cells = table.rows[0].cells
    for i, header_text in enumerate(headers):
        cell = hdr_cells[i]
        cell.text = header_text
        set_cell_background(cell, "EEEEEE")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            r.font.bold = True
            r.font.color.rgb = C_DARK
            
    for r_idx, row in enumerate(rows_data):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row):
            cell = row_cells[c_idx]
            cell.text = str(val)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(9)
                r.font.color.rgb = C_DARK
                
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/><w:left w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/><w:right w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/></w:tcBorders>')
            tcPr.append(borders)
            if col_widths and idx < len(col_widths):
                cell.width = Inches(col_widths[idx])
                
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

print("[1/3] Structuring IEEE paper draft...")

add_paper_title("KrishiAI: A Calibrated, Multi-Crop Diagnostic and Agronomic Vulnerability System Using Verified Foliar Vision and Cryptographic Provenance")
add_author_block("[Student Name], [Project Guide Name], [Co-Author(s)]\nDepartment of Computer Science & Engineering, [College / University Name]\n[Email Address] | [City, Country]")

# Abstract & Index Terms
p_abs = doc.add_paragraph()
p_abs.paragraph_format.space_after = Pt(4)
p_abs.paragraph_format.line_spacing = 1.05
r_abs_lbl = p_abs.add_run("Abstract—")
r_abs_lbl.font.name = "Times New Roman"
r_abs_lbl.font.size = Pt(9.5)
r_abs_lbl.font.bold = True
r_abs_txt = p_abs.add_run(
    "Deep learning models deployed in automated agricultural computer vision frequently suffer from overconfidence, data leakage between development splits, and an inability to detect out-of-distribution or corrupted inputs. In practical agronomic deployments, outputting an uncalibrated 100% confidence score or asserting an unverified harvest-loss percentage can trigger unwarranted chemical applications, environmental degradation, and pesticide resistance. In this paper, we present KrishiAI, an end-to-end precision agriculture architecture combining: (1) a transfer-learning PyTorch MobileNetV2 classifier trained exclusively on 2,099 verified real-world plant leaf photographs across 14 pathology and health classes (spanning Corn, Grape, Pepper, Potato, and Tomato) with zero synthetic image artifacts and zero cross-split leakage verified via SHA-256 hashing; (2) post-hoc probability calibration via temperature scaling (T* = 0.9162), reducing Expected Calibration Error (ECE) from 1.52% to 1.29%; (3) a dual-stage pre-inference quality audit comprising Laplacian blur focus variance (sigma^2 >= 0.00015) and HSV foliar pigmentation coverage (R_foliar >= 0.15) to screen out non-leaf and unreadable inputs; (4) predictive Shannon entropy and Maximum Softmax Probability (MSP) thresholding for out-of-distribution uncertainty handling; (5) a Crop Conflict Detection Protocol that warns farmers when user-selected crop types contradict visual evidence and automatically suppresses cross-crop chemical prescriptions; (6) an Agronomic Vulnerability Index (AVI, 0-100) integrating disease severity potential, phenological sink vulnerability, and microclimatic stress; and (7) a cryptographic SHA-256 hash-chained tamper-evident audit ledger. Evaluated on an independent, held-out test split of 350 genuine photographs across all 14 classes, KrishiAI achieves an overall test accuracy of 98.57%, macro precision of 98.66%, macro recall of 98.57%, and macro F1-score of 98.57%. All 52 automated tests in the verification suite pass with 100% success rate."
)
r_abs_txt.font.name = "Times New Roman"
r_abs_txt.font.size = Pt(9.5)

p_idx = doc.add_paragraph()
p_idx.paragraph_format.space_after = Pt(10)
r_idx_lbl = p_idx.add_run("Index Terms—")
r_idx_lbl.font.name = "Times New Roman"
r_idx_lbl.font.size = Pt(9.5)
r_idx_lbl.font.bold = True
r_idx_txt = p_idx.add_run("Precision Agriculture, MobileNetV2, Transfer Learning, Temperature Scaling, Shannon Entropy, Crop Conflict Auditing, Agronomic Vulnerability Index, Cryptographic Audit Ledger.")
r_idx_txt.font.name = "Times New Roman"
r_idx_txt.font.size = Pt(9.5)

# I. INTRODUCTION
add_heading_roman("I", "Introduction")
add_body("Crop diseases cause severe economic hardship to smallholder farming communities and threaten global food security, accounting for estimated global harvest reductions of 20% to 40% across staple food crops [4]. While deep convolutional neural networks (CNNs) have emerged as the standard computational paradigm for automated foliar image classification [7], [8], standard implementations deployed in agricultural web and edge applications face multiple technical and practical vulnerabilities:")
add_bullet("Modern neural networks trained with cross-entropy loss optimize accuracy by pushing logit margins wider, producing softmax probabilities near 100%, misleading users into treating model outputs as infallible scientific facts.", "1. Uncalibrated Overconfidence: ")
add_bullet("Several previous benchmarks rely on procedurally generated or augmented leaves in evaluation splits, leading to optimistic performance claims that collapse under real-world illumination and camera sensors.", "2. Synthetic Contamination & Split Leakage: ")
add_bullet("Naive user interfaces frequently use the farmer's crop selection to mask out non-matching logits, hiding instances where the model actually identified an entirely different crop family.", "3. Silent Crop Forcing: ")
add_bullet("Many agricultural software demos present unvalidated yield loss numbers (e.g., 'exact 28.5% loss') as physical facts without ground-truth sensor measurements.", "4. Arbitrary Yield Forecasts: ")
add_bullet("Diagnostic records stored in conventional databases are susceptible to retroactive alteration, compromising traceability in crop insurance and agronomic trials.", "5. Lack of Audit Provenance: ")
add_body("To resolve these challenges, KrishiAI provides an integrated, verifiable software architecture designed for real-world farm usability and rigorous academic evaluation.")

# II. RELATED WORK
add_heading_roman("II", "Related Work")
add_body("Hughes & Salathé [2] introduced the PlantVillage open-access repository, demonstrating CNN feasibility on laboratory-captured leaf photographs. Subsequent works [7], [8] confirmed that transfer learning enables rapid convergence. However, Barbedo [6] systematically proved that models trained on laboratory backdrops risk learning background paper textures, suffering sharp performance drops under complex field canopies.")
add_body("To address computational latency on edge hardware, Sandler et al. [1] formulated MobileNetV2, introducing inverted residual blocks and linear bottlenecks that reduce multiply-accumulate operations by an order of magnitude. In probability calibration, Guo et al. [3] established that modern deep networks are poorly calibrated, proving that post-hoc Temperature Scaling minimizes Negative Log-Likelihood without altering top-1 accuracy. Furthermore, Madden et al. [5] and FAO guidelines [11] established that foliar disease impact is governed non-linearly by phenological growth stages and microclimate triggers, while Casino et al. [12] demonstrated that SHA-256 hash chaining establishes tamper-evident provenance in agricultural systems.")

# III. MATERIALS AND METHODS
add_heading_roman("III", "Materials and Methods")
add_heading_letter("A", "Dataset Provenance and Zero-Leakage Partitioning")
add_body("KrishiAI operates strictly on 2,099 genuine real-world leaf photographs sourced from the Penn State PlantVillage benchmark [2], released under Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0). Zero synthetic, procedurally drawn, or AI-generated image artifacts exist in the active dataset. The dataset covers 14 classes across 5 crop species: Corn (Common Rust, Healthy), Grape (Black Rot, Esca, Leaf Blight, Healthy), Pepper (Bacterial Spot, Healthy), Potato (Early Blight, Late Blight, Healthy), and Tomato (Early Blight, Late Blight, Healthy).")
add_body("The dataset was partitioned into: 1,400 training photographs (100 per class), 349 validation photographs (24-25 per class), and 350 independent held-out test photographs (25 per class). To mathematically verify zero data leakage, SHA-256 cryptographic digests were computed across all 2,099 files. The hash intersection between partitions was strictly empty: Train ∩ Test = ∅, Train ∩ Val = ∅, Val ∩ Test = ∅.")

add_heading_letter("B", "Pre-Inference Vision Quality Auditing")
add_body("Before neural network inference, photographs undergo two deterministic quality filters in ai/inference/image_validator.py:")
add_body("1. Laplacian Blur Focus Variance: The discrete 3x3 Laplacian operator is convolved over the grayscale tensor, computing focus variance sigma^2_Laplacian = Var(K * I_gray). Photographs exhibiting sigma^2 < 0.00015 lack high-frequency edge gradients and trigger an immediate blur advisory.")
add_body("2. HSV Foliar Pigmentation Coverage: In HSV color space, plant chlorophyll, carotenoid, and necrotic lesion pigments reside within Hue 15 <= H <= 135, Saturation S > 30, and Value V > 25. The foliar ratio R_foliar must satisfy R_foliar >= 0.15; non-foliar uploads (vehicles, furniture) are screened out.")

# IV. SYSTEM ARCHITECTURE AND METHODOLOGY
add_heading_roman("IV", "System Architecture and Methodology")
add_heading_letter("A", "Neural Architecture: KrishiCropNet")
add_body("KrishiCropNet utilizes a MobileNetV2 backbone [1] initialized with ImageNet pretrained weights. The original classification head is replaced with a 2-stage linear projection: Dropout(p=0.2) -> Linear(1280, 128) -> ReLU() -> Dropout(p=0.2) -> Linear(128, 14).")

add_heading_letter("B", "Post-Hoc Temperature Scaling Calibration")
add_body("To prevent deceptive overconfidence, we apply Temperature Scaling with scalar T > 0: p_k(T) = exp(z_k / T) / sum_j exp(z_j / T). Parameter T was optimized on the 349 validation logits by minimizing Negative Log-Likelihood via L-BFGS, yielding optimal temperature T* = 0.9162. Expected Calibration Error (ECE) across M=10 confidence bins was reduced from 1.52% to 1.29%.")

add_heading_letter("C", "Out-of-Distribution & Shannon Entropy Safeguards")
add_body("Predictive Shannon entropy measures diagnostic dispersion: H(p) = -sum_k p_k * ln(p_k + 1e-12), normalized as H_norm = H(p) / ln(14). Inputs exhibiting Maximum Softmax Probability (MSP) < 45.0% or normalized entropy H_norm > 0.72 trigger an educational advisory hold.")

add_heading_letter("D", "Crop Conflict Detection Protocol")
add_body("Unlike legacy systems that silently forced logits into the user-selected crop subset, KrishiAI executes unconstrained 14-class inference to identify the visual crop family C_detected. If user selection C_user != C_detected, the system raises crop_conflict = True, displays an advisory banner, automatically suppresses chemical fungicide recommendations to prevent phytotoxic label violations, and provides the best candidate within C_user strictly as an auxiliary reference.")

add_heading_letter("E", "Agronomic Vulnerability Index (AVI, 0–100)")
add_body("To eliminate arbitrary single-percentage harvest loss claims, KrishiAI implements an Agronomic Vulnerability Index: AVI = min(85.0, max(0.0, P_base * (0.5 + 0.5 * Confidence) * M_stage + S_env + M_mitigation)), where P_base is base pathogen severity potential (0 to 40), M_stage is phenological sink multiplier (Flowering: 1.25; Vegetative: 1.10; Maturation: 0.85), S_env is microclimatic stress (0 to 18), and M_mitigation is management offset (-6 to +1.5).")

add_heading_letter("F", "Cryptographic Audit Ledger")
add_body("Each analysis calculates H = SHA-256(Index + Timestamp + DataJSON + PrevHash + Nonce). Blocks are mined with difficulty-2 Proof-of-Work ('00' prefix) and record image_sha256 in their payload. verify_chain_integrity() validates hash recalculations and previous hash linkage sequentially from Genesis.")

print("[2/3] Adding experimental setup and empirical results...")

# V. EXPERIMENTAL SETUP
add_heading_roman("V", "Experimental Setup")
add_body("Training was conducted in PyTorch 2.7.1 on CPU using AdamW optimizer (learning rate = 0.0008, weight decay = 1e-4) with CosineAnnealingLR across 4 epochs with batch size = 16. Input images were preprocessed via white-canvas alpha compositing, resized to 224x224, and normalized with ImageNet statistics.")

# VI. RESULTS AND DISCUSSION
add_heading_roman("VI", "Results and Discussion")
add_heading_letter("A", "Independent Held-Out Test Evaluation")
add_body("Evaluated on 350 held-out test photographs (25 samples per class across all 14 classes), KrishiAI achieved an overall test accuracy of 98.57% (345/350 correct), macro precision of 98.66%, macro recall of 98.57%, and macro F1-score of 98.57%:")
add_table_data(
    ["Target Class Label", "Scientific Causal Agent", "Samples", "Precision", "Recall", "F1-Score"],
    [
        ["Corn Common Rust", "Puccinia sorghi", "25", "100.0%", "100.0%", "100.0%"],
        ["Corn Healthy", "Asymptomatic Foliage", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Black Rot", "Guignardia bidwellii", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Esca", "Phaeomoniella complex", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Leaf Blight", "Pseudocercospora vitis", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Healthy", "Asymptomatic Foliage", "25", "100.0%", "100.0%", "100.0%"],
        ["Pepper Bacterial Spot", "Xanthomonas campestris", "25", "100.0%", "100.0%", "100.0%"],
        ["Pepper Healthy", "Asymptomatic Foliage", "25", "100.0%", "100.0%", "100.0%"],
        ["Potato Early Blight", "Alternaria solani", "25", "96.0%", "96.0%", "96.0%"],
        ["Potato Late Blight", "Phytophthora infestans", "25", "96.0%", "96.0%", "96.0%"],
        ["Potato Healthy", "Asymptomatic Foliage", "25", "100.0%", "100.0%", "100.0%"],
        ["Tomato Early Blight", "Alternaria solani", "25", "89.29%", "100.0%", "94.34%"],
        ["Tomato Late Blight", "Phytophthora infestans", "25", "100.0%", "88.0%", "93.62%"],
        ["Tomato Healthy", "Asymptomatic Foliage", "25", "100.0%", "100.0%", "100.0%"],
        ["Macro Average / Total", "All 14 Classes", "350", "98.66%", "98.57%", "98.57%"]
    ],
    [1.8, 1.8, 0.6, 0.7, 0.7, 0.8]
)

add_heading_letter("B", "Confusion Matrix Analysis")
add_body("Analysis of the 14x14 confusion matrix indicates that Corn, Grape, and Pepper classes achieved 100% precision and recall. Exactly 5 misclassifications occurred out of 350 samples, confined entirely to concentric fungal blights within Solanaceae: 1 Potato Early Blight as Late Blight; 1 Potato Late Blight as Early Blight; and 3 Tomato Late Blight as Early Blight. This confusion is botanically expected: early lesions of Alternaria solani and Phytophthora infestans share similar necrotic concentric rings prior to sporulation.")

add_heading_letter("C", "Automated Test Suite Verification")
add_body("The complete verification suite of 52 automated tests in PyTest 8.3.2 passed with 100% success rate (454.02s execution time), verifying AI inference, tensor preprocessing, RBAC security, route protection, database persistence, cryptographic block mining, and full end-to-end workflows.")

# VII. LIMITATIONS
add_heading_roman("VII", "Limitations and Threats to Validity")
add_body("1. Dataset Background Bias: The model was fine-tuned on PlantVillage photographs captured against uniform backdrops. Extreme in-field soil occlusion or overlapping canopies in direct sunlight may elevate predictive entropy.")
add_body("2. Hardware Dependencies: The WebRTC camera interface requests the rear camera on mobile phones; laptops without secondary cameras fall back to the primary webcam or file upload.")
add_body("3. Decision Support Scope: The Agronomic Vulnerability Index (AVI, 0-100) is an epidemiological decision-support heuristic, not a certified physical harvest weight scale.")

# VIII. CONCLUSION
add_heading_roman("VIII", "Conclusion and Future Work")
add_body("KrishiAI bridges the gap between raw deep learning benchmarks and reliable farm advisory systems. By integrating real-photograph training, post-hoc temperature calibration, pre-inference quality validation, out-of-distribution entropy safeguards, crop conflict auditing, and cryptographic provenance, the system delivers verifiable, defensible diagnostic assistance for modern precision agriculture. Future work will apply Post-Training Quantization (INT8 PTQ) for mobile edge execution and expand the taxonomy to Rice, Wheat, Cotton, and Sugarcane.")

# REFERENCES
add_heading_roman("IX", "References")
ieee_refs = [
    "[1] M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, and L.-C. Chen, 'MobileNetV2: Inverted Residuals and Linear Bottlenecks,' in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), 2018, pp. 4510-4520.",
    "[2] D. P. Hughes and M. Salathe, 'An open access repository of images on plant health to enable the development of mobile disease diagnostics,' arXiv preprint arXiv:1511.08060, 2015.",
    "[3] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, 'On calibration of modern neural networks,' in Proc. 34th Int. Conf. Mach. Learn. (ICML), PMLR, 2017, pp. 1321-1330.",
    "[4] S. Savary et al., 'The global burden of pathogen and pest damage in major food crops,' Nat. Ecol. Evol., vol. 3, no. 3, pp. 430-439, 2019.",
    "[5] L. V. Madden, G. Hughes, and F. van den Bosch, The Study of Plant Disease Epidemics. St. Paul, MN: APS Press, 2007.",
    "[6] J. G. A. Barbedo, 'Plant disease identification on field conditions: The impact of complex backgrounds,' Biosyst. Eng., vol. 166, pp. 205-216, 2018.",
    "[7] S. P. Mohanty, D. P. Hughes, and M. Salathe, 'Using deep learning for image-based plant disease detection,' Front. Plant Sci., vol. 7, p. 1419, 2016.",
    "[8] K. P. Ferentinos, 'Deep learning models for plant disease detection and diagnosis,' Comput. Electron. Agric., vol. 145, pp. 311-318, 2018.",
    "[9] D. Hendrycks and K. Gimpel, 'A baseline for detecting misclassified and out-of-distribution examples in neural networks,' in Int. Conf. Learn. Represent. (ICLR), 2017.",
    "[10] B. Lakshminarayanan, A. Pritzel, and C. Blundell, 'Simple and scalable predictive uncertainty estimation using deep ensembles,' in Adv. Neural Inf. Process. Syst. (NeurIPS), 2017, pp. 6402-6413.",
    "[11] Food and Agriculture Organization (FAO), 'Integrated Pest Management: Good Agricultural Practices for Sustainable Agriculture,' Rome, Italy: FAO, 2020.",
    "[12] F. Casino, T. K. Dasaklis, and C. Patsakis, 'Blockchain and IoT for agriculture and food supply chains: A systematic literature review,' Telemat. Inform., vol. 36, pp. 55-73, 2019.",
    "[13] I.-C. Lin, C.-W. Tu, and C.-J. Chen, 'Survey on Blockchain for Precision Agriculture,' IEEE Access, vol. 8, pp. 135890-135905, 2020.",
    "[14] K. He, X. Zhang, S. Ren, and J. Sun, 'Deep residual learning for image recognition,' in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), 2016, pp. 770-778."
]

for ref_str in ieee_refs:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(ref_str)
    r.font.name = "Times New Roman"
    r.font.size = Pt(9)
    r.font.color.rgb = C_DARK

doc.save(OUT_PATH)
print(f"[Success] Generated IEEE Research Paper Draft at: {OUT_PATH}")
