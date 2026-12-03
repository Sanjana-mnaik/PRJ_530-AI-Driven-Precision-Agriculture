"""
Generate KrishiAI_Complete_Student_Learning_Guide.docx
Comprehensive 25-section student learning guide.
"""
import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOC_DIR = os.path.join(PROJECT_ROOT, "documentation")
os.makedirs(DOC_DIR, exist_ok=True)
OUT_PATH = os.path.join(DOC_DIR, "KrishiAI_Complete_Student_Learning_Guide.docx")

doc = Document()

# Set standard page margins (1 inch)
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Colors
C_FOREST = RGBColor(27, 94, 32)      # Primary Brand (#1B5E20)
C_DARK = RGBColor(33, 33, 33)        # Text Primary (#212121)
C_GRAY = RGBColor(117, 117, 117)     # Text Muted (#757575)
C_BLUE = RGBColor(13, 71, 161)       # Technical note (#0D47A1)
C_RED = RGBColor(183, 28, 28)        # Warning (#B71C1C)

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(26)
    run.font.bold = True
    run.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(8)

def add_subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(14)
    run.font.italic = True
    run.font.color.rgb = C_GRAY
    p.paragraph_format.space_after = Pt(24)

def add_heading_1(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True

def add_heading_2(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(46, 125, 50) # #2E7D32
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

def add_heading_3(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = C_DARK
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True

def add_body(text, bold_prefix=None, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.italic = italic
    r.font.color.rgb = C_DARK
    return p

def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = C_DARK

def add_callout(text, title="EXAMINER TIP", box_type="info"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    
    bg_color = "E8F5E9" if box_type == "tip" else ("FFF3E0" if box_type == "warn" else "E3F2FD")
    border_color = "2E7D32" if box_type == "tip" else ("E65100" if box_type == "warn" else "1565C0")
    
    set_cell_background(cell, bg_color)
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/><w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/></w:tcBorders>')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    r_title = p.add_run(f"[{title}] ")
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(10)
    r_title.font.bold = True
    r_title.font.color.rgb = C_FOREST if box_type == "tip" else (RGBColor(230, 81, 0) if box_type == "warn" else C_BLUE)
    
    r_text = p.add_run(text)
    r_text.font.name = "Calibri"
    r_text.font.size = Pt(10)
    r_text.font.color.rgb = C_DARK
    
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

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
    
    # Header Row
    hdr_cells = table.rows[0].cells
    for i, header_text in enumerate(headers):
        cell = hdr_cells[i]
        cell.text = header_text
        set_cell_background(cell, "2E7D32")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Calibri"
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            
    # Data Rows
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
                r.font.name = "Calibri"
                r.font.size = Pt(9.5)
                r.font.color.rgb = C_DARK
                
    # Apply borders and widths
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/><w:left w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/><w:right w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/></w:tcBorders>')
            tcPr.append(borders)
            if col_widths and idx < len(col_widths):
                cell.width = Inches(col_widths[idx])
                
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

print("[1/2] Structuring student learning guide sections...")

# Title & Metadata
add_title("KRISHIAI (PRJ-530)\nCOMPLETE STUDENT LEARNING & MASTERY GUIDE")
add_subtitle("A Comprehensive Engineering & Agronomic Reference for Independent Project Defense\nAuthor: [Student Name] | Roll No: [Roll Number] | Guide: [Guide Name]")

# Section 1
add_heading_1("1. Project Overview in Simple Language")
add_body("KrishiAI is an intelligent web application designed for farmers and agricultural experts. It allows a user to take a photograph of a crop leaf—either through a phone camera or by uploading an image—and immediately learn three vital pieces of information:")
add_bullet("What disease is affecting the plant (or whether the foliage is completely healthy).", "1. Foliar Pathology Diagnosis: ")
add_bullet("How severe the vulnerability is to overall crop yield based on disease type, crop growth stage, and local weather.", "2. Agronomic Vulnerability Analysis: ")
add_bullet("What cultural, biological, and labeled chemical safety measures should be taken, including mandatory personal protective equipment (PPE).", "3. Actionable Agronomic Guidance: ")
add_body("In addition, KrishiAI records every diagnosis in a tamper-evident cryptographic audit ledger. If an insurance inspector, agricultural officer, or farmer ever needs to verify that a diagnosis was not retroactively altered, the system mathematically proves data integrity using cryptographic SHA-256 hash chaining.")

# Section 2
add_heading_1("2. Real-World Problem and Motivation")
add_body("According to global agricultural studies published in Nature Ecology & Evolution (Savary et al. 2019), plant diseases destroy between 20% and 40% of staple food crops annually. For smallholder farmers, a crop epidemic like Late Blight in potatoes or tomatoes can wipe out an entire season's livelihood in 72 hours.")
add_body("However, smallholder farmers face three critical challenges:")
add_bullet("In developing nations, agricultural extension officers (KVKs) are overwhelmed, with one officer serving thousands of farming households.", "Shortage of Certified Experts: ")
add_bullet("Many farmers struggle to differentiate between diseases with similar concentric brown spots (e.g., Early Blight vs. Late Blight), leading them to spray incorrect, expensive chemicals that burn their crops.", "Visual Ambiguity: ")
add_bullet("Existing mobile apps frequently display artificial 100% confidence, silently force incorrect crop labels when farmers click the wrong button, or report fake harvest loss numbers as sensor facts.", "Dangerous Software Flaws: ")
add_callout("Never tell an examiner that KrishiAI 'replaces agricultural extension officers.' Emphasize that KrishiAI is an automated decision-support aid that empowers farmers to make informed initial decisions and escalates complex epidemics to human experts.", "VIVA DEFENSE STRATEGY", "tip")

# Section 3
add_heading_1("3. Project Objectives and Scope")
add_body("The primary technical objectives of KrishiAI are:")
add_bullet("Develop a calibrated deep learning computer vision model covering 14 foliar pathology classes across Corn, Grape, Pepper, Potato, and Tomato.", "Objective 1: ")
add_bullet("Screen out corrupted, out-of-focus, and non-foliar uploads using deterministic pre-inference vision filters.", "Objective 2: ")
add_bullet("Prevent deceptive overconfidence using post-hoc Temperature Scaling and out-of-distribution predictive entropy safeguards.", "Objective 3: ")
add_bullet("Detect discrepancies between farmer crop selection and AI visual findings, suppressing cross-crop chemical prescriptions.", "Objective 4: ")
add_bullet("Model yield vulnerability transparently using an Agronomic Vulnerability Index (AVI, 0–100) based on FAO epidemiological dynamics.", "Objective 5: ")
add_bullet("Implement an immutable, local SHA-256 hash-chained cryptographic ledger with Proof-of-Work nonces for diagnostic provenance.", "Objective 6: ")
add_body("Scope Boundaries:", bold_prefix="Explicit Scope Definition: ")
add_body("KrishiAI is strictly a software engineering and applied computer vision platform. In accordance with university specifications, physical hardware (drones, soil moisture microcontrollers, GPS tractors) is excluded. Furthermore, the application provides decision support, not certified chemical prescriptions.")

# Section 4
add_heading_1("4. System Architecture and Verified Pipeline")
add_body("KrishiAI implements a decoupled multi-tier architecture consisting of five distinct operational layers:")
add_bullet("HTML5, CSS3, JavaScript (Fetch API), WebRTC camera capture, Jinja2 templating.", "1. Presentation Layer: ")
add_bullet("Flask 3.0.3, Application Factory pattern, Blueprints, REST API dispatchers, OWASP security headers.", "2. Backend Application Layer: ")
add_bullet("PyTorch 2.7.1, torchvision transforms, KrishiCropNet (MobileNetV2), Temperature Calibrator.", "3. AI Inference Layer: ")
add_bullet("ImageValidator (Laplacian/HSV), YieldService (AVI), DecisionService (Knowledge Base).", "4. Business Logic Services: ")
add_bullet("SQLite (krishiai.db), BlockchainService (SHA-256 hash chaining), AuthService (Argon2/PBKDF2).", "5. Persistence & Security Layer: ")

add_heading_2("Architecture Data Flow (End-to-End)")
add_body("The data flows through the application in nine sequential steps:")
add_body("1. User logs in -> 2. Selects crop parameters & captures leaf photo -> 3. JavaScript bundles multipart form -> 4. Flask validates file dimensions & format -> 5. Pre-inference Laplacian focus & HSV foliar check -> 6. PyTorch MobileNetV2 forward pass & temperature scaling -> 7. Crop conflict check & AVI computation -> 8. Database insert & cryptographic block mining -> 9. Interactive results dashboard rendered.")

# Section 5
add_heading_1("5. Folder and File Structure")
add_body("The project is structured into clear modular packages under C:\\PRJ-530:")
add_table_data(
    ["Directory / File", "Architectural Role", "Key Responsibility"],
    [
        ["run.py", "Entry Point", "Initializes Flask WSGI server on host 127.0.0.1:5000."],
        ["backend/app/__init__.py", "App Factory", "Creates app instance, registers blueprints, configures Jinja filters."],
        ["ai/models/crop_net.py", "AI Model", "Defines MobileNetV2 backbone and 2-stage classifier head."],
        ["ai/inference/predictor.py", "Predictor", "Runs inference, applies temperature scaling, calculates Shannon entropy."],
        ["ai/inference/image_validator.py", "Vision Filter", "Computes Laplacian blur variance and HSV vegetation mask."],
        ["backend/app/services/yield_service.py", "AVI Modeler", "Calculates Agronomic Vulnerability Index (0-100) and risk bands."],
        ["backend/app/services/decision_service.py", "Decision Support", "Dispatches symptoms, PPE, and crop conflict safety holds."],
        ["backend/app/services/blockchain_service.py", "Audit Ledger", "Mines SHA-256 blocks, links previous hashes, verifies chain."],
        ["backend/app/services/auth_service.py", "Cybersecurity", "Manages user registration, salted hashing, and RBAC enforcement."],
        ["database/init_db.py", "DB Schema", "Idempotently creates tables, seeds Genesis block, seeds default users."]
    ],
    [1.8, 1.5, 3.2]
)

# Section 6
add_heading_1("6. Technology Stack and Justifications")
add_body("Every tool in KrishiAI was selected for verifiable technical reasons:")
add_bullet("Provides low overhead, unopinionated routing, and native C-extension compatibility needed to execute PyTorch on CPU without heavy ORM bottlenecks.", "Python 3.12 & Flask 3.0.3: ")
add_bullet("Provides lightweight inverted residual blocks and depthwise separable convolutions, achieving sub-100ms inference on standard CPUs with only 3.5M parameters (versus 25.6M in ResNet-50).", "PyTorch & MobileNetV2: ")
add_bullet("Zero-configuration serverless database embedded directly in Python, ensuring complete local execution without external database server maintenance.", "SQLite: ")
add_bullet("Enforces non-repudiation and cryptographic provenance at zero financial cost, avoiding high gas fees and network delays associated with public blockchains.", "Custom SHA-256 Ledger: ")
add_bullet("Standardized browser API allowing real-time camera streaming on mobile and desktop devices without requiring third-party native apps.", "WebRTC Camera API: ")

# Section 7
add_heading_1("7. Complete End-to-End Execution Flow")
add_body("Let us trace a concrete execution example through the code:")
add_body("Scenario: Suresh Patel (Farmer) uploads an image of a Potato leaf with concentric rings, selects 'Potato' and 'Flowering Stage', with 28°C temperature and 140mm rainfall.")
add_bullet("main.js intercepts submit event, appends file and metadata to FormData, posts to /api/analyze.", "Step 1 (Client): ")
add_bullet("api_routes.py verifies session['user_id']. If missing, returns HTTP 401 Unauthorized immediately.", "Step 2 (Auth Check): ")
add_bullet("image_service.py validates file extension (.jpg), checks file size (<16MB), and verifies PIL dimensions (>=64x64px). Saves as unique UUID filename.", "Step 3 (File Security): ")
add_bullet("image_validator.py calculates Laplacian blur variance (0.0042 > 0.00015 threshold) and HSV foliar coverage (68% > 15% threshold).", "Step 4 (Foliar Quality): ")
add_bullet("transforms.py resizes to 224x224, converts to tensor, normalizes using ImageNet mean/std. predictor.py runs forward pass.", "Step 5 (Inference): ")
add_bullet("Raw logits are divided by T* = 0.9162. Softmax outputs 96.0% confidence for 'Potato___Early_blight'. Top-3 candidates compiled.", "Step 6 (Calibration): ")
add_bullet("yield_service.py computes AVI: Base severity 22 scaled by confidence = 21.56; flowering multiplier 1.25 -> 26.95. Final AVI = 27.0 (High Vulnerability).", "Step 7 (AVI): ")
add_bullet("decision_service.py loads Early Blight guidance from crop_advisories.json: symptoms, copper fungicide threshold (>5%), mandatory respirator and gloves.", "Step 8 (Advisory): ")
add_bullet("db_service.py inserts record into crop_analyses. blockchain_service.py mines Block #2 linking image SHA-256 and previous hash.", "Step 9 (Ledger & DB): ")

# Section 8
add_heading_1("8. AI and Deep Learning Concepts Made Easy")
add_heading_2("What is Image Classification?")
add_body("Image classification is the task of taking an input photograph (composed of thousands of pixel numbers) and assigning it a discrete category label from a predefined list of classes.")
add_heading_2("What is MobileNetV2?")
add_body("MobileNetV2 is a lightweight Convolutional Neural Network (CNN) architecture developed by Google (Sandler et al. 2018). It is designed to run fast on mobile phones and edge devices.")
add_body("Standard convolutions filter and combine image channels in a single expensive operation. MobileNetV2 splits this into two steps:")
add_bullet("Applies a single 3x3 filter per input channel to capture spatial shapes (leaf edges, circular spots).", "1. Depthwise Convolution: ")
add_bullet("Applies a 1x1 convolution across channels to combine color and texture features.", "2. Pointwise Convolution: ")
add_body("This depthwise separable convolution reduces mathematical operations by 8- to 9-fold with virtually identical diagnostic accuracy.")
add_heading_2("Inverted Residual Blocks & Linear Bottlenecks")
add_body("In traditional ResNet blocks, a wide channel representation is compressed, filtered, and expanded. In MobileNetV2, an Inverted Residual Block does the opposite: it takes a low-dimensional input, expands it to a high-dimensional space where non-linear ReLU can extract rich features without collapsing information, and then projects it back down through a Linear Bottleneck (without ReLU) to prevent feature destruction.")

# Section 9
add_heading_1("9. Training and Evaluation Methodology")
add_body("KrishiCropNet was fine-tuned using transfer learning on 1,400 genuine PlantVillage leaf photographs across 14 classes (100 training images per class).")
add_body("Training Configuration in ai/training/train.py:", bold_prefix="Hyperparameters: ")
add_bullet("AdamW with initial learning rate = 0.0008, weight decay = 1e-4.", "Optimizer: ")
add_bullet("CrossEntropyLoss over 14 output logits.", "Criterion: ")
add_bullet("CosineAnnealingLR across epochs.", "Scheduler: ")
add_bullet("4 epochs with batch size = 16.", "Epochs & Batch Size: ")
add_body("Evaluation Strategy:", bold_prefix="Split Discipline: ")
add_bullet("1,400 photographs (100/class) used solely to update network weights.", "1. Training Split: ")
add_bullet("349 photographs (24-25/class) used strictly for model checkpoint selection and temperature calibration.", "2. Validation Split: ")
add_bullet("350 photographs (25/class) kept completely untouched until final benchmarking.", "3. Held-Out Test Set: ")

# Section 10
add_heading_1("10. Image Preprocessing and Inference")
add_body("Images undergo deterministic transformations in ai/preprocessing/transforms.py:")
add_code_block("""def load_and_convert_image(image_source):
    img = Image.open(image_source) if isinstance(image_source, str) else image_source
    if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
        rgba_img = img.convert('RGBA')
        neutral_bg = Image.new('RGB', rgba_img.size, (255, 255, 255))
        neutral_bg.paste(rgba_img, mask=rgba_img.split()[3])
        return neutral_bg
    elif img.mode != 'RGB':
        return img.convert('RGB')
    return img""")
add_body("Alpha Compositing Rationale:", bold_prefix="Why White Canvas Compositing? ")
add_body("If a transparent PNG leaf image is converted directly to RGB via naive PIL convert('RGB'), transparent pixels default to solid black. In neural networks, a stark artificial black border introduces high-frequency edge gradients that fool convolutional filters into hallucinating necrotic margins. Pasting onto a white canvas eliminates this artifact.")

# Section 11
add_heading_1("11. Confidence, Calibration, and Uncertainty")
add_body("Softmax converts raw logits z into a probability distribution. However, modern deep networks push logits far apart, causing softmax to output numbers like 99.98% even on slightly ambiguous inputs.")
add_heading_2("Temperature Scaling ($T^* = 0.9162$)")
add_body("Temperature scaling divides all logits by a learned scalar T > 0 before softmax. In KrishiAI, T* = 0.9162 was learned by minimizing Negative Log-Likelihood on validation logits. This calibrated the probabilities, lowering Expected Calibration Error from 1.52% to 1.29%.")
add_heading_2("Shannon Predictive Entropy ($H(p)$)")
add_body("Entropy measures disorder or ambiguity in a probability distribution:")
add_body("H(p) = - sum(p_k * ln(p_k)). Normalized entropy divides by ln(14). When normalized entropy exceeds 0.72, or Maximum Softmax Probability falls below 45.0%, the system flags the prediction as uncertain and withholds definitive diagnostic claims.")

# Section 12
add_heading_1("12. Crop Mismatch and Agronomic Safety")
add_body("A critical defect in naive agricultural software is silent logit forcing: when a user clicks 'Corn', the app slices logits to only corn classes, forcing a diagnosis even if the photo is a tomato.")
add_body("KrishiAI's Defense in predictor.py & decision_service.py:")
add_bullet("The neural network predicts across all 14 classes without restriction.", "1. Unconstrained Prediction: ")
add_bullet("The detected crop family is compared against the farmer's selection. If they disagree, crop_conflict = True is raised.", "2. Mismatch Auditing: ")
add_bullet("Chemical fungicides formulated for the detected crop are suppressed to prevent illegal, phytotoxic spraying on the selected crop.", "3. Chemical Hold: ")
add_bullet("The system computes the best candidate within the selected crop solely as an unconfirmed reference.", "4. Within-Crop Candidate: ")

# Section 13
add_heading_1("13. Agronomic Vulnerability Index (AVI) & Yield Risk")
add_body("Exact yield loss cannot be calculated from a single leaf photo. KrishiAI implements a transparent Agronomic Vulnerability Index (AVI, 0–100):")
add_body("AVI = min(85.0, max(0.0, P_base * (0.5 + 0.5 * Confidence) * M_stage + S_env + M_mitigation))")
add_bullet("Base severity potential of pathogen (Early Blight: 22, Rust: 26, Bacterial Spot: 28, Late Blight: 40).", "P_base (0 to 40): ")
add_bullet("Flowering / Fruiting: 1.25; Vegetative: 1.10; Maturation: 0.85.", "M_stage (0.85 to 1.25): ")
add_bullet("Extreme temperature adds +5.0; drought (<35mm) adds +5.0; excessive rain (>220mm) adds +7.0.", "S_env (0 to 18): ")
add_bullet("Drip irrigation subtracts -3.5; balanced fertilizer subtracts -2.0; sprinkler adds +1.5.", "M_mitigation (-6 to +1.5): ")
add_body("Risk Bands:", bold_prefix="Qualitative Bands: ")
add_body("Minimal (< 8.0), Moderate (8.0–22.0), High (22.0–42.0), Severe (>= 42.0).")

# Section 14
add_heading_1("14. Recommendation Engine & IPM Protocols")
add_body("All advice originates from ai/recommendations/crop_advisories.json, structured according to FAO Integrated Pest Management (IPM) guidelines:")
add_bullet("Detailed descriptions of pustules, concentric rings, chlorotic halos.", "1. Diagnostic Symptoms: ")
add_bullet("Crop rotation, plant spacing, clearing infected stubble, drip irrigation.", "2. Cultural & Sanitation: ")
add_bullet("Trichoderma viride, Bacillus subtilis foliar bio-fungicides.", "3. Biological Options: ")
add_bullet("Mandatory threshold triggers (e.g., >5% canopy coverage), active ingredient classes, mandatory PPE (respirator, chemical gloves, eye goggles).", "4. Labeled Chemical Guidance: ")
add_bullet("Criteria requiring certified KVK agricultural extension officer consultation.", "5. Extension Escalation: ")

# Section 15
add_heading_1("15. Flask Frontend-Backend Communication")
add_body("The user interface communicates with Flask asynchronously via the Fetch API:")
add_bullet("JavaScript gathers form fields and binary image file, packaging them as multipart/form-data.", "1. Request Submission: ")
add_bullet("api_routes.py receives request, inspects session, validates file, and invokes services.", "2. Route Handling: ")
add_bullet("Returns JSON envelope { success: true, analysis_id: 'uuid', data: { ... } }.", "3. JSON Response: ")
add_bullet("JavaScript redirects browser to /results/<analysis_id>, where Flask renders Jinja2 template with complete telemetry.", "4. Client Redirect: ")

# Section 16
add_heading_1("16. Database and Analysis History")
add_body("SQLite database schema in database/init_db.py defines four core tables:")
add_bullet("Stores UUID, username, email, password hash, role ('farmer', 'agronomist', 'admin').", "1. users: ")
add_bullet("Stores complete diagnostic telemetry, agronomic inputs, AVI breakdown, and blockchain block linkage.", "2. crop_analyses: ")
add_bullet("Stores mined block index, UTC timestamp, data JSON, previous hash, block hash, and Proof-of-Work nonce.", "3. blockchain_blocks: ")
add_bullet("Stores security events: AUTH_LOGIN_SUCCESS, AUTH_LOGIN_FAILED, RECORD_DELETE, UNAUTHORIZED_DELETE_ATTEMPT.", "4. audit_logs: ")
add_callout("Farmers can only view and delete their own analyses. When a farmer queries /history or /results/<id>, the backend filters by session['user_id']. Cross-user access returns HTTP 403 Forbidden.", "TENANT PRIVACY ISOLATION", "tip")

# Section 17
add_heading_1("17. Security and Cryptographic Audit Ledger")
add_heading_2("How the Cryptographic Ledger Operates")
add_body("When an analysis completes, BlockchainService in backend/app/services/blockchain_service.py packages the record and computes a SHA-256 hash of the uploaded leaf image file. It then mines a new block:")
add_code_block("""def calculate_hash(self, index, timestamp, data_json, previous_hash, nonce):
    block_string = f"{index}{timestamp}{data_json}{previous_hash}{nonce}"
    return hashlib.sha256(block_string.encode('utf-8')).hexdigest()""")
add_body("Proof-of-Work: The miner increments nonce until the hash starts with '00' (difficulty 2). Each block records previous_hash of the prior block, creating an unbreakable chain.")
add_body("Tamper Detection: If a bad actor alters a record directly in SQLite, verify_chain_integrity() recalculates the SHA-256 hash, discovers the mismatch, and flags the tampered block.")

# Section 18
add_heading_1("18. Testing and Debugging")
add_body("The project contains 52 automated tests in tests/, executed via PyTest:")
add_bullet("Synthetic input stability, real image prediction, top-3 candidates, crop conflict detection.", "ai/ (10 tests): ")
add_bullet("Health check, route security, unauthenticated redirects, admin permissions, CSRF.", "api/ (14 tests): ")
add_bullet("Idempotent schema initialization, CRUD operations.", "database/ (2 tests): ")
add_bullet("Full e2e analysis pipeline, camera capture workflow, crop conflict workflow, invalid upload rejection.", "integration/ (4 tests): ")
add_bullet("Salted password hashing, blockchain mining & repair, AVI score bounds, Laplacian blur & HSV foliar filters.", "unit/ (22 tests): ")

# Section 19
add_heading_1("19. Installation and Startup Instructions")
add_body("Step-by-step local startup procedure on Windows:")
add_code_block("""# 1. Open PowerShell and navigate to project root
cd C:\\PRJ-530

# 2. Activate virtual environment
.\\.venv\\Scripts\\Activate.ps1

# 3. Verify dependencies
python -m pip install -r requirements.txt

# 4. Initialize database (idempotent)
python database/init_db.py

# 5. Execute automated test suite
python -m pytest

# 6. Launch web server
python run.py
# Access application at: http://127.0.0.1:5000""")

# Section 20
add_heading_1("20. Common Errors and Troubleshooting")
add_bullet("Occurs if .\\.venv\\Scripts\\Activate.ps1 was not run. Solution: Run with .\\.venv\\Scripts\\python.exe directly.", "1. ModuleNotFoundError: No module named 'torch': ")
add_bullet("Caused by missing pythonpath in older pytest. Solution: Ensure pytest.ini contains 'pythonpath = .'.", "2. PyTest Import / Collection Failure: ")
add_bullet("Port 5000 in use by another service. Solution: Set environment variable $env:PORT=5001 before running run.py.", "3. Port 5000 Already in Use: ")
add_bullet("Browser requires HTTPS or localhost for camera access. Solution: Use http://127.0.0.1:5000 rather than network IP, or use file upload mode.", "4. WebRTC Camera Stream Inactive: ")

# Section 21
add_heading_1("21. Current Limitations")
add_bullet("Model was fine-tuned on PlantVillage images photographed against paper backdrops. Heavy in-field dirt splatters or complex background canopies can elevate predictive entropy.", "1. Controlled Photography Bias: ")
add_bullet("Desktop laptops lacking secondary cameras cannot capture rear-facing foliage directly; they gracefully fall back to primary webcam or file upload.", "2. Hardware Dependencies: ")
add_bullet("AVI is an epidemiological decision-support heuristic, not a certified physical harvest scale.", "3. Heuristic Vulnerability Score: ")
add_bullet("The audit ledger is a local hash-chained database ledger. It does not provide decentralized Byzantine consensus across independent network nodes.", "4. Local Ledger Scope: ")

# Section 22
add_heading_1("22. Future Improvements")
add_bullet("Conduct multi-season field trials with certified Krishi Vigyan Kendra (KVK) extension officers to validate real-world generalizability.", "1. Live In-Field Pilot Trials: ")
add_bullet("Apply Post-Training Quantization (PTQ) to convert weights to INT8, enabling 4x smaller mobile deployment on PyTorch Mobile.", "2. Mobile Edge Quantization: ")
add_bullet("Execute MULTI_CROP_EXPANSION_GUIDE.md to integrate Rice, Wheat, Cotton, and Sugarcane datasets.", "3. Multi-Crop Expansion: ")
add_bullet("Connect regional meteorological IoT weather stations to ingest live foliar wetness and temperature telemetry directly.", "4. In-Situ Microclimate Telemetry: ")

# Section 23
add_heading_1("23. Glossary of Technical Terms")
add_bullet("A mathematical function that converts arbitrary real-valued numbers (logits) into a probability distribution summing to 1.0.", "Softmax: ")
add_bullet("A post-hoc calibration technique that divides raw logits by a learned scalar T > 0 before softmax to curb overconfident probability predictions.", "Temperature Scaling: ")
add_bullet("An information-theoretic metric measuring ambiguity or uncertainty across class probabilities.", "Predictive Shannon Entropy: ")
add_bullet("A convolution that applies an independent spatial filter per channel, decoupling spatial filtering from channel mixing.", "Depthwise Separable Convolution: ")
add_bullet("A computational index (0 to 100) synthesizing disease severity, phenological sink vulnerability, and microclimatic stresses.", "Agronomic Vulnerability Index (AVI): ")
add_bullet("A 256-bit cryptographic hash function that produces a unique, deterministic 64-character hexadecimal digest for any input.", "SHA-256: ")
add_bullet("Security pattern ensuring farmers can only access or delete their own diagnostic records.", "Tenant Ownership Isolation: ")

# Section 24
add_heading_1("24. Important Code Excerpts with Explanations")
add_heading_2("Excerpt A: KrishiCropNet Classifier Head (`ai/models/crop_net.py`)")
add_code_block("""in_features = self.backbone.classifier[1].in_features # 1280
self.backbone.classifier = nn.Sequential(
    nn.Dropout(p=0.2),
    nn.Linear(in_features, 128),
    nn.ReLU(inplace=True),
    nn.Dropout(p=0.2),
    nn.Linear(128, num_classes) # 14 classes
)""")
add_body("Explanation: Replaces the ImageNet 1,000-class classifier with a 2-stage linear projection. Dropout (0.2) prevents co-adaptation of features; the intermediate 128-dimensional layer compresses features before final 14-class prediction.")

add_heading_2("Excerpt B: Laplacian Blur Variance (`ai/inference/image_validator.py`)")
add_code_block("""def calculate_blur_variance(pil_image):
    gray = pil_image.convert("L")
    tensor = to_tensor(gray).unsqueeze(0)
    with torch.no_grad():
        lap = F.conv2d(tensor, _LAPLACIAN_KERNEL)
        var = lap.var().item()
    return float(var)""")
add_body("Explanation: Convolves a discrete 3x3 Laplacian operator over the grayscale tensor to detect spatial edge discontinuities. Blurred images lack sharp edges and yield a variance below the 0.00015 threshold.")

add_heading_2("Excerpt C: Proof-of-Work Block Mining (`backend/app/services/blockchain_service.py`)")
add_code_block("""target_prefix = "0" * self.difficulty # '00'
nonce = 0
block_hash = self.calculate_hash(new_index, new_timestamp, data_json, previous_hash, nonce)
while not block_hash.startswith(target_prefix):
    nonce += 1
    block_hash = self.calculate_hash(new_index, new_timestamp, data_json, previous_hash, nonce)""")
add_body("Explanation: Implements computational Proof-of-Work by requiring block hashes to begin with '00'. Changing any byte of diagnostic data invalidates the hash and requires re-mining.")

# Section 25
add_heading_1("25. What I Should and Should Not Claim in a Viva")
add_table_data(
    ["Topic", "What You Should NOT Claim (Refuted / Dangerous)", "What You MUST Defend (Verified Fact)"],
    [
        ["Yield Loss", "'The model accurately predicts the farmer's harvest yield loss.'", "The system calculates an Agronomic Vulnerability Index (0-100) as a literature-grounded decision-support heuristic."],
        ["Blockchain", "'We built a decentralized public blockchain network like Bitcoin.'", "We implemented an application-level SHA-256 hash-chained audit ledger with Proof-of-Work for local tamper evidence."],
        ["Confidence", "'High softmax confidence means the AI is guaranteed to be correct.'", "Confidence is a probability score, not accuracy. We applied temperature scaling (T*=0.9162) to curb overconfidence."],
        ["Chemicals", "'Our app prescribes synthetic chemical sprays directly to farmers.'", "The app provides educational IPM guidance with safety thresholds and PPE, strictly adhering to pesticide regulatory labels."],
        ["Field Trials", "'The system has been fully validated in commercial farm trials.'", "The model was evaluated on 350 held-out real photographs (98.57% accuracy); in-field live trials represent future work."],
        ["Hardware", "'We built drones and IoT soil sensors for this project.'", "The project is strictly a software intelligence platform focusing on computer vision calibration, API security, and provenance."]
    ],
    [1.2, 2.6, 2.7]
)

doc.save(OUT_PATH)
print(f"[Success] Generated Complete Student Learning Guide at: {OUT_PATH}")
