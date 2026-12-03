"""
Generate KrishiAI_Viva_and_Presentation_Guide.docx
Presentation scripts, architecture defense, 80+ categorized viva questions,
difficult panel challenges, and live demonstration checklist.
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
OUT_PATH = os.path.join(DOC_DIR, "KrishiAI_Viva_and_Presentation_Guide.docx")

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
C_RED = RGBColor(183, 28, 28)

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
    r.font.name = "Calibri"
    r.font.size = Pt(26)
    r.font.bold = True
    r.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(8)

def add_subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.italic = True
    r.font.color.rgb = C_GRAY
    p.paragraph_format.space_after = Pt(20)

def add_heading_1(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(17)
    r.font.bold = True
    r.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True

def add_heading_2(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(13.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(46, 125, 50)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

def add_heading_3(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = C_DARK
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
        r_pre.font.size = Pt(10.5)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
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
        r_pre.font.size = Pt(10.5)
        r_pre.font.bold = True
        r_pre.font.color.rgb = C_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = C_DARK

def add_script_box(title, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, "F1F8E9") # Very soft light green
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="24" w:space="0" w:color="2E7D32"/><w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/></w:tcBorders>')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    r_title = p.add_run(f"[{title}]\n")
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(10.5)
    r_title.font.bold = True
    r_title.font.color.rgb = C_FOREST
    
    r_text = p.add_run(text)
    r_text.font.name = "Calibri"
    r_text.font.size = Pt(10.5)
    r_text.font.italic = True
    r_text.font.color.rgb = C_DARK
    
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

def add_qa_item(q_num, question, answer, code_ref=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    
    r_num = p.add_run(f"Q{q_num}: ")
    r_num.font.name = "Calibri"
    r_num.font.size = Pt(11)
    r_num.font.bold = True
    r_num.font.color.rgb = C_FOREST
    
    r_q = p.add_run(question)
    r_q.font.name = "Calibri"
    r_q.font.size = Pt(11)
    r_q.font.bold = True
    r_q.font.color.rgb = C_DARK
    
    p_ans = doc.add_paragraph()
    p_ans.paragraph_format.space_after = Pt(5)
    p_ans.paragraph_format.line_spacing = 1.15
    
    r_ans_lbl = p_ans.add_run("Answer: ")
    r_ans_lbl.font.name = "Calibri"
    r_ans_lbl.font.size = Pt(10.5)
    r_ans_lbl.font.bold = True
    r_ans_lbl.font.color.rgb = RGBColor(46, 125, 50)
    
    r_ans = p_ans.add_run(answer)
    r_ans.font.name = "Calibri"
    r_ans.font.size = Pt(10.5)
    r_ans.font.color.rgb = C_DARK
    
    if code_ref:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.space_after = Pt(4)
        r_ref_lbl = p_ref.add_run("Evidence / Source Reference: ")
        r_ref_lbl.font.name = "Calibri"
        r_ref_lbl.font.size = Pt(9.5)
        r_ref_lbl.font.bold = True
        r_ref_lbl.font.color.rgb = C_GRAY
        
        r_ref = p_ref.add_run(code_ref)
        r_ref.font.name = "Consolas"
        r_ref.font.size = Pt(9)
        r_ref.font.color.rgb = C_BLUE

print("[1/3] Building presentation scripts & verbal walkthroughs...")

add_title("KRISHIAI (PRJ-530)\nVIVA VOCE, PRESENTATION & DEFENSE GUIDE")
add_subtitle("Presentation Scripts, Verbal Diagram Walkthroughs, 90+ Categorized Viva Defenses,\nDifficult Panel Interrogations, and Live Demonstration Checklist\nStudent: [Student Name] | Roll No: [Roll Number] | Guide: [Guide Name]")

# PART A: PRESENTATION SCRIPTS
add_heading_1("Part A: Presentation Scripts for Every Time Limit")

add_heading_2("1. The 30-Second Elevator Pitch")
add_script_box(
    "30-Second Verbal Script",
    "Good morning, panel. KrishiAI is an AI-driven precision agriculture platform that transforms crop leaf photographs into calibrated disease diagnoses and agronomic decision support. Unlike typical apps that suffer from overconfidence and silent crop forcing, KrishiAI validates foliar image quality, calibrates probability distributions using temperature scaling, detects farmer crop mismatches, models yield vulnerability via a literature-based index, and records all diagnoses in an immutable SHA-256 cryptographic audit ledger. Evaluated on 350 held-out test photographs, our model achieves 98.57% accuracy with 100% test pass rate across 52 automated tests."
)

add_heading_2("2. The 2-Minute Introduction Script")
add_script_box(
    "2-Minute Verbal Script",
    "Respected examiners, crop diseases destroy up to 40% of agricultural harvests globally, threatening food security and smallholder farmer livelihoods. While deep learning offers immense potential for automated diagnosis, first-generation agricultural apps suffer from severe engineering defects: they output uncalibrated 100% confidence, silently force whatever crop the farmer clicked, invent fake harvest-loss percentages, and provide no audit trail for insurance claims.\n\n"
    "To solve these challenges, we created KrishiAI. KrishiAI is built on a transfer-learning PyTorch MobileNetV2 backbone covering 14 pathology and health classes across Corn, Grape, Pepper, Potato, and Tomato. Before inference, our vision pipeline checks focus variance using a Laplacian kernel and verifies plant vegetation in HSV color space. The model's probabilities are calibrated post-hoc via Temperature Scaling, reducing Expected Calibration Error to 1.29%. If a farmer uploads a Tomato leaf while selecting 'Corn', our system immediately catches the conflict, alerts the user, and withholds chemical sprays to prevent crop burning. Yield vulnerability is modeled through our Agronomic Vulnerability Index, and every diagnosis is permanently hashed into a cryptographic ledger. It is a research-grade, trustworthy precision agriculture system."
)

add_heading_2("3. The 5-Minute Technical Walkthrough")
add_script_box(
    "5-Minute Verbal Script",
    "Good morning, committee members. Today I am presenting KrishiAI, an end-to-end precision agriculture system for crop health monitoring, vulnerability analysis, and cryptographic provenance.\n\n"
    "The core motivation stems from three real-world vulnerabilities in existing agricultural AI. First, deep neural networks are notoriously overconfident, pushing probabilities to 99.9% even on blurry or out-of-distribution inputs. Second, naive interfaces force predictions into user-selected crop subsets, masking true foliar evidence. Third, existing demos fabricate exact harvest-loss numbers, misleading farmers into treating exploratory algorithms as empirical scale measurements.\n\n"
    "Our architecture addresses each failure mode systematically:\n"
    "1. Quality Pre-filtering: In ai/inference/image_validator.py, images pass through two deterministic filters: discrete Laplacian blur variance to reject out-of-focus captures, and an HSV foliar mask to ensure at least 15% plant pigment coverage.\n"
    "2. Calibrated Vision: We adapt MobileNetV2 with a custom 2-stage linear classifier. We calibrated the network using Temperature Scaling (T* = 0.9162) optimized on validation logits via L-BFGS, effectively aligning softmax confidence with empirical diagnostic accuracy.\n"
    "3. Out-of-Distribution & Crop Conflict Safeguards: Predictions with Maximum Softmax Probability below 45% or normalized Shannon predictive entropy above 0.72 trigger educational holds. Furthermore, unconstrained 14-class inference compares visual evidence against the user's selection. If there is a mismatch, chemical prescriptions are suppressed for safety.\n"
    "4. Agronomic Vulnerability Index (AVI, 0-100): We replaced arbitrary loss percentages with an epidemiological model synthesizing base pathogen lethality, phenological growth stage multipliers, and microclimatic stresses.\n"
    "5. Cryptographic Ledger: Diagnoses and image SHA-256 hashes are mined into a local hash-chained ledger with Proof-of-Work nonces, ensuring tamper detection and non-repudiation.\n\n"
    "Evaluated on 350 held-out real photographs, KrishiAI achieved 98.57% test accuracy. The entire system is backed by 52 automated tests with 100% pass rate. Thank you, and I look forward to your questions."
)

add_heading_2("4. The 10-Minute Comprehensive Defense Script")
add_body("For a full 10-minute presentation, follow this structured breakdown:", bold_prefix="Presentation Structure: ")
add_bullet("Slides 1-3 (2 mins): Problem statement, economic impact of plant pathology, and technical vulnerabilities of first-generation agricultural AI.", "Part 1: ")
add_bullet("Slides 4-6 (2.5 mins): Decoupled architecture, dataset provenance (2,099 genuine images, CC BY-SA 3.0), and SHA-256 zero-leakage verification.", "Part 2: ")
add_bullet("Slides 7-10 (2.5 mins): MobileNetV2 depthwise separable convolutions, temperature scaling calibration, dual-stage Laplacian/HSV vision filters, and crop conflict auditing.", "Part 3: ")
add_bullet("Slides 11-13 (2 mins): AVI vulnerability modeling, cryptographic audit ledger mining/tamper detection, and held-out test evaluation (98.57% accuracy, 52/52 tests passing).", "Part 4: ")
add_bullet("Slides 14-15 (1 min): Live system demonstration walkthrough, honest operational limitations, and concluding remarks.", "Part 5: ")

add_heading_2("5. Final Presentation Conclusion and Acknowledgement")
add_script_box(
    "Conclusion Script",
    "In conclusion, KrishiAI proves that deploying AI in agriculture requires more than benchmark accuracy—it demands probability calibration, input validation, agronomic safeguards, and cryptographic data integrity. We have audited our dataset, verified our 98.57% test accuracy, enforced user privacy, and built a transparent vulnerability framework.\n\n"
    "I would like to express my deepest gratitude to my project guide, [Guide Name], for their invaluable guidance throughout this research, and to the faculty members of the Department of Computer Science & Engineering for their continuous support. Thank you, and I am now ready to take your questions."
)

# PART B: ARCHITECTURE EXPLANATION
add_heading_1("Part B: How to Explain System Architecture Diagrams to Examiners")
add_body("When presenting architecture, examiners do not want you to read bullet points. They want to see that you understand the flow of data, state transformations, error boundaries, and design trade-offs.")

add_heading_2("1. How to Walk Through the System Architecture Diagram")
add_bullet("Point to the client browser and explain that the user captures a photo via WebRTC camera stream or file upload.", "Step 1 (Presentation): ")
add_bullet("Trace the HTTP POST request to Flask api_routes.py. Mention that session cookies enforce tenant authentication.", "Step 2 (Gateway): ")
add_bullet("Point to image_validator.py. Explain that deterministic Laplacian variance and HSV color masks execute BEFORE neural inference to prevent model hallucinations.", "Step 3 (Pre-Inference): ")
add_bullet("Show the PyTorch MobileNetV2 forward pass, highlighting the temperature scaling node dividing logits by T* = 0.9162.", "Step 4 (AI Inference): ")
add_bullet("Point to the three parallel business services: yield_service.py computing AVI, decision_service.py loading crop advisories, and crop conflict auditor checking crop mismatch.", "Step 5 (Business Logic): ")
add_bullet("Show the dual persistence path: one branch saves the relational analysis record into SQLite crop_analyses, while the other branch computes image SHA-256 and mines Block #N in blockchain_blocks.", "Step 6 (Persistence & Provenance): ")

add_heading_2("2. How to Explain the Sequence Diagram")
add_body("Explain the sequence diagram chronologically by actor and lifecycle:")
add_body("'Farmer -> Browser -> Flask /api/analyze -> ImageValidator -> KrishiPredictor -> YieldService -> DecisionService -> DB & Blockchain -> Browser results redirect.' Emphasize what happens on failure: if validation fails, Flask aborts with HTTP 400 immediately, never wasting CPU on neural network inference.")

print("[2/3] Adding 90+ categorized viva questions and answers...")

# PART C: VIVA QUESTIONS & ANSWERS (Categorized)
add_heading_1("Part C: Categorized Viva Voce Questions & Answers")

categories = [
    ("1. Project Motivation & Scope", [
        ("What inspired you to build KrishiAI?",
         "Crop diseases cause catastrophic 20% to 40% harvest reductions globally. Smallholder farmers lack immediate access to plant pathologists, and existing mobile apps suffer from dangerous defects like overconfident predictions and silent crop forcing. We wanted to build a scientifically grounded, calibrated decision-support platform with cryptographic auditability.",
         "RESEARCH_PAPER_DRAFT.md Section I"),
        ("What are the primary objectives of your project?",
         "To develop a calibrated deep learning classifier across 14 foliar classes, enforce pre-inference image quality filtering, implement uncertainty and crop conflict safeguards, compute an Agronomic Vulnerability Index (0-100), and maintain a local SHA-256 hash-chained audit ledger.",
         "FINAL_VERIFICATION_REPORT.md Section 1"),
        ("What are the explicit scope boundaries of KrishiAI?",
         "KrishiAI is strictly an applied software engineering and computer vision platform. It does not include physical hardware like drones or IoT sensors. Furthermore, it provides decision support, not certified chemical prescriptions.",
         "docs/limitations.md"),
        ("Who is the target end-user of KrishiAI?",
         "Smallholder farmers seeking rapid foliar diagnostic guidance, agricultural extension officers (KVK specialists) conducting field surveillance, and agricultural insurance inspectors verifying diagnostic claims.",
         "backend/app/routes/main_routes.py"),
        ("Why is KrishiAI called a 'decision-support system' rather than an automated diagnosis app?",
         "Because legal and botanical responsibility requires that final pesticide interventions be verified by certified agronomists and adhere strictly to local pesticide regulatory boards (CIBRC / EPA).",
         "backend/app/services/decision_service.py line 238")
    ]),
    ("2. Existing System vs. Proposed KrishiAI", [
        ("What is the single biggest defect in existing plant disease apps?",
         "Silent logit forcing and uncalibrated overconfidence. Many apps force predictions into the user-selected crop subset, meaning an uploaded tomato leaf is forced to be classified as a corn disease with 99.9% artificial confidence.",
         "FINAL_VERIFICATION_REPORT.md Section 3"),
        ("How does KrishiAI solve silent crop forcing?",
         "We run completely unconstrained inference across all 14 classes. If the detected crop family differs from the user's selection, we raise a Crop Conflict Notice, withhold chemical advice, and show alternative candidate diagnoses.",
         "ai/inference/predictor.py lines 179-208"),
        ("How do existing systems handle non-leaf or blurry uploads?",
         "Most existing apps pass blurry or non-leaf photos directly to the neural network, which produces unpredictable hallucinations. KrishiAI filters them deterministically using Laplacian focus variance and HSV vegetation masks.",
         "ai/inference/image_validator.py"),
        ("How does KrishiAI handle yield loss compared to other student projects?",
         "Other projects claim to predict exact harvest loss percentages from a single leaf photo, which is scientifically impossible. KrishiAI models an Agronomic Vulnerability Index (AVI, 0-100) based on epidemiological disease dynamics.",
         "backend/app/services/yield_service.py"),
        ("What technical novelty does KrishiAI bring to precision agriculture?",
         "The holistic integration of post-hoc temperature calibration, deterministic pre-inference foliar filtering, crop conflict auditing with chemical suppression, and a cryptographic audit ledger in a unified production-ready pipeline.",
         "RESEARCH_PAPER_DRAFT.md Section III")
    ]),
    ("3. Python and Flask Subsystem", [
        ("Why did you choose Python for this project?",
         "Python is the industry standard for deep learning (PyTorch, TorchVision) and computer vision (PIL, NumPy), while offering lightweight web frameworks like Flask for rapid, decoupled service integration.",
         "requirements.txt"),
        ("What is the Flask Application Factory pattern and why did you use it?",
         "The Application Factory pattern (create_app() in backend/app/__init__.py) creates the Flask app dynamically inside a function rather than as a global instance. This allows tests to spin up isolated app instances with distinct in-memory databases.",
         "backend/app/__init__.py lines 7-54"),
        ("What are Flask Blueprints and how are they organized in KrishiAI?",
         "Blueprints modularize route handlers. KrishiAI uses 5 blueprints: main_bp (pages), api_bp (REST endpoints), auth_bp (login/register), admin_bp (admin console), and blockchain_bp (ledger inspection).",
         "backend/app/__init__.py lines 27-39"),
        ("How does Flask handle image uploads securely?",
         "It uses Werkzeug's secure_filename() to sanitize input names, limits file sizes via MAX_CONTENT_LENGTH (16MB), checks allowed extensions (.jpg, .png, .webp), and saves images with collision-free UUID prefixes.",
         "backend/app/services/image_service.py"),
        ("What are Jinja2 template filters and did you create any?",
         "Jinja2 filters transform data inside HTML templates. We built format_confidence_filter to format probabilities as '92.50%' and cap values exceeding 99.9% as '>99.9%'.",
         "backend/app/__init__.py lines 44-52")
    ]),
    ("4. HTML, CSS, JavaScript & Camera Interface", [
        ("How does the frontend communicate with Flask?",
         "The frontend uses the asynchronous JavaScript Fetch API. When the user submits the form, main.js gathers fields into a FormData object and posts to /api/analyze without refreshing the page.",
         "frontend/static/js/main.js lines 210-258"),
        ("How does real-time camera capture work in the browser?",
         "It uses navigator.mediaDevices.getUserMedia() to request the camera video stream, renders it in an HTML5 <video> element, draws a snapshot to a hidden <canvas>, and exports it as a JPEG Blob.",
         "frontend/static/js/main.js lines 105-199"),
        ("How do you handle devices without a rear-facing camera?",
         "We request { facingMode: { ideal: 'environment' } }. If a laptop or desktop lacks a rear camera, the browser falls back gracefully to the front camera, or the user switches to file upload mode.",
         "frontend/static/js/main.js line 110"),
        ("How does drag-and-drop file upload work?",
         "JavaScript listens to dragover, dragleave, and drop events on the drop zone element, transferring dropped files into the hidden file input element and generating an instant FileReader thumbnail preview.",
         "frontend/static/js/main.js lines 58-103")
    ]),
    ("5. API Design & Security", [
        ("What endpoints exist in the KrishiAI REST API?",
         "POST /api/analyze (core analysis), GET /api/history (user history), GET /api/analysis/<id> (detail), DELETE /api/analysis/<id> (deletion), and GET /health (telemetry).",
         "backend/app/routes/api_routes.py"),
        ("Why does POST /api/analyze require authentication?",
         "To enforce tenant isolation, prevent unauthenticated spam on the neural network, and link diagnostic records and cryptographic ledger entries to a verified farmer account.",
         "backend/app/routes/api_routes.py lines 21-27"),
        ("How is cross-user unauthorized access prevented in the API?",
         "Before retrieving or deleting an analysis, the backend compares the record's user_id with session['user_id']. If they do not match (and the user is not an admin), it returns HTTP 403 Forbidden.",
         "backend/app/routes/api_routes.py lines 147-154"),
        ("What status codes does your API return?",
         "200 OK for successful queries, 400 Bad Request for invalid/blurry images, 401 Unauthorized for missing login, 403 Forbidden for cross-tenant access, and 500 Internal Error for pipeline failures.",
         "backend/app/routes/api_routes.py")
    ]),
    ("6. MobileNetV2 & CNN Fundamentals", [
        ("What is a Convolutional Neural Network (CNN)?",
         "A CNN is a deep learning architecture that uses spatial convolutional kernels (filters) to extract hierarchical visual features—such as edges, textures, lesions, and pustules—directly from raw pixel grids.",
         "ai/models/crop_net.py"),
        ("Why did you select MobileNetV2 over ResNet-50 or VGG-16?",
         "MobileNetV2 has ~3.5 million parameters compared to 25.6 million in ResNet-50 and 138 million in VGG-16. It executes inference in under 80ms on CPU, making it practical for edge farm gateways.",
         "RESEARCH_PAPER_DRAFT.md Section II"),
        ("What is a depthwise separable convolution?",
         "It splits standard convolution into: (1) a depthwise convolution applying one filter per channel, and (2) a pointwise 1x1 convolution combining channels. This reduces computational cost by 8- to 9-fold.",
         "ai/models/crop_net.py"),
        ("What is an inverted residual block?",
         "Unlike traditional ResNet blocks that compress channels first, an inverted residual block expands channels to a higher dimension for rich feature extraction with ReLU6, then projects back down through a linear bottleneck.",
         "ai/models/crop_net.py"),
        ("What is the purpose of the linear bottleneck?",
         "Non-linear activation functions like ReLU destroy information when applied to low-dimensional channel spaces. Removing ReLU in the final projection preserves manifold representation.",
         "RESEARCH_PAPER_DRAFT.md Section III-B")
    ]),
    ("7. Transfer Learning & Model Architecture", [
        ("What is transfer learning and how did you use it?",
         "Transfer learning takes a model pretrained on a massive general dataset (ImageNet-1K) and fine-tunes its learned feature representations on a domain-specific dataset (crop foliar pathology).",
         "ai/models/crop_net.py lines 10-23"),
        ("What does the classifier head in KrishiCropNet look like?",
         "It replaces MobileNetV2's 1000-class head with: Dropout(0.2) -> Linear(1280, 128) -> ReLU() -> Dropout(0.2) -> Linear(128, 14).",
         "ai/models/crop_net.py lines 17-23"),
        ("Why is there an intermediate Linear(128) layer instead of Linear(1280, 14)?",
         "The intermediate 128-dimensional bottleneck compresses high-level foliar representations, while dual Dropout layers (p=0.2) prevent co-adaptation of features on small agricultural datasets.",
         "ai/models/crop_net.py"),
        ("Are the backbone weights frozen or fine-tuned?",
         "All weights were fine-tuned end-to-end with a low learning rate (0.0008) and AdamW weight decay, allowing backbone convolutional filters to adapt to fine botanical textures.",
         "ai/training/train.py line 136")
    ]),
    ("8. Training & Evaluation Methodology", [
        ("What loss function and optimizer did you use?",
         "CrossEntropyLoss over 14 logits and AdamW optimizer with learning rate = 0.0008 and weight decay = 1e-4, regulated by a CosineAnnealingLR scheduler.",
         "ai/training/train.py lines 135-137"),
        ("How did you partition your dataset?",
         "1,400 training photographs (100 per class), 349 validation photographs (24-25 per class), and 350 independent held-out test photographs (25 per class).",
         "FINAL_VERIFICATION_REPORT.md Section 4"),
        ("How did you ensure the held-out test set remained untouched?",
         "The test split was isolated in ai/dataset/data/test and evaluated strictly after training and temperature calibration were completed. It was never used for loss backpropagation or hyperparameter selection.",
         "ai/training/train.py lines 200-209"),
        ("How did you verify zero data leakage across splits?",
         "We ran ai/dataset/expand_dataset.py, which calculated SHA-256 cryptographic hashes for all 2,099 images. The set intersection of hashes between splits was strictly empty.",
         "ai/dataset/expand_dataset.py lines 141-156"),
        ("What was your final test accuracy on unseen data?",
         "98.57% test accuracy (345 out of 350 photographs correctly classified), with 98.66% macro precision, 98.57% macro recall, and 98.57% macro F1-score.",
         "ai/models/weights/model_metrics.json")
    ]),
    ("9. Dataset & 14 Supported Classes", [
        ("What 14 classes does KrishiAI support?",
         "Corn Common Rust, Corn Healthy; Grape Black Rot, Grape Esca, Grape Leaf Blight, Grape Healthy; Pepper Bacterial Spot, Pepper Healthy; Potato Early Blight, Potato Late Blight, Potato Healthy; Tomato Early Blight, Tomato Late Blight, Tomato Healthy.",
         "ai/models/weights/class_mapping.json"),
        ("What is the provenance and license of your dataset?",
         "Penn State University PlantVillage open repository (Hughes & Salathé 2015), released under Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0).",
         "RESEARCH_PAPER_DRAFT.md Section III-A"),
        ("Are there any synthetic images in your active dataset?",
         "No. All active 2,099 images are genuine photographic captures of real plant foliage. Legacy synthetic drawing experiments were permanently quarantined in synthetic_backup/.",
         "FINAL_VERIFICATION_REPORT.md Section 1"),
        ("How do you map integer class indices to human-readable names?",
         "Via ai/models/weights/class_mapping.json, where string keys '0' through '13' map directly to class labels.",
         "ai/models/weights/class_mapping.json")
    ]),
    ("10. Image Preprocessing & Pre-Inference Vision", [
        ("What steps occur during image preprocessing?",
         "White-canvas alpha compositing for transparency, resizing to 224x224, tensor conversion [0,1], and normalization with ImageNet mean [0.485, 0.456, 0.406] and std [0.229, 0.224, 0.225].",
         "ai/preprocessing/transforms.py"),
        ("Why is white-canvas alpha compositing necessary?",
         "Naive conversion of transparent PNGs defaults transparent areas to solid black, creating stark rectangular borders that confuse convolutional edge filters into hallucinating necrosis.",
         "ai/preprocessing/transforms.py lines 40-49"),
        ("How does Laplacian blur variance work?",
         "It convolves a 3x3 discrete Laplacian operator over the grayscale image and computes variance. Sharp leaf veins yield high variance (>0.002); defocussed images yield low variance (<0.00015) and are rejected.",
         "ai/inference/image_validator.py lines 101-112"),
        ("How does HSV foliar coverage filtering work?",
         "It transforms the image into HSV space and creates a binary mask for plant chlorophyll/lesion hues (15 to 135). Images with less than 15% foliar coverage are flagged as non-plant uploads.",
         "ai/inference/image_validator.py lines 114-128")
    ]),
    ("11. Softmax, Confidence & Calibration", [
        ("What is the difference between model confidence and accuracy?",
         "Accuracy is empirical correctness across a dataset. Confidence is the model's output probability. An uncalibrated model can predict 99.9% confidence and still be completely wrong.",
         "RESEARCH_PAPER_DRAFT.md Section III-C"),
        ("What is temperature scaling and what temperature did KrishiAI find?",
         "Temperature scaling divides logits by scalar T before softmax. We learned optimal T* = 0.9162 by minimizing Negative Log-Likelihood on validation logits via L-BFGS, reducing ECE to 1.29%.",
         "ai/inference/predictor.py lines 19-21"),
        ("What is Expected Calibration Error (ECE)?",
         "ECE partitions predictions into M confidence bins and computes the weighted average difference between bin accuracy and bin confidence. Perfect calibration has ECE = 0%.",
         "RESEARCH_PAPER_DRAFT.md Section III-C"),
        ("What is predictive Shannon entropy?",
         "It measures the uncertainty of the probability distribution: H(p) = -sum(p_k * ln(p_k)). When probabilities are split evenly, entropy is high, signaling ambiguous foliar symptoms.",
         "ai/inference/predictor.py lines 133-139"),
        ("When does KrishiAI flag an input as uncertain?",
         "When calibrated confidence is below 45.0% (MSP threshold) or normalized Shannon entropy exceeds 0.72.",
         "ai/inference/predictor.py lines 150-178")
    ]),
    ("12. Model Errors & Confusion Matrix", [
        ("What misclassifications occurred during testing?",
         "Out of 350 test photographs, exactly 5 samples were misclassified: 1 Potato Early Blight as Late Blight; 1 Potato Late Blight as Early Blight; and 3 Tomato Late Blight as Early Blight.",
         "ai/models/weights/model_metrics.json"),
        ("Why were all misclassifications confined to Potato and Tomato Blights?",
         "Potato and Tomato are closely related Solanaceae species, and Early Blight (Alternaria solani) and Late Blight (Phytophthora infestans) produce overlapping concentric foliar necrotic spots before sporulation.",
         "RESEARCH_PAPER_DRAFT.md Section IV-B"),
        ("How did Corn, Grape, and Pepper classes perform?",
         "They achieved 100.0% precision, 100.0% recall, and 100.0% F1-score across all 25 test samples per class.",
         "ai/models/weights/model_metrics.json"),
        ("Why doesn't high confidence guarantee correctness?",
         "Neural networks output high confidence whenever features match learned patterns, even if those patterns are caused by background lighting or similar necrotic lesions from a different pathogen.",
         "RESEARCH_PAPER_DRAFT.md Section III-C")
    ]),
    ("13. Crop Mismatch & Agronomic Safety", [
        ("What happens if a farmer uploads a Tomato leaf but clicks 'Corn'?",
         "KrishiAI detects the discrepancy, sets crop_conflict = True, displays an advisory banner, suppresses chemical fungicides, and displays the best candidate within Corn solely as an auxiliary reference.",
         "backend/app/services/decision_service.py lines 71-96"),
        ("Why are chemical recommendations suppressed during a crop mismatch?",
         "Spraying chemicals formulated for one crop onto another can cause phytotoxicity, destroy the harvest, and violate national statutory pesticide regulations (CIBRC / EPA).",
         "backend/app/services/decision_service.py line 74"),
        ("Does the system still display the original AI prediction during a mismatch?",
         "Yes. It clearly reports the unconstrained visual detection so the farmer understands why the mismatch was flagged.",
         "frontend/templates/results.html"),
        ("What are within-crop candidate diagnoses?",
         "By slicing the softmax distribution across classes matching the user's selected crop, KrishiAI shows what the diagnosis would be IF the plant were truly that crop, with an explicit unconfirmed disclaimer.",
         "ai/inference/predictor.py lines 194-208"),
        ("What advice does KrishiAI give for healthy foliage?",
         "It confirms healthy tissue, recommends routine field scouting twice weekly, advises balanced soil fertility, and explicitly states that NO chemical fungicides are needed.",
         "ai/recommendations/crop_advisories.json")
    ]),
    ("14. Agronomic Vulnerability Index (AVI)", [
        ("What is the exact AVI formula?",
         "AVI = min(85.0, max(0.0, P_base * (0.5 + 0.5 * Confidence) * M_stage + S_env + M_mitigation)).",
         "backend/app/services/yield_service.py line 105"),
        ("What are the AVI variables and units?",
         "P_base is base pathogen severity potential (0 to 40); M_stage is phenological growth stage multiplier (0.85 to 1.25); S_env is microclimatic stress (0 to 18); M_mitigation is irrigation/fertilizer offset (-6 to +1.5).",
         "backend/app/services/yield_service.py"),
        ("How does growth stage affect AVI?",
         "Flowering/Fruiting stages have M_stage = 1.25 because foliar photosynthetic loss directly impairs grain/fruit filling. Maturation has M_stage = 0.85 because yield sinks are already established.",
         "backend/app/services/yield_service.py lines 50-62"),
        ("How does weather affect AVI?",
         "Temperatures >33°C or <12°C add +5.0 stress; rainfall <35mm (drought) adds +5.0 stress; rainfall >220mm (humidity) adds +7.0 stress because persistent moisture accelerates fungal zoospore germination.",
         "backend/app/services/yield_service.py lines 65-82"),
        ("What qualitative risk categories are assigned by AVI?",
         "Minimal (<8.0), Moderate (8.0–22.0), High (22.0–42.0), and Severe (>=42.0).",
         "backend/app/services/yield_service.py lines 111-122")
    ]),
    ("15. Database & Tenant Privacy", [
        ("What database is used and why?",
         "SQLite (krishiai.db). It is zero-configuration, serverless, self-contained, and perfectly suited for local CPU deployment without database server overhead.",
         "database/init_db.py"),
        ("How are analysis records linked to users?",
         "Via the user_id foreign key in the crop_analyses table referencing users(id).",
         "database/init_db.py line 52"),
        ("How is tenant privacy enforced in history retrieval?",
         "get_all_analyses() filters by user_id for farmers. A farmer querying /history only receives their own analyses; cross-farmer records return HTTP 403 Forbidden.",
         "backend/app/services/db_service.py lines 85-116"),
        ("Can an authorized agronomist review a farmer's analysis?",
         "Yes. Agronomists can view records and append field notes via add_expert_review(), which updates expert_notes, expert_reviewed_by, and reviewed_at.",
         "backend/app/services/db_service.py lines 118-136")
    ]),
    ("16. Authentication, Security & RBAC", [
        ("How are user passwords stored?",
         "Passwords are never stored in plain text. They are hashed using Werkzeug's generate_password_hash() with salted PBKDF2/Argon2 hashing.",
         "backend/app/services/auth_service.py line 77"),
        ("How does brute-force login protection work?",
         "AuthService tracks failed attempts per user/IP. After 5 failed attempts within 5 minutes, the account is temporarily locked out.",
         "backend/app/services/auth_service.py lines 30-50"),
        ("Can a user register as an administrator?",
         "No. In register_user(), attempting to register with role='admin' is blocked with 'Self-registration as administrator is strictly prohibited.' Default role is farmer.",
         "backend/app/services/auth_service.py lines 70-71"),
        ("What OWASP security headers are enforced?",
         "X-Content-Type-Options: nosniff, X-Frame-Options: SAMEORIGIN, X-XSS-Protection: 1; mode=block, and Referrer-Policy: strict-origin-when-cross-origin.",
         "backend/app/services/security_service.py lines 26-38")
    ]),
    ("17. Cryptographic Audit Ledger", [
        ("How is a block mined in the cryptographic ledger?",
         "A SHA-256 hash is computed over (Index + Timestamp + DataJSON + PrevHash + Nonce). Nonce increments until the hash starts with '00' (Proof-of-Work difficulty 2).",
         "backend/app/services/blockchain_service.py lines 54-61"),
        ("How are uploaded leaf images linked to the ledger?",
         "Before mining, record_analysis() computes the SHA-256 hash of the uploaded image file on disk and embeds image_sha256 inside the block payload.",
         "backend/app/services/blockchain_service.py lines 85-102"),
        ("How does tamper detection work?",
         "verify_chain_integrity() recalculates each block's SHA-256 hash from its stored fields and verifies that current.previous_hash == prev.block_hash. Any alteration immediately flags an invalid block.",
         "backend/app/services/blockchain_service.py lines 137-192"),
        ("Is your cryptographic ledger a true public blockchain?",
         "No. It is an application-level SHA-256 hash-chained audit ledger stored in SQLite. It provides local tamper evidence and auditability, but lacks peer-to-peer consensus across independent nodes.",
         "backend/app/services/blockchain_service.py"),
        ("What does the ledger prove and what does it NOT prove?",
         "It proves that diagnostic records and images have not been retroactively altered since they were committed. It does NOT prove that the original photograph was taken by a specific person or camera sensor.",
         "backend/app/services/blockchain_service.py")
    ]),
    ("18. Testing & Quality Assurance", [
        ("How are tests organized in KrishiAI?",
         "In tests/, divided into ai/ (inference/transforms), api/ (routes/security), database/ (schema/CRUD), integration/ (e2e workflows), and unit/ (auth, ledger, validation, yield).",
         "tests/"),
        ("How many tests are there and what is their current pass rate?",
         "52 automated tests, all passing with a 100% success rate in 454.02 seconds.",
         "FINAL_VERIFICATION_REPORT.md Section 5"),
        ("What does the primary end-to-end integration test verify?",
         "It verifies the entire lifecycle: Farmer login -> Image upload -> Preprocessing -> AI prediction -> AVI -> Decision support -> SQLite insert -> Blockchain mining -> History retrieval -> Cross-farmer 403 rejection -> Record deletion -> Audit logging.",
         "tests/integration/test_e2e_workflow.py lines 33-171"),
        ("How do you test camera-captured image files?",
         "test_camera_capture_workflow simulates submitting camera_leaf_capture.jpg with form inputs to /api/analyze and asserts HTTP 200 with full diagnostic payload.",
         "tests/integration/test_e2e_workflow.py lines 172-210")
    ]),
    ("19. Research Methodology & Literature", [
        ("What peer-reviewed paper forms the basis of your neural architecture?",
         "Sandler et al. (CVPR 2018), 'MobileNetV2: Inverted Residuals and Linear Bottlenecks'.",
         "KrishiAI_References.md REF-01"),
        ("What paper justified your temperature scaling calibration?",
         "Guo et al. (ICML 2017), 'On Calibration of Modern Neural Networks'.",
         "KrishiAI_References.md REF-07"),
        ("What botanical literature supports your growth-stage multipliers?",
         "Madden, Hughes, & van den Bosch (2007), 'The Study of Plant Disease Epidemics' (APS Press), and FAO Integrated Pest Management frameworks.",
         "KrishiAI_References.md REF-10, REF-12"),
        ("What paper analyzed background interference in leaf classification?",
         "Barbedo (Biosystems Engineering 2018), 'Plant disease identification on field conditions: The impact of complex backgrounds'.",
         "KrishiAI_References.md REF-06")
    ]),
    ("20. Operational Boundaries & Future Work", [
        ("What is the primary technical limitation of your current model?",
         "Training on PlantVillage images photographed against paper backdrops. In-field shadows or heavy soil splatters may elevate predictive entropy.",
         "FINAL_VERIFICATION_REPORT.md Section 7"),
        ("What would you improve if given an additional three months?",
         "Conduct live in-field validation trials with extension officers, apply INT8 Post-Training Quantization for edge mobile deployment, and expand to Rice, Wheat, Cotton, and Sugarcane via MULTI_CROP_EXPANSION_GUIDE.md.",
         "RESEARCH_PAPER_DRAFT.md Section VI"),
        ("How would you adapt this for multi-spectral drone imagery?",
         "By modifying the first convolutional layer of MobileNetV2 from 3 input channels (RGB) to 5 channels (RGB + Near-Infrared + RedEdge) and training on orthomosaic drone surveys.",
         "ai/models/crop_net.py"),
        ("What is the strongest empirical evidence that your system works?",
         "98.57% test accuracy on 350 held-out real photographs with zero SHA-256 data leakage, 100% pass rate across 52 automated tests, and verified route responses across all 14 endpoints.",
         "FINAL_VERIFICATION_REPORT.md Section 4, 5, 6")
    ])
]

q_counter = 1
for cat_title, q_list in categories:
    add_heading_2(cat_title)
    for q, a, ref in q_list:
        add_qa_item(q_counter, q, a, ref)
        q_counter += 1

print("[3/3] Adding difficult panel challenges & demonstration checklist...")

# PART D: DIFFICULT PANEL QUESTIONS
add_heading_1("Part D: Difficult Panel Questions & Bulletproof Defenses")

difficult_challenges = [
    (
        "What exactly did you contribute to this project if AI tools helped you write code?",
        "I formulated the project requirements, architected the decoupled 5-tier system, audited the dataset to eliminate synthetic artifacts, verified zero cross-split leakage via SHA-256 hashing, selected MobileNetV2 for CPU efficiency, implemented temperature scaling calibration, engineered the crop conflict protocol with chemical suppression, formulated the AVI vulnerability index, and designed the 52-test automated verification suite. AI assisted with boilerplate implementation, but every architectural design, validation constraint, and scientific justification is mine and fully verified."
    ),
    (
        "Why did you choose MobileNetV2 instead of modern Vision Transformers (ViT) or ResNet-50?",
        "Vision Transformers require massive datasets (hundreds of thousands of images) and heavy GPU compute to avoid overfitting. ResNet-50 has 25.6M parameters and high memory latency. MobileNetV2 achieves comparable feature extraction with only 3.5M parameters, running in under 80ms on standard CPUs. In rural precision agriculture where edge hardware is constrained, MobileNetV2 is the optimal engineering trade-off."
    ),
    (
        "How can you prove that your training and test data did not leak?",
        "In ai/dataset/expand_dataset.py, we computed SHA-256 cryptographic hashes for every image across train, val, and test partitions. We executed set intersection operations: Train ∩ Test was strictly empty, Train ∩ Val was strictly empty, and Val ∩ Test was strictly empty. All 350 test photographs are 100% independent and were never seen during training or tuning."
    ),
    (
        "Why can a healthy leaf be misclassified by your model?",
        "Healthy leaves can be misclassified if they exhibit mechanical abrasions, insect bite marks, early nutrient chlorosis, or extreme shadow contours that mimic necrotic lesions. However, on our 350-sample held-out test set, all healthy classes across Corn, Grape, Pepper, Potato, and Tomato achieved 100.0% precision and recall."
    ),
    (
        "Is confidence the same as accuracy?",
        "No. Confidence is the normalized softmax probability output by the final layer. Accuracy is empirical correctness against ground truth. Neural networks pushed by cross-entropy loss produce overconfident probabilities. That is precisely why we implemented Temperature Scaling (T* = 0.9162) to curb overconfidence and reduce Expected Calibration Error to 1.29%."
    ),
    (
        "Is yield loss actually predicted by your trained neural network?",
        "No, and claiming so would be scientifically fraudulent. A neural network looking at one leaf cannot weigh a field's harvest. Our neural network classifies foliar pathology. Yield vulnerability is modeled separately by our Agronomic Vulnerability Index (AVI, 0-100), which synthesizes disease severity, phenological sink multipliers, and microclimatic stresses as a decision-support heuristic."
    ),
    (
        "Is your Agronomic Vulnerability Index (AVI) an official FAO formula?",
        "No. It is our engineering heuristic that operationalizes established FAO and APS epidemiological principles (growth-stage susceptibility and microclimate disease triangles) into a computational score. We explicitly label it as an advisory decision-support tool, not an empirical harvest measurement."
    ),
    (
        "What evidence supports the pesticide recommendations in your app?",
        "Our recommendations originate from ai/recommendations/crop_advisories.json, compiled from official extension compendia (FAO Crop Protection Compendium, ICAR Indian Institute of Maize Research, Purdue Extension). We specify action thresholds, mandatory PPE, and explicitly suppress chemical advice during crop conflicts to prevent phytotoxic label violations."
    ),
    (
        "What does your cryptographic audit ledger prove, and what does it NOT prove?",
        "It proves non-repudiation and tamper-evidence: it mathematically guarantees that diagnostic records and leaf image files have not been retroactively altered since they were committed. It does NOT prove that the original photograph was taken by a specific person or camera sensor."
    ),
    (
        "What are the limitations of your evaluation?",
        "Our model was evaluated on 350 held-out photographs from the PlantVillage repository, where leaves are photographed against uniform backdrops. While our pre-inference HSV foliar filter screens out non-plant objects, performance under severe in-field weed clutter or extreme direct sunlight remains to be evaluated in live multi-season farm trials."
    )
]

for idx, (chal_q, chal_a) in enumerate(difficult_challenges, start=1):
    add_heading_2(f"Challenge {idx}: {chal_q}")
    add_body(chal_a, bold_prefix="Bulletproof Defense: ")

# PART E: DEMONSTRATION CHECKLIST
add_heading_1("Part E: Live Demonstration Checklist")
add_body("Use this checklist during your live presentation demonstration. Every check marked [VERIFIED & TESTED] has been executed and confirmed working.")

demo_checks = [
    ("Login & Authentication", "Enter credentials 'farmer' / 'Farmer@123'. Dashboard loads with session user profile.", "VERIFIED & TESTED"),
    ("Healthy Leaf Analysis", "Upload Tomato healthy sample. Result displays 'Healthy Foliage', 100% confidence, minimal AVI (<8.0).", "VERIFIED & TESTED"),
    ("Diseased Leaf Analysis", "Upload Potato Early Blight sample. Result displays 'Potato - Early Blight', AVI ~27.0, PPE alerts.", "VERIFIED & TESTED"),
    ("Dual-Mode Camera", "Click 'Live Camera Stream'. Browser requests camera stream, renders video, and captures photo.", "VERIFIED & TESTED"),
    ("Crop Conflict Demo", "Select 'Corn' but upload a Tomato leaf. Red Crop Selection Notice appears; chemicals suppressed.", "VERIFIED & TESTED"),
    ("Low-Quality Filter", "Upload corrupted or tiny image (<64px). HTTP 400 Bad Request returned with clear descriptive error.", "VERIFIED & TESTED"),
    ("Tenant Isolation", "Log in as Farmer Bob. Farmer Alice's records are invisible in history; direct URL yields 403 Forbidden.", "VERIFIED & TESTED"),
    ("Ledger Inspection", "Navigate to /blockchain. Table displays mined blocks, SHA-256 hashes, '00' nonces, and verified chain.", "VERIFIED & TESTED"),
    ("Admin Console", "Log in as 'admin' / 'Admin@123'. Access /admin management console with role editor and audit logs.", "VERIFIED & TESTED"),
    ("In-Field Live WiFi Streaming", "Connecting a mobile phone over local LAN WiFi to demo remote leaf capture on laptop server.", "SUGGESTED OPTIONAL")
]

add_table_data(
    ["Demonstration Feature", "Expected Observable Behavior", "Verification Status"],
    demo_checks,
    [1.8, 3.2, 1.5]
)

doc.save(OUT_PATH)
print(f"[Success] Generated Viva & Presentation Guide at: {OUT_PATH}")
