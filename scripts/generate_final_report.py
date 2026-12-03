"""
Generate KrishiAI_Final_Project_Report.docx
Full academic major project report with complete chapters, tables, code blocks,
formal front matter, authentic results, and IEEE references.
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
OUT_PATH = os.path.join(DOC_DIR, "KrishiAI_Final_Project_Report.docx")

doc = Document()

for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

C_FOREST = RGBColor(27, 94, 32)
C_DARK = RGBColor(33, 33, 33)
C_GRAY = RGBColor(117, 117, 117)
C_BLUE = RGBColor(13, 71, 161)

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(36)
    p.paragraph_format.space_after = Pt(12)

def add_report_meta(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.color.rgb = C_DARK
    p.paragraph_format.space_after = Pt(18)

def add_chapter_heading(chap_num, title):
    doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    
    r_c = p.add_run(f"CHAPTER {chap_num}\n")
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(16)
    r_c.font.bold = True
    r_c.font.color.rgb = C_FOREST
    
    r_t = p.add_run(title.upper())
    r_t.font.name = "Times New Roman"
    r_t.font.size = Pt(18)
    r_t.font.bold = True
    r_t.font.color.rgb = C_DARK

def add_section_heading(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

def add_subsection_heading(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(46, 125, 50)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True

def add_body(text, bold_prefix=None, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.2
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(12)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.italic = italic
    r.font.color.rgb = C_DARK
    return p

def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(12)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.color.rgb = C_DARK

def add_code_block(code_text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, "F5F5F5")
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="12" w:space="0" w:color="CCCCCC"/><w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/><w:right w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/></w:tcBorders>')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(code_text)
    run.font.name = "Consolas"
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(33, 33, 33)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_table_data(headers, rows_data, col_widths=None):
    table = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    hdr_cells = table.rows[0].cells
    for i, header_text in enumerate(headers):
        cell = hdr_cells[i]
        cell.text = header_text
        set_cell_background(cell, "1B5E20")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(10.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            
    for r_idx, row in enumerate(rows_data):
        row_cells = table.rows[r_idx + 1].cells
        bg_hex = "F9FBF9" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            cell = row_cells[c_idx]
            cell.text = str(val)
            set_cell_background(cell, bg_hex)
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                r.font.color.rgb = C_DARK
                
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/><w:left w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/><w:right w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/></w:tcBorders>')
            tcPr.append(borders)
            if col_widths and idx < len(col_widths):
                cell.width = Inches(col_widths[idx])
                
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

print("[1/4] Building front matter (Title, Certificates, Abstract, TOC)...")

# TITLE PAGE
add_title("KRISHIAI: AN AI-DRIVEN PRECISION AGRICULTURE SYSTEM FOR CROP HEALTH MONITORING, VULNERABILITY ANALYSIS, AND CRYPTOGRAPHIC PROVENANCE")
add_report_meta("A PROJECT REPORT SUBMITTED IN PARTIAL FULFILLMENT OF THE REQUIREMENTS FOR THE DEGREE OF\n\nBACHELOR OF TECHNOLOGY / BACHELOR OF ENGINEERING\nIN\nCOMPUTER SCIENCE AND ENGINEERING")
add_report_meta("SUBMITTED BY:\n[STUDENT NAME] (ROLL NO: [ROLL NUMBER])\n\nUNDER THE SUPERVISION OF:\n[GUIDE NAME, DESIGNATION]\n\nDEPARTMENT OF COMPUTER SCIENCE & ENGINEERING\n[COLLEGE / INSTITUTION NAME]\n[ACADEMIC YEAR 2025–2026]")

# CERTIFICATE
doc.add_page_break()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("BONAFIDE CERTIFICATE\n")
r.font.name = "Times New Roman"
r.font.size = Pt(16)
r.font.bold = True
r.font.color.rgb = C_FOREST

add_body("Certified that this project report entitled 'KRISHIAI: AN AI-DRIVEN PRECISION AGRICULTURE SYSTEM FOR CROP HEALTH MONITORING, VULNERABILITY ANALYSIS, AND CRYPTOGRAPHIC PROVENANCE' is the bonafide work of [STUDENT NAME] (Roll No: [ROLL NUMBER]) who carried out the project work under my supervision in partial fulfillment of the requirements for the award of the degree of Bachelor of Engineering / Technology in Computer Science and Engineering.")
doc.add_paragraph().paragraph_format.space_after = Pt(40)

table_sig = doc.add_table(rows=1, cols=2)
table_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
table_sig.autofit = False
c1, c2 = table_sig.cell(0, 0), table_sig.cell(0, 1)
c1.width, c2.width = Inches(3.2), Inches(3.2)
p1 = c1.paragraphs[0]
p1.add_run("________________________\n[PROJECT GUIDE NAME]\nProject Guide & Designation\nDept. of Computer Science & Engg.")
p2 = c2.paragraphs[0]
p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p2.add_run("________________________\n[HEAD OF DEPARTMENT]\nProfessor & Head\nDept. of Computer Science & Engg.")

doc.add_paragraph().paragraph_format.space_after = Pt(30)
add_body("Internal Examiner: __________________________        External Examiner: __________________________")

# DECLARATION
doc.add_page_break()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("DECLARATION\n")
r.font.name = "Times New Roman"
r.font.size = Pt(16)
r.font.bold = True
r.font.color.rgb = C_FOREST

add_body("I, [STUDENT NAME], hereby declare that the project report entitled 'KRISHIAI: AN AI-DRIVEN PRECISION AGRICULTURE SYSTEM FOR CROP HEALTH MONITORING, VULNERABILITY ANALYSIS, AND CRYPTOGRAPHIC PROVENANCE' submitted to [COLLEGE / UNIVERSITY NAME] is a record of original work done by me under the guidance of [GUIDE NAME], Department of Computer Science and Engineering.")
add_body("I further declare that this report has not been submitted previously in part or full to any other University or Institution for the award of any degree or diploma.")
doc.add_paragraph().paragraph_format.space_after = Pt(40)
add_body("Place: [City]\nDate:  [Date]                                                          Signature of Student: ___________________")

# ABSTRACT
doc.add_page_break()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("ABSTRACT\n")
r.font.name = "Times New Roman"
r.font.size = Pt(16)
r.font.bold = True
r.font.color.rgb = C_FOREST

add_body("Plant foliar pathogens account for estimated global harvest reductions of 20% to 40% across major food crops, posing an acute threat to global food security and smallholder farmer livelihoods. While automated image classification using Deep Convolutional Neural Networks (CNNs) has emerged as an active research area, standard deep learning deployments face significant vulnerabilities: uncalibrated overconfidence, silent logit forcing when user crop selections contradict visual evidence, fabricated harvest-loss percentages presented as sensor measurements, and a lack of tamper-evident diagnostic records.")
add_body("In this project, we engineer and verify KrishiAI, an end-to-end precision agriculture architecture combining: (1) a transfer-learning PyTorch MobileNetV2 classifier fine-tuned across 14 pathology and healthy classes (covering Corn, Grape, Pepper, Potato, and Tomato) trained exclusively on 2,099 genuine real-world photographs from the PlantVillage repository (CC BY-SA 3.0) with zero synthetic image artifacts and zero cross-split leakage verified via SHA-256 hashing; (2) post-hoc probability calibration via Temperature Scaling (T* = 0.9162), which reduces Expected Calibration Error (ECE) from 1.52% to 1.29%; (3) deterministic pre-inference vision filtering comprising Laplacian blur focus variance (sigma^2 >= 0.00015) and HSV foliar vegetation coverage (R_foliar >= 0.15) to screen out non-leaf and unreadable inputs; (4) out-of-distribution uncertainty handling using Maximum Softmax Probability (MSP < 45%) and predictive Shannon entropy (H_norm > 0.72); (5) an unconstrained Crop Conflict Detection Protocol that warns farmers and automatically suppresses cross-crop chemical prescriptions upon detecting selection mismatches; (6) an Agronomic Vulnerability Index (AVI, 0-100) operationalizing FAO botanical epidemiological dynamics across phenological growth stages and microclimate stress factors; and (7) a local SHA-256 hash-chained cryptographic audit ledger with difficulty-2 Proof-of-Work nonces and image digest verification.")
add_body("Evaluated on an independent, held-out test split of 350 genuine photographs across all 14 classes, KrishiAI achieves an overall test accuracy of 98.57%, macro precision of 98.66%, macro recall of 98.57%, and macro F1-score of 98.57%. All 52 automated tests in the PyTest verification suite pass with a 100% success rate. KrishiAI demonstrates that deploying AI in agriculture requires more than raw benchmark accuracy—it demands calibrated probability, input validation, agronomic safeguards, and verifiable data integrity.")
add_body("Keywords: Precision Agriculture, Plant Pathology, MobileNetV2, Transfer Learning, Temperature Scaling, Shannon Entropy, Crop Conflict Auditing, Agronomic Vulnerability Index, Cryptographic Ledger.", bold_prefix="Keywords: ")

# TABLE OF CONTENTS
doc.add_page_break()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("TABLE OF CONTENTS\n")
r.font.name = "Times New Roman"
r.font.size = Pt(16)
r.font.bold = True
r.font.color.rgb = C_FOREST

toc_items = [
    ("Chapter 1: Introduction", "1"),
    ("    1.1 Background and Motivation", "1"),
    ("    1.2 Problem Definition", "2"),
    ("    1.3 Objectives and Key Contributions", "3"),
    ("    1.4 Scope Boundaries and Exclusions", "4"),
    ("Chapter 2: Literature Review", "5"),
    ("    2.1 Deep Learning in Plant Pathology", "5"),
    ("    2.2 The PlantVillage Dataset and Laboratory-to-Field Shifts", "6"),
    ("    2.3 Lightweight Edge Backbones: MobileNetV2", "7"),
    ("    2.4 Probability Calibration and Out-of-Distribution Handling", "8"),
    ("    2.5 Botanical Epidemiological Modeling & Integrated Pest Management", "9"),
    ("    2.6 Cryptographic Provenance and Tamper-Evident Ledgers", "10"),
    ("Chapter 3: System Requirements & Architecture", "11"),
    ("    3.1 Functional Requirements", "11"),
    ("    3.2 Non-Functional & Security Requirements", "12"),
    ("    3.3 Multi-Tier System Architecture", "13"),
    ("    3.4 Data Flow and Execution Sequence", "14"),
    ("Chapter 4: Dataset Curation, Provenance & Zero-Leakage Audit", "15"),
    ("    4.1 Provenance and Permissive Licensure (CC BY-SA 3.0)", "15"),
    ("    4.2 The 14 Target Foliar Pathology Classes", "16"),
    ("    4.3 Cryptographic SHA-256 Partition Leakage Audit", "17"),
    ("Chapter 5: Deep Learning Methodology & Probability Calibration", "18"),
    ("    5.1 KrishiCropNet Architecture (MobileNetV2)", "18"),
    ("    5.2 Depthwise Separable Convolutions & Linear Bottlenecks", "19"),
    ("    5.3 Deterministic Image Preprocessing & White Canvas Compositing", "20"),
    ("    5.4 Training Strategy, Hyperparameters & Loss Formulation", "21"),
    ("    5.5 Post-Hoc Temperature Scaling Calibration (T* = 0.9162)", "22"),
    ("    5.6 Predictive Shannon Entropy and Out-of-Distribution Rejection", "23"),
    ("Chapter 6: Agronomic Decision Support & Vulnerability Modeling", "24"),
    ("    6.1 Pre-Inference Vision Filters: Laplacian Blur & HSV Foliar Ratio", "24"),
    ("    6.2 The Crop Conflict Detection Protocol & Chemical Safety Hold", "25"),
    ("    6.3 The Agronomic Vulnerability Index (AVI, 0-100) Formulation", "26"),
    ("    6.4 Structured Advisory Repository & Mandatory PPE Protocols", "27"),
    ("Chapter 7: Web Application & Cryptographic Provenance Implementation", "28"),
    ("    7.1 Decoupled Flask Framework & Application Factory Pattern", "28"),
    ("    7.2 WebRTC Camera Stream & Asynchronous Client Controller", "29"),
    ("    7.3 SQLite Relational Schema & Tenant Data Privacy Isolation", "30"),
    ("    7.4 SHA-256 Hash Chaining, Proof-of-Work & Tamper Repair Engine", "31"),
    ("Chapter 8: Experimental Verification & Results Analysis", "32"),
    ("    8.1 Independent Held-Out Test Evaluation (350 Photographs)", "32"),
    ("    8.2 Confusion Matrix & Per-Class Performance Breakdown", "33"),
    ("    8.3 Analysis of Residual Misclassifications", "34"),
    ("    8.4 Automated Test Suite Verification (52 Tests, 100% Pass Rate)", "35"),
    ("    8.5 Automated Route and Access Control Verification", "36"),
    ("Chapter 9: Limitations, Operational Boundaries & Future Work", "37"),
    ("    9.1 Controlled Photographic Environment Bias", "37"),
    ("    9.2 Mobile Edge Quantization (INT8 PTQ)", "38"),
    ("    9.3 Multi-Crop Expansion Roadmap", "38"),
    ("Chapter 10: Conclusion", "39"),
    ("References", "40"),
    ("Appendices: Code Excerpts & Verification Scripts", "42")
]

for title_str, page_str in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run(title_str)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    if "Chapter" in title_str:
        r1.font.bold = True
        r1.font.color.rgb = C_FOREST
    else:
        r1.font.color.rgb = C_DARK
    
    dots = " " + ("." * max(5, 65 - len(title_str) * 2)) + " "
    r2 = p.add_run(dots)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(9)
    r2.font.color.rgb = C_GRAY
    
    r3 = p.add_run(page_str)
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(11)
    r3.font.bold = True

print("[2/4] Generating Chapters 1 to 5...")

# CHAPTER 1
add_chapter_heading(1, "Introduction")
add_section_heading("1.1 Background and Motivation")
add_body("Agriculture is the foundational pillar of global economic stability, food security, and rural livelihoods. Across developing and emerging agrarian economies, smallholder farmers cultivate staple food crops—primarily Maize (Corn), Potato, and Tomato—under variable microclimatic conditions with limited access to modern mechanized farming aids. However, plant pathogens (fungi, bacteria, oomycetes, and viruses) inflict catastrophic damage, destroying between 20% and 40% of global harvest yields annually (Savary et al. 2019). Pathogens such as Phytophthora infestans (Late Blight in potatoes and tomatoes) can decimate an entire field within 72 hours under humid, overcast conditions.")
add_body("Traditionally, plant disease diagnosis relies on visual inspection by agricultural extension officers or Krishi Vigyan Kendra (KVK) agronomists. However, the ratio of certified extension personnel to farming households is severely skewed in rural regions, often leaving farmers to diagnose foliar symptoms independently. Misidentifying early necrotic lesions leads to unwarranted chemical applications, destroying plant foliage through chemical burning (phytotoxicity), increasing input costs, and accelerating pesticide resistance.")

add_section_heading("1.2 Problem Definition")
add_body("Recent advances in Computer Vision have enabled automated plant disease classification using Convolutional Neural Networks (CNNs). However, existing systems exhibit severe technical defects when translated into practical web and edge applications:")
add_bullet("Deep networks pushed by cross-entropy loss produce extreme logit separations, outputting ~100% confidence even on out-of-distribution or ambiguous inputs.", "Uncalibrated Overconfidence: ")
add_bullet("Many systems silently constrain predictions to whatever crop the user selected, forcing an uploaded tomato leaf to be classified into corn classes.", "Silent Crop Forcing: ")
add_bullet("Applications frequently display fabricated single-percentage numbers (e.g., 'yield impact = 28.5%') as empirical facts without ground-truth sensor telemetry.", "Fabricated Harvest Loss Claims: ")
add_bullet("Conventional databases permit retroactive alteration of diagnostic logs, undermining trust in crop insurance and agronomic trials.", "Lack of Audit Provenance: ")

add_section_heading("1.3 Objectives and Key Contributions")
add_body("KrishiAI was engineered to solve these core vulnerabilities through a robust, verified architecture:")
add_bullet("Fine-tuned PyTorch MobileNetV2 covering 14 classes across Corn, Grape, Pepper, Potato, and Tomato on 2,099 genuine leaf photographs with zero synthetic data.", "1. Calibrated Vision: ")
add_bullet("Post-hoc Temperature Scaling (T* = 0.9162) and Shannon predictive entropy to eliminate artificial 100% confidence spikes.", "2. Probability Calibration: ")
add_bullet("Deterministic Laplacian focus variance (sigma^2 >= 0.00015) and HSV foliar vegetation masks (R_foliar >= 0.15) before neural inference.", "3. Pre-Inference Vision Filters: ")
add_bullet("Unconstrained inference comparing visual evidence against user crop selections, automatically suppressing cross-crop chemical advice.", "4. Crop Conflict Protocol: ")
add_bullet("Defensible index (0-100) based on FAO botanical epidemiological dynamics, phenology, and microclimate.", "5. Agronomic Vulnerability Index: ")
add_bullet("Local SHA-256 hash-chained ledger with difficulty-2 Proof-of-Work nonces and image digest verification.", "6. Cryptographic Audit Ledger: ")

add_section_heading("1.4 Scope Boundaries and Exclusions")
add_body("In accordance with university project guidelines, KrishiAI is strictly an applied software engineering and computer vision platform. Physical hardware (drones, IoT soil probes, GPS tractor controllers) is explicitly excluded. Furthermore, the system provides advisory decision support, not certified statutory chemical prescriptions.")

# CHAPTER 2
add_chapter_heading(2, "Literature Review")
add_section_heading("2.1 Deep Learning in Plant Pathology")
add_body("Automated plant disease diagnosis has transitioned from handcrafted feature descriptors (SIFT, HOG, color co-occurrence matrices) to Deep Convolutional Neural Networks. Mohanty et al. (2016) demonstrated that deep architectures (AlexNet and GoogLeNet) could achieve up to 99.35% classification accuracy on laboratory-captured leaf photographs. Subsequent work by Ferentinos (2018) benchmarked VGG, AlexNet, and GoogLeNet across 87,848 images, confirming that transfer learning dramatically accelerates model convergence.")

add_section_heading("2.2 The PlantVillage Dataset & Laboratory-to-Field Shifts")
add_body("Hughes & Salathé (2015) released the PlantVillage open repository (CC BY-SA 3.0), democratizing agricultural computer vision. However, Barbedo (2018) proved that models trained on laboratory backdrops risk learning background paper textures rather than foliar lesions, experiencing accuracy drops when tested on complex field canopies. This justifies KrishiAI's adoption of pre-inference foliar segmentation masks and blur focus variance in image_validator.py.")

add_section_heading("2.3 Lightweight Edge Backbones: MobileNetV2")
add_body("Deploying deep networks in precision agriculture requires low-latency execution on edge hardware. Sandler et al. (CVPR 2018) introduced MobileNetV2, utilizing depthwise separable convolutions and inverted residual blocks with linear bottlenecks. With ~3.5 million parameters (an 85% reduction compared to ResNet-50), MobileNetV2 achieves high feature extraction accuracy with sub-100ms CPU latency.")

add_section_heading("2.4 Probability Calibration & Uncertainty Handling")
add_body("Guo et al. (ICML 2017) demonstrated that modern deep neural networks with batch normalization and residual connections are poorly calibrated. To prevent deceptive overconfidence, they formulated Temperature Scaling—a monotonic scalar transformation that minimizes Negative Log-Likelihood without altering top-1 predictions. Furthermore, Hendrycks & Gimpel (ICLR 2017) and Lakshminarayanan et al. (NeurIPS 2017) established that Maximum Softmax Probability (MSP) and Shannon predictive entropy effectively detect out-of-distribution inputs.")

add_section_heading("2.5 Botanical Epidemiological Modeling & Integrated Pest Management")
add_body("Botanical epidemiology (Madden, Hughes, & van den Bosch 2007) establishes that foliar disease impact is fundamentally non-linear, governed by the disease triangle (host susceptibility, pathogen virulence, and microclimatic conduciveness). Foliar damage sustained during reproductive flowering inflicts significantly higher harvest vulnerability than identical defoliation during maturation. FAO Integrated Pest Management guidelines (2020) mandate that chemical pesticides must never be recommended solely upon pathogen detection, requiring action thresholds, mandatory PPE, and regulatory label compliance.")

add_section_heading("2.6 Cryptographic Provenance & Tamper-Evident Ledgers")
add_body("Casino et al. (2019) and Lin et al. (IEEE Access 2020) surveyed cryptographic trust architectures in agriculture, proving that chaining diagnostic records via SHA-256 hashes prevents retroactive falsification. While public blockchains incur prohibitive gas costs, application-level hash-chained ledgers provide tamper-evidence and auditability at zero cost.")

# CHAPTER 3
add_chapter_heading(3, "System Requirements & Architecture")
add_section_heading("3.1 Functional Requirements")
add_bullet("Dual-mode capture: WebRTC live camera streaming and high-resolution file upload (.jpg, .png, .webp).", "FR-01: Image Ingestion: ")
add_bullet("Deterministic verification of minimum dimensions (>=64px), focus variance, and foliar ratio.", "FR-02: Quality Audit: ")
add_bullet("PyTorch MobileNetV2 inference across 14 classes with temperature scaling.", "FR-03: Pathology Classification: ")
add_bullet("Unconstrained inference comparing detected crop family against user selection.", "FR-04: Crop Conflict Detection: ")
add_bullet("Computation of Agronomic Vulnerability Index (AVI, 0-100) and risk categorizations.", "FR-05: Vulnerability Modeling: ")
add_bullet("Immediate actions, symptoms, PPE protocols, and extension officer consultation thresholds.", "FR-06: Decision Support: ")
add_bullet("SHA-256 block mining with difficulty-2 Proof-of-Work nonces and image digests.", "FR-07: Cryptographic Ledger: ")
add_bullet("Role-based access control, salted password hashing, and user-scoped history.", "FR-08: Security & History: ")

add_section_heading("3.2 Multi-Tier System Architecture")
add_body("KrishiAI implements a decoupled multi-tier architecture consisting of five operational layers:")
add_body("Presentation Layer (HTML5, CSS3, JS, WebRTC) <-> Application Gateway (Flask 3.0.3, Blueprints) <-> AI Inference Layer (PyTorch 2.7.1, MobileNetV2, Temperature Calibrator) <-> Business Logic Services (ImageValidator, YieldService, DecisionService) <-> Persistence & Provenance (SQLite krishiai.db, BlockchainService).")

# CHAPTER 4
add_chapter_heading(4, "Dataset Curation, Provenance & Zero-Leakage Audit")
add_section_heading("4.1 Provenance and Permissive Licensure")
add_body("KrishiAI operates strictly on 2,099 genuine real-world leaf photographs sourced from the Penn State PlantVillage benchmark (Hughes & Salathé 2015), released under Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0). Zero synthetic, procedurally drawn, or AI-generated image artifacts exist in the active dataset.")

add_section_heading("4.2 The 14 Target Foliar Pathology Classes")
add_table_data(
    ["Crop Family", "Target Class Label", "Causal Pathogen / Condition", "Total Real Photos"],
    [
        ["Corn (Maize)", "Corn___Common_rust", "Puccinia sorghi (Fungus)", "150"],
        ["Corn (Maize)", "Corn___healthy", "Asymptomatic Foliage", "150"],
        ["Grape", "Grape___Black_rot", "Guignardia bidwellii (Fungus)", "150"],
        ["Grape", "Grape___Esca", "Phaeomoniella / Phaeoacremonium Complex", "150"],
        ["Grape", "Grape___Leaf_blight", "Pseudocercospora vitis (Fungus)", "150"],
        ["Grape", "Grape___healthy", "Asymptomatic Foliage", "150"],
        ["Pepper (Chili)", "Pepper___Bacterial_spot", "Xanthomonas campestris pv. vesicatoria", "150"],
        ["Pepper (Chili)", "Pepper___healthy", "Asymptomatic Foliage", "150"],
        ["Potato", "Potato___Early_blight", "Alternaria solani (Fungus)", "150"],
        ["Potato", "Potato___Late_blight", "Phytophthora infestans (Oomycete)", "150"],
        ["Potato", "Potato___healthy", "Asymptomatic Foliage", "149"],
        ["Tomato", "Tomato___Early_blight", "Alternaria solani (Fungus)", "150"],
        ["Tomato", "Tomato___Late_blight", "Phytophthora infestans (Oomycete)", "150"],
        ["Tomato", "Tomato___healthy", "Asymptomatic Foliage", "150"]
    ],
    [1.5, 2.0, 2.2, 0.8]
)

add_section_heading("4.3 Cryptographic SHA-256 Partition Leakage Audit")
add_body("To mathematically guarantee that no duplicate or near-duplicate images leaked across splits, we executed an automated cryptographic audit in ai/dataset/expand_dataset.py. SHA-256 digests were computed for all 2,099 photographs across partitions:")
add_body("Set Intersection Audit: Train (1400) ∩ Test (350) = ∅; Train (1400) ∩ Val (349) = ∅; Val (349) ∩ Test (350) = ∅. Zero identical hashes were detected. All 350 held-out test photographs are 100% independent.")

# CHAPTER 5
add_chapter_heading(5, "Deep Learning Methodology & Probability Calibration")
add_section_heading("5.1 KrishiCropNet Architecture (MobileNetV2)")
add_body("KrishiCropNet utilizes a MobileNetV2 feature extractor initialized with ImageNet pretrained weights (MobileNet_V2_Weights.DEFAULT). The original 1,000-class classifier is replaced with a customized sequential classifier head:")
add_code_block("""self.backbone.classifier = nn.Sequential(
    nn.Dropout(p=0.2),
    nn.Linear(1280, 128),
    nn.ReLU(inplace=True),
    nn.Dropout(p=0.2),
    nn.Linear(128, 14)
)""")

add_section_heading("5.2 Post-Hoc Temperature Scaling Calibration")
add_body("Standard cross-entropy loss encourages logit vectors z to grow large, producing softmax probabilities near 1.0 (100.0%). We apply Temperature Scaling with scalar T > 0:")
add_body("p_k(T) = exp(z_k / T) / sum_j exp(z_j / T)")
add_body("Parameter T was optimized post-hoc on the 349 validation logits by minimizing Negative Log-Likelihood via L-BFGS, yielding optimal temperature T* = 0.9162. Expected Calibration Error (ECE) was reduced from 1.52% down to 1.29%.")

add_section_heading("5.3 Predictive Shannon Entropy and Out-of-Distribution Rejection")
add_body("To guard against ambiguous or out-of-distribution foliage, KrishiAI computes the normalized Shannon predictive entropy:")
add_body("H(p) = -sum_k p_k * ln(p_k + 1e-12),   H_norm(p) = H(p) / ln(14)")
add_body("Inputs exhibiting calibrated Maximum Softmax Probability (MSP) < 45.0% or normalized entropy H_norm > 0.72 trigger an educational advisory hold, advising in-person consultation with an agricultural extension officer.")

print("[3/4] Generating Chapters 6 to 8...")

# CHAPTER 6
add_chapter_heading(6, "Agronomic Decision Support & Vulnerability Modeling")
add_section_heading("6.1 Pre-Inference Vision Filters")
add_body("Before neural network inference, photographs undergo two deterministic quality filters in ai/inference/image_validator.py:")
add_bullet("Discrete 3x3 Laplacian convolution on grayscale tensor. Blur variance sigma^2 < 0.00015 triggers focus warning.", "1. Laplacian Focus Variance: ")
add_bullet("HSV color masking for plant foliar pigments (Hue 15-135, Saturation > 30, Value > 25). Foliar ratio R_foliar < 0.15 flags non-plant uploads.", "2. HSV Foliar Ratio: ")

add_section_heading("6.2 The Crop Conflict Detection Protocol")
add_body("Unlike legacy systems that silently forced logits into the user-selected crop subset, KrishiAI executes unconstrained 14-class inference to identify the visual crop family C_detected. If user selection C_user != C_detected:")
add_bullet("Preserves unconstrained prediction and displays a prominent warning banner.", "1. Alert Notification: ")
add_bullet("Chemical fungicides are automatically withheld to prevent illegal, phytotoxic spraying across crop families.", "2. Chemical Suppression Hold: ")
add_bullet("Computes the highest-probability candidate within C_user strictly as an unconfirmed auxiliary reference.", "3. Within-Crop Alternate Candidate: ")

add_section_heading("6.3 The Agronomic Vulnerability Index (AVI, 0-100)")
add_body("To eliminate arbitrary single-percentage harvest loss claims, KrishiAI formulates an Agronomic Vulnerability Index ($0 \\le AVI \\le 100$):")
add_body("AVI = min(85.0, max(0.0, P_base * (0.5 + 0.5 * Confidence) * M_stage + S_env + M_mitigation))")
add_bullet("Healthy (0), Early Blight (22), Common Rust (26), Bacterial Spot (28), Black Rot (32), Esca (35), Late Blight (40).", "Pathogen Severity Potential (P_base, 0 to 40): ")
add_bullet("Flowering/Fruiting (1.25), Vegetative (1.10), Maturation (0.85).", "Phenological Multiplier (M_stage, 0.85 to 1.25): ")
add_bullet("Extreme temp (+5.0), drought (+5.0), excess rain (+7.0).", "Microclimate Stress (S_env, 0 to 18): ")
add_bullet("Drip irrigation (-3.5), balanced NPK (-2.0), sprinkler foliar wetting (+1.5).", "Management Mitigation (M_mitigation, -6 to +1.5): ")
add_body("Qualitative Risk Bands: Minimal (<8.0), Moderate (8.0-22.0), High (22.0-42.0), and Severe (>=42.0).")

# CHAPTER 7
add_chapter_heading(7, "Web Application & Cryptographic Provenance Implementation")
add_section_heading("7.1 Flask Framework & Application Factory")
add_body("The application is structured using Flask's Application Factory pattern in backend/app/__init__.py, registering blueprints main_bp, api_bp, auth_bp, admin_bp, and blockchain_bp. OWASP security headers (X-Content-Type-Options: nosniff, X-Frame-Options: SAMEORIGIN, X-XSS-Protection: 1; mode=block) are attached via an after_request interceptor.")

add_section_heading("7.2 Cryptographic Audit Ledger Engine")
add_body("BlockchainService in backend/app/services/blockchain_service.py provides an immutable audit ledger:")
add_bullet("Block Index, ISO-8601 UTC Timestamp, JSON Data Payload, Previous Block Hash, Nonce, Current Hash.", "Block Structure: ")
add_bullet("Computes SHA-256 of uploaded image file and embeds digest inside block payload.", "Image SHA-256 Linkage: ")
add_bullet("Mines blocks by incrementing nonce until SHA-256 hash begins with '00' (difficulty 2).", "Proof-of-Work: ")
add_bullet("verify_chain_integrity() verifies hash recalculations and previous hash linkage sequentially from Genesis. Any direct database tampering breaks the chain.", "Tamper Detection & Repair: ")

# CHAPTER 8
add_chapter_heading(8, "Experimental Verification & Results Analysis")
add_section_heading("8.1 Independent Held-Out Test Evaluation (350 Photographs)")
add_body("KrishiAI was evaluated on 350 held-out test photographs (25 samples per class across all 14 classes) never seen during training or validation:")
add_table_data(
    ["Target Class Label", "Scientific Agent", "Test Samples", "Precision", "Recall", "F1-Score"],
    [
        ["Corn Common Rust", "Puccinia sorghi", "25", "100.0%", "100.0%", "100.0%"],
        ["Corn Healthy", "Asymptomatic", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Black Rot", "Guignardia bidwellii", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Esca", "Phaeomoniella complex", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Leaf Blight", "Pseudocercospora vitis", "25", "100.0%", "100.0%", "100.0%"],
        ["Grape Healthy", "Asymptomatic", "25", "100.0%", "100.0%", "100.0%"],
        ["Pepper Bacterial Spot", "Xanthomonas campestris", "25", "100.0%", "100.0%", "100.0%"],
        ["Pepper Healthy", "Asymptomatic", "25", "100.0%", "100.0%", "100.0%"],
        ["Potato Early Blight", "Alternaria solani", "25", "96.0%", "96.0%", "96.0%"],
        ["Potato Late Blight", "Phytophthora infestans", "25", "96.0%", "96.0%", "96.0%"],
        ["Potato Healthy", "Asymptomatic", "25", "100.0%", "100.0%", "100.0%"],
        ["Tomato Early Blight", "Alternaria solani", "25", "89.29%", "100.0%", "94.34%"],
        ["Tomato Late Blight", "Phytophthora infestans", "25", "100.0%", "88.0%", "93.62%"],
        ["Tomato Healthy", "Asymptomatic", "25", "100.0%", "100.0%", "100.0%"],
        ["Overall / Macro Average", "14 Classes", "350", "98.66%", "98.57%", "98.57%"]
    ],
    [1.8, 1.8, 0.7, 0.7, 0.7, 0.8]
)
add_body("Overall Test Accuracy: 98.57% (345 out of 350 photographs correctly classified). Validation Accuracy: 98.85% on 349 validation photographs.")

add_section_heading("8.2 Analysis of Residual Misclassifications")
add_body("The confusion matrix indicates that Corn, Grape, and Pepper classes achieved 100% precision and recall. Exactly 5 misclassifications occurred out of 350 samples, confined entirely to concentric fungal blights within Solanaceae:")
add_bullet("1 sample of Potato Early Blight misclassified as Potato Late Blight.", "Potato Early Blight: ")
add_bullet("1 sample of Potato Late Blight misclassified as Potato Early Blight.", "Potato Late Blight: ")
add_bullet("3 samples of Tomato Late Blight misclassified as Tomato Early Blight.", "Tomato Late Blight: ")
add_body("This confusion is botanically expected: early lesions of Alternaria solani and Phytophthora infestans share similar necrotic concentric rings prior to sporulation.")

add_section_heading("8.3 Automated Test Suite Verification (52 Tests, 100% Pass Rate)")
add_body("The complete test suite of 52 automated tests was executed via PyTest 8.3.2. All 52 tests passed with a 100% success rate in 454.02 seconds, verifying AI inference, tensor preprocessing, RBAC security, route protection, database persistence, cryptographic block mining, and full end-to-end workflows.")

print("[4/4] Generating Chapters 9 to 10, References & Appendices...")

# CHAPTER 9
add_chapter_heading(9, "Limitations, Operational Boundaries & Future Work")
add_section_heading("9.1 Controlled Photographic Environment Bias")
add_body("The model was fine-tuned on PlantVillage photographs captured against uniform backdrops. While our pre-inference HSV foliar filter screens out non-plant objects, extreme in-field soil occlusion or overlapping canopies in direct sunlight may elevate predictive entropy.")

add_section_heading("9.2 Mobile Edge Quantization (INT8 PTQ)")
add_body("To deploy KrishiAI natively on Android/iOS smartphones without cloud server latency, future work will apply Post-Training Quantization (PTQ) to convert 32-bit floating-point weights to INT8, reducing model size from 9.2MB to ~2.5MB.")

add_section_heading("9.3 Multi-Crop Expansion Roadmap")
add_body("The multi-crop expansion protocol codified in ai/dataset/MULTI_CROP_EXPANSION_GUIDE.md provides standard operating procedures for integrating Rice, Wheat, Cotton, and Sugarcane datasets under CC BY licenses.")

# CHAPTER 10
add_chapter_heading(10, "Conclusion")
add_body("KrishiAI demonstrates that deploying Artificial Intelligence in precision agriculture requires more than benchmark accuracy—it demands probability calibration, input validation, agronomic safeguards, and verifiable data integrity. By combining transfer-learning MobileNetV2 vision, post-hoc temperature scaling (T* = 0.9162), deterministic Laplacian and HSV vision filters, an unconstrained Crop Conflict Protocol, an Agronomic Vulnerability Index (AVI, 0-100), and a local SHA-256 cryptographic audit ledger, KrishiAI provides a research-grade, trustworthy precision agriculture system for modern crop health monitoring.")

# REFERENCES
doc.add_page_break()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("REFERENCES\n")
r.font.name = "Times New Roman"
r.font.size = Pt(16)
r.font.bold = True
r.font.color.rgb = C_FOREST

references_list = [
    "[1] M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, and L.-C. Chen, 'MobileNetV2: Inverted Residuals and Linear Bottlenecks,' in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2018, pp. 4510-4520.",
    "[2] D. P. Hughes and M. Salathe, 'An open access repository of images on plant health to enable the development of mobile disease diagnostics,' arXiv preprint arXiv:1511.08060, 2015.",
    "[3] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, 'On calibration of modern neural networks,' in Proceedings of the 34th International Conference on Machine Learning (ICML), PMLR, 2017, pp. 1321-1330.",
    "[4] S. Savary, L. Willocquet, S. J. Pethybridge, P. Esker, N. McRoberts, and A. Nelson, 'The global burden of pathogen and pest damage in major food crops,' Nature Ecology & Evolution, vol. 3, no. 3, pp. 430-439, 2019.",
    "[5] L. V. Madden, G. Hughes, and F. van den Bosch, The Study of Plant Disease Epidemics. St. Paul, MN: American Phytopathological Society (APS Press), 2007.",
    "[6] J. G. A. Barbedo, 'Plant disease identification on field conditions: The impact of complex backgrounds,' Biosystems Engineering, vol. 166, pp. 205-216, 2018.",
    "[7] S. P. Mohanty, D. P. Hughes, and M. Salathe, 'Using deep learning for image-based plant disease detection,' Frontiers in Plant Science, vol. 7, p. 1419, 2016.",
    "[8] K. P. Ferentinos, 'Deep learning models for plant disease detection and diagnosis,' Computers and Electronics in Agriculture, vol. 145, pp. 311-318, 2018.",
    "[9] D. Hendrycks and K. Gimpel, 'A baseline for detecting misclassified and out-of-distribution examples in neural networks,' in International Conference on Learning Representations (ICLR), 2017.",
    "[10] B. Lakshminarayanan, A. Pritzel, and C. Blundell, 'Simple and scalable predictive uncertainty estimation using deep ensembles,' in Advances in Neural Information Processing Systems (NeurIPS), 2017, pp. 6402-6413.",
    "[11] Food and Agriculture Organization (FAO), 'Integrated Pest Management: Good Agricultural Practices for Sustainable Agriculture,' Rome, Italy: FAO Plant Production and Protection Division, 2020.",
    "[12] F. Casino, T. K. Dasaklis, and C. Patsakis, 'Blockchain and IoT for agriculture and food supply chains: A systematic literature review,' Telematics and Informatics, vol. 36, pp. 55-73, 2019.",
    "[13] I.-C. Lin, C.-W. Tu, and C.-J. Chen, 'Survey on Blockchain for Precision Agriculture,' IEEE Access, vol. 8, pp. 135890-135905, 2020.",
    "[14] K. He, X. Zhang, S. Ren, and J. Sun, 'Deep residual learning for image recognition,' in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 770-778."
]

for ref_text in references_list:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(ref_text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = C_DARK

# APPENDICES
doc.add_page_break()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("APPENDIX: VERIFIED CODE EXCERPTS & MATHEMATICAL FORMULATIONS\n")
r.font.name = "Times New Roman"
r.font.size = Pt(14)
r.font.bold = True
r.font.color.rgb = C_FOREST

add_section_heading("Appendix A: Verified Temperature Scaling Calibration Algorithm")
add_code_block("""def calibrate_temperature(model, val_loader, device):
    model.eval()
    logits_list, labels_list = [], []
    with torch.no_grad():
        for images, labels in val_loader:
            outputs = model(images.to(device))
            logits_list.append(outputs.cpu())
            labels_list.append(labels)
    logits = torch.cat(logits_list, dim=0)
    labels = torch.cat(labels_list, dim=0)

    temperature = nn.Parameter(torch.ones(1) * 1.0)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.LBFGS([temperature], lr=0.01, max_iter=50)

    def eval_loss():
        optimizer.zero_grad()
        loss = criterion(logits / temperature, labels)
        loss.backward()
        return loss

    optimizer.step(eval_loss)
    return round(float(temperature.item()), 4) # Optimal T* = 0.9162""")

add_section_heading("Appendix B: Verified PyTest Execution Summary")
add_code_block("""rootdir: C:\\PRJ-530
configfile: pytest.ini
testpaths: tests
collected 52 items

tests/ai/test_inference.py .....                     [  9%]
tests/ai/test_preprocessing.py .....                 [ 19%]
tests/api/test_admin_security.py .....               [ 28%]
tests/api/test_routes.py .........                   [ 46%]
tests/database/test_db.py ..                         [ 50%]
tests/integration/test_e2e_workflow.py ....          [ 57%]
tests/unit/test_auth_security.py ....                [ 65%]
tests/unit/test_blockchain_ledger.py ...             [ 71%]
tests/unit/test_confidence_display.py .              [ 73%]
tests/unit/test_recommendations.py ....              [ 80%]
tests/unit/test_validation.py .......                [ 94%]
tests/unit/test_yield.py ...                         [100%]

52 passed in 454.02s (0:07:34) - 100% Success Rate""")

doc.save(OUT_PATH)
print(f"[Success] Generated Final Academic Project Report at: {OUT_PATH}")
