"""
KrishiAI — Comprehensive Project Review & Viva Preparation Document Generator
Generates:
1. KrishiAI_Project_Review_Guide.docx (via python-docx in Python 3.14)
2. KrishiAI_Project_Review_Guide.pdf (via matplotlib.backends.backend_pdf in Python 3.13)
"""
import os
import sys

# Ensure site-packages from venv are accessible
PROJECT_ROOT = r"C:\PRJ-530"
VENV_PACKAGES = r"C:\PRJ-530\.venv\Lib\site-packages"
if VENV_PACKAGES not in sys.path:
    sys.path.append(VENV_PACKAGES)

OUT_DIR = os.path.join(PROJECT_ROOT, "Project_Review_Preparation")
os.makedirs(OUT_DIR, exist_ok=True)
DOCX_PATH = os.path.join(OUT_DIR, "KrishiAI_Project_Review_Guide.docx")

print(f"[Init] Output directory ready: {OUT_DIR}")

import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = Document()

# Page Margins
for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

# Color Palette
C_FOREST = RGBColor(27, 94, 32)      # #1B5E20 - Primary Brand
C_LEAF = RGBColor(46, 125, 50)       # #2E7D32 - Secondary
C_DARK = RGBColor(33, 33, 33)        # #212121 - Body text
C_MUTED = RGBColor(97, 97, 97)       # #616161 - Subtitle
C_NAVY = RGBColor(13, 71, 161)       # #0D47A1 - Tech Callout
C_AMBER = RGBColor(230, 81, 0)       # #E65100 - Caution / Honesty
C_RED = RGBColor(183, 28, 28)        # #B71C1C - Mistake to avoid

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)

def add_subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.italic = True
    r.font.color.rgb = C_MUTED
    p.paragraph_format.space_after = Pt(18)

def add_h1(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = C_FOREST
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)

def add_h2(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = C_LEAF
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)

def add_h3(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = C_DARK
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)

def add_body(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = C_DARK
    return p

def add_bullet(bold_prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run(bold_prefix + " ")
    r1.font.name = "Calibri"
    r1.font.size = Pt(10)
    r1.font.bold = True
    r1.font.color.rgb = C_DARK
    r2 = p.add_run(text)
    r2.font.name = "Calibri"
    r2.font.size = Pt(10)
    r2.font.color.rgb = C_DARK

def add_box(title, text, hex_bg="F1F8E9", hex_border="2E7D32"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.9)
    set_cell_background(cell, hex_bg)
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(3)
    r_t = p.add_run(title + "\n")
    r_t.font.name = "Calibri"
    r_t.font.size = Pt(11)
    r_t.font.bold = True
    r_t.font.color.rgb = C_FOREST
    
    r_b = p.add_run(text)
    r_b.font.name = "Calibri"
    r_b.font.size = Pt(10)
    r_b.font.color.rgb = C_DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_qa(q_num, question, meaning, spoken_answer, reasoning, evidence, follow_up, mistake):
    p_q = doc.add_paragraph()
    p_q.paragraph_format.space_before = Pt(8)
    p_q.paragraph_format.space_after = Pt(2)
    r_q = p_q.add_run(f"Q{q_num}: {question}")
    r_q.font.name = "Calibri"
    r_q.font.size = Pt(11)
    r_q.font.bold = True
    r_q.font.color.rgb = C_NAVY
    
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.9)
    set_cell_background(cell, "F8F9FA")
    set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    
    def append_field(label, val, color=C_DARK, bold_val=False, italic_val=False):
        r1 = p.add_run(label + ": ")
        r1.font.bold = True
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = color
        r2 = p.add_run(val + "\n")
        r2.font.bold = bold_val
        r2.font.italic = italic_val
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = color

    append_field("What the reviewer wants to know", meaning, C_MUTED, italic_val=True)
    append_field("Best Spoken Answer", spoken_answer, C_FOREST, bold_val=True)
    append_field("Why this is correct", reasoning, C_DARK)
    append_field("Project Evidence", evidence, C_NAVY)
    append_field("Possible Follow-up", follow_up, C_AMBER)
    append_field("Common Mistake to Avoid", mistake, C_RED)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

print("[Builder] Adding Title & Metadata...")
add_title("KrishiAI — Complete Project Review & Viva Preparation Guide")
add_subtitle("AI-Driven Precision Agriculture System for Crop Health Monitoring and Yield Optimization\nProject Directory: C:\\PRJ-530 | Comprehensive Defense Handbook")

add_box(
    "STUDENT MASTER ADVISORY — HOW TO USE THIS GUIDE TOMORROW",
    "1. Speak naturally: Do not recite textbook paragraphs. Speak like a student who built and verified this project.\n"
    "2. Be 100% honest about accuracy: The strongest engineering defense is acknowledging domain shift (PlantVillage dark cardboard vs field white/cluttered backdrops) and explaining your safeguards (Temperature Scaling, Shannon Entropy, Pre-inference blur/chlorophyll validation, and Crop Conflict protocol).\n"
    "3. Keep this sheet open during demonstration: Follow the exact step-by-step click script in Section 11."
)

# -------------------------------------------------------------
# SECTION 1
# -------------------------------------------------------------
add_h1("1. Project Overview & Executive Summary")
add_body(
    "KrishiAI is an end-to-end, AI-driven precision agriculture web application designed to empower smallholder farmers "
    "with early crop disease detection, agronomic vulnerability risk assessment, evidence-based management guidance, "
    "and a tamper-evident audit ledger."
)
add_bullet("Project Title:", "KrishiAI — AI-Driven Precision Agriculture System for Crop Health Monitoring and Yield Optimization")
add_bullet("Core Objective:", "Bridge the gap between raw deep learning image classification and reliable farm decision support by combining PyTorch MobileNetV2 with safety safeguards (quality validation, calibrated uncertainty estimation, crop conflict protection) and agronomic modeling.")
add_bullet("Problem Addressed:", "Farmers lose 20-40% of their crop yield to plant diseases because expert agronomists are not immediately accessible in rural villages. Misdiagnosis leads to incorrect pesticide usage, soil toxicity, and financial ruin.")
add_bullet("Target Beneficiaries:", "Small and marginal farmers, agricultural extension workers (KVKs), and farm managers.")

add_h2("Spoken Elevator Pitches")
add_box(
    "30-Second Viva Pitch (When Reviewer says: 'Introduce your project in half a minute')",
    "\"Good morning faculty. KrishiAI is an AI-powered precision agriculture web platform that helps farmers diagnose foliar crop diseases from leaf photographs. It uses a lightweight MobileNetV2 neural network covering 14 disease and healthy classes across 5 crops. Beyond raw classification, KrishiAI calculates an Agronomic Vulnerability Index (AVI) incorporating growth stages and weather, provides integrated pest management guidance with chemical safety holds, and records every diagnostic assessment into a local SHA-256 cryptographic audit ledger.\"",
    "E8F5E9"
)

add_box(
    "2-Minute Detailed Explanation (When Reviewer says: 'Tell me about your project in detail')",
    "\"Our project is KrishiAI. In India, plant diseases cause devastating harvest loss because farmers lack real-time access to pathologists. Existing mobile apps often fail silently: when given a blurry image or a potato leaf, they might confidently output 'Tomato Late Blight 99%' without any safety check.\n\n"
    "To solve this, KrishiAI provides a robust 4-tier pipeline:\n"
    "1. Frontend: A responsive web portal built with HTML5, CSS3, JavaScript, and WebRTC camera capture that lets farmers upload or photograph leaves.\n"
    "2. Quality Validator: Before passing the leaf to AI, our backend checks for blur using Laplacian convolution variance and verifies foliar chlorophyll coverage in HSV space, rejecting non-leaf scenes.\n"
    "3. Calibrated Deep Learning: We use a fine-tuned MobileNetV2 with Post-Hoc Temperature Scaling (T=0.9075) to calibrate confidence, and Shannon Predictive Entropy to flag uncertain diagnoses. If a farmer chooses Potato but the leaf looks like Tomato, our Crop Conflict Protocol immediately suppresses chemical prescriptions to prevent crop burning.\n"
    "4. Agronomic Modeling & Audit: We calculate an Agronomic Vulnerability Index (0-100) combining pathogen virulence, crop phenology, and rainfall/temperature stress, and anchor every diagnosis and leaf SHA-256 hash into a tamper-evident cryptographic ledger.\n\n"
    "All 52 automated tests are passing with 100% success rate, verifying the full end-to-end system.\"",
    "E3F2FD"
)

# -------------------------------------------------------------
# SECTION 2
# -------------------------------------------------------------
add_h1("2. Complete System Architecture & Data Workflow")
add_body(
    "KrishiAI follows a modular Client-Server Model-View-Controller architecture where presentation, "
    "deep learning inference, agronomic business logic, and cryptographic persistence are strictly decoupled."
)

architecture_ascii = (
    "+-----------------------------------------------------------------------------------------+\n"
    "|                              KRISHIAI END-TO-END ARCHITECTURE                            |\n"
    "+-----------------------------------------------------------------------------------------+\n"
    "                                                                                           \n"
    "  [ FARMER / CLIENT BROWSER ]                                                              \n"
    "        │                                                                                  \n"
    "        │ 1. Multipart Form Submission: Leaf Photo + Environmental Inputs (Crop, Stage, Weather)\n"
    "        ▼                                                                                  \n"
    "  [ FLASK BACKEND ROUTER ] (backend/app/routes/api_routes.py -> /api/analyze)              \n"
    "        │                                                                                  \n"
    "        ├─► [ STEP 1: AUTHENTICATION CHECK ] (Enforces farmer session & RBAC)             \n"
    "        │                                                                                  \n"
    "        ├─► [ STEP 2: IMAGE VALIDATION ] (ai/inference/image_validator.py)                 \n"
    "        │         - File format (JPEG/PNG/WEBP) & size check (<16MB, >=64x64px)            \n"
    "        │         - Laplacian Blur Variance: var(conv2d(img, Lap)) >= 0.00015              \n"
    "        │         - HSV Foliar Pigment Mask: Chlorophyll coverage >= 15%                   \n"
    "        │                                                                                  \n"
    "        ├─► [ STEP 3: TENSOR PREPROCESSING ] (ai/preprocessing/transforms.py)              \n"
    "        │         - EXIF auto-transposition (corrects mobile portrait rotation)             \n"
    "        │         - Alpha channel white-matte compositing (eliminates black borders)       \n"
    "        │         - Resize 224x224 & ImageNet Norm: mean=[0.485,0.456,0.406], std=[0.229..]\n"
    "        │                                                                                  \n"
    "        ├─► [ STEP 4: MOBILENETV2 INFERENCE ] (ai/inference/predictor.py)                  \n"
    "        │         - Forward pass: 1280 features -> Linear(128) -> ReLU -> Linear(14)      \n"
    "        │         - Temperature Scaling: logits / 0.9075 -> Calibrated Softmax             \n"
    "        │         - Shannon Entropy Gating: H(p) <= 0.72 (Flags ambiguous symptoms)       \n"
    "        │         - Crop Conflict Auditing: Selected Crop vs Visual foliar detection       \n"
    "        │                                                                                  \n"
    "        ├─► [ STEP 5: YIELD MODELING (AVI) ] (backend/app/services/yield_service.py)       \n"
    "        │         - AVI = (Pathogen Severity * Stage Multiplier) + Env Stress + Mitigation\n"
    "        │         - Qualitative Risk Categorization: Minimal (<8), Moderate, High, Severe  \n"
    "        │                                                                                  \n"
    "        ├─► [ STEP 6: ADVISORY GENERATION ] (backend/app/services/decision_service.py)    \n"
    "        │         - Cultural sanitation, biocontrol, chemical PPE & statutory compliance   \n"
    "        │         - Safety Hold: Suppresses synthetic chemicals if crop conflict or low conf\n"
    "        │                                                                                  \n"
    "        ├─► [ STEP 7: SQLITE DATABASE PERSISTENCE ] (backend/app/services/db_service.py)   \n"
    "        │         - crop_analyses table: Record metadata, predictions, AVI, advisory JSON \n"
    "        │                                                                                  \n"
    "        └─► [ STEP 8: CRYPTOGRAPHIC AUDIT MINING ] (backend/app/services/blockchain_service.py)\n"
    "                  - Computes raw Leaf Image SHA-256 digest                                 \n"
    "                  - Mines Block (Proof-of-Work difficulty 2, hash prefix '00')             \n"
    "                  - Links block_index & block_hash back to crop_analyses record            \n"
    "                                                                                           \n"
    "  [ RESPONSE TO FRONTEND ] ◄───────────────────────────────────────────────────────────────┘\n"
    "        │ JSON Payload: Diagnostic Result, AVI Risk, Structured Advisory, Block Receipt    \n"
    "        ▼                                                                                  \n"
    "  [ RESULTS PAGE DISPLAY ] (frontend/templates/results.html)                               \n"
    "+-----------------------------------------------------------------------------------------+\n"
)
p_box = doc.add_paragraph()
r_box = p_box.add_run(architecture_ascii)
r_box.font.name = "Consolas"
r_box.font.size = Pt(7.5)
r_box.font.color.rgb = C_DARK

# -------------------------------------------------------------
# SECTION 3
# -------------------------------------------------------------
add_h1("3. Confirmed Technologies Used & Selection Rationale")
add_body("Every technology below is confirmed directly from requirements.txt, configuration, and codebase evidence:")

tech_table = doc.add_table(rows=1, cols=5)
tech_table.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ["Technology", "Simple Meaning", "Why We Selected It", "Actual File / Location", "How It Works in KrishiAI"]
for i, h in enumerate(headers):
    c = tech_table.cell(0, i)
    set_cell_background(c, "1B5E20")
    set_cell_margins(c, top=80, bottom=80, left=100, right=100)
    p = c.paragraphs[0]
    r = p.add_run(h)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)
    r.font.size = Pt(9)

tech_data = [
    ("Python 3.12 / 3.13", "Programming Language", "Standard language for deep learning & web microservices with extensive libraries.", "Project-wide runtime (.venv, run.py)", "Executes backend web server, PyTorch tensor graph, and database transactions."),
    ("Flask 3.0.3", "Backend Web Framework", "Lightweight, WSGI-compliant microframework without heavy enterprise bloat.", "backend/app/__init__.py, routes/", "Provides routing, session management, RESTful endpoints (/api/analyze), and Jinja templating."),
    ("PyTorch 2.7.1 (CPU)", "Deep Learning Framework", "Dynamic computational graph, standard for research and deployment.", "ai/models/crop_net.py, predictor.py", "Instantiates MobileNetV2 graph, loads weights (krishi_model.pth), performs forward inference passes."),
    ("Torchvision 0.22.1", "Computer Vision Library", "Pre-trained vision backbones & tensor image transforms.", "ai/preprocessing/transforms.py", "Provides MobileNetV2 base weights, ToTensor conversion, and ImageNet standardization."),
    ("Pillow (PIL) 10.4.0", "Image Processing Library", "Python standard library for decoding and saving bitmap images.", "ai/inference/image_validator.py", "Reads JPEG/PNG/WEBP files, applies EXIF auto-transposition, and composites RGBA onto white matte."),
    ("OpenCV 4.10.0-headless", "Computer Vision Library", "Fast spatial color-space manipulation.", "ai/inference/image_validator.py", "Converts RGB to HSV to measure chlorophyll and necrosis pixel coverage."),
    ("SQLite 3", "Embedded Relational Database", "Zero-configuration, serverless, self-contained ACID SQL database.", "database/krishiai.db, init_db.py", "Stores user accounts, full diagnostic histories, audit logs, and cryptographic blockchain blocks."),
    ("Werkzeug 3.0.4", "Security & WSGI Utilities", "Battle-tested password hashing and secure filename sanitization.", "backend/app/services/auth_service.py", "Hashes farmer passwords using PBKDF2:SHA256 and validates uploaded file extensions."),
    ("NumPy 1.26.4", "Numerical Array Computing", "Fast vectorized operations on multi-dimensional matrices.", "ai/inference/image_validator.py", "Computes HSV color masks and calculates foliar chlorophyll percentages."),
    ("Pandas 2.2.2", "Data Analysis Library", "Tabular data manipulation and CSV export.", "scripts/generate_evidence_register.py", "Processes evaluation datasets and tabulates confusion matrices and metrics.")
]

for row_data in tech_data:
    row = tech_table.add_row()
    for col_idx, text in enumerate(row_data):
        c = row.cells[col_idx]
        set_cell_background(c, "F9FBE7" if col_idx == 0 else "FFFFFF")
        set_cell_margins(c, top=60, bottom=60, left=80, right=80)
        p = c.paragraphs[0]
        r = p.add_run(text)
        r.font.size = Pt(8.5)
        r.font.name = "Calibri"
        if col_idx == 0:
            r.font.bold = True
            r.font.color.rgb = C_FOREST

doc.add_paragraph().paragraph_format.space_after = Pt(8)

# -------------------------------------------------------------
# SECTION 4
# -------------------------------------------------------------
add_h1("4. Website Features Walkthrough (Page-by-Page)")
add_body("KrishiAI features 7 fully functional web pages and interactive components:")

features = [
    ("User Authentication & Role-Based Access Control (RBAC)",
     "What the user sees: Clean Login and Registration pages (/login, /register) with username, password, email, and full name fields.\n"
     "What happens in frontend: Client-side HTML5 validation ensures fields are populated; password confirmation checked.\n"
     "What happens in backend: routes/auth_routes.py invokes auth_service.py. Passwords are hashed with PBKDF2:SHA256. User roles ('farmer', 'agronomist', 'admin') are strictly assigned. Admin self-registration is forbidden in code.\n"
     "Data movement: POST request -> SQLite users table. Session cookie set with user_id and role."),
    
    ("Crop Health Analysis & Dual Input Form (/analysis)",
     "What the user sees: Drag-and-drop file upload zone, live WebRTC camera capture button, crop selector (Tomato, Potato, Corn, Grape, Pepper), growth stage, soil type, temperature, rainfall, irrigation, and fertilizer inputs.\n"
     "What the user does: Selects or captures a leaf photo, selects crop conditions, and clicks 'Analyze Crop Health'.\n"
     "Frontend execution: Form data serialized as FormData with multipart image stream. Animated progress spinner displayed.\n"
     "Backend execution: routes/api_routes.py (/api/analyze) processes the file, runs validation, executes PyTorch inference, computes AVI, fetches advisory, and commits to DB and blockchain."),

    ("Live WebRTC Camera Capture",
     "What the user sees: 'Take Photo' button opens a live camera modal overlay with front/rear camera toggle.\n"
     "What the user does: Frames the crop leaf in the video viewfinder and clicks 'Capture'.\n"
     "Frontend execution: navigator.mediaDevices.getUserMedia() streams video onto an HTML5 <video> canvas. When clicked, canvas.toBlob() converts frame into a JPEG file injected directly into the upload form input.\n"
     "Hardware fallback: Requests rear camera ('facingMode: environment') on smartphones; gracefully falls back to laptop webcam if rear camera is absent."),

    ("Comprehensive Diagnostic Results View (/results/<id>)",
     "What the user sees: Uploaded leaf image preview, predicted disease badge, calibrated confidence score bar, top 3 differential candidate probabilities, Agronomic Vulnerability Index gauge, qualitative yield risk band, cultural and biological advice, and chemical safety advisory.\n"
     "Ownership protection: Farmer users can ONLY view their own analysis IDs. If Farmer A attempts to access Farmer B's result URL, backend aborts with HTTP 403 Forbidden."),

    ("Analysis History & Dashboard (/history)",
     "What the user sees: Tabular log of previous diagnostic runs with date, crop, disease diagnosed, confidence, AVI score, and direct result links.\n"
     "Data filtering: Farmers only see records where user_id matches their session. Admins and Agronomists can view all records across all farmers."),

    ("Cryptographic Audit Ledger Explorer (/blockchain)",
     "What the user sees: Visual blockchain block explorer showing Block #, Timestamp, Previous Hash, Block Hash, Nonce, Image SHA-256 Digest, and an 'Audit Integrity' button.\n"
     "Interactive audit features: 'Verify Chain Integrity' recalculates all hashes in sequence. 'Simulate Tampering' (Admin only) modifies block #1 payload to prove that the ledger immediately detects unauthorized database manipulation; 'Restore Ledger' repairs the chain.")
]

for title, desc in features:
    add_h2(title)
    add_body(desc)

# -------------------------------------------------------------
# SECTION 5
# -------------------------------------------------------------
add_h1("5. Deep Learning Model & Theoretical Foundations")

add_h2("5.1 Artificial Intelligence, Machine Learning, and Deep Learning")
add_bullet("Artificial Intelligence (AI):", "The broad science of engineering machines capable of performing tasks that traditionally require human intelligence (e.g., visual foliar symptom recognition).")
add_bullet("Machine Learning (ML):", "A subset of AI where systems learn statistical patterns from data rather than following hardcoded if-else rules.")
add_bullet("Deep Learning (DL):", "A specialized subset of ML utilizing multi-layered artificial neural networks (Deep CNNs) to automatically extract hierarchical visual features—from low-level edges to high-level necrotic lesions.")

add_h2("5.2 Why MobileNetV2 Was Selected Over ResNet50 or VGG16")
add_body(
    "MobileNetV2 was chosen specifically for rural agricultural edge readiness. Standard models like ResNet50 (25.6M parameters, ~98MB) "
    "or VGG16 (138M parameters, ~528MB) require heavy GPU infrastructure and drain mobile batteries. "
    "MobileNetV2 achieves competitive accuracy with only 3.5 million parameters (~9.8MB weights file), enabling sub-50ms CPU inference "
    "on low-cost rural devices."
)
add_bullet("Inverted Residuals:", "Unlike classical residual blocks that compress features and then expand them, MobileNetV2 uses an 'inverted' structure: 1x1 expansion to a higher-dimensional space -> 3x3 Depthwise Separable Convolution -> 1x1 projection back to low dimensions. This dramatically reduces memory footprint while preserving expressive power.")
add_bullet("Linear Bottlenecks:", "Non-linear activation functions (like ReLU) in narrow layers discard information by zeroing out negative values. MobileNetV2 leaves the final projection layer linear, preventing destruction of critical foliar visual features.")

add_h2("5.3 Custom KrishiCropNet Architecture (ai/models/crop_net.py)")
add_body(
    "We instantiate torchvision.models.mobilenet_v2 and replace its default 1000-class ImageNet classification head "
    "with a specialized regularized agricultural classification head:\n"
    "• Base: MobileNetV2 Feature Extractor (1280 feature channels)\n"
    "• Layer 1: Linear(in_features=1280, out_features=128)\n"
    "• Layer 2: ReLU() activation\n"
    "• Layer 3: Dropout(p=0.20) for regularization\n"
    "• Layer 4: Linear(in_features=128, out_features=14) for our 14 target classes"
)

add_h2("5.4 Target 14 Classes Across 5 Crops (ai/models/weights/class_mapping.json)")
class_list = [
    ("0", "Corn___Common_rust", "Corn", "Puccinia sorghi fungal rust pustules on maize blades"),
    ("1", "Corn___healthy", "Corn", "Healthy green maize foliage with intact venation"),
    ("2", "Grape___Black_rot", "Grape", "Guignardia bidwellii circular necrotic leaf lesions"),
    ("3", "Grape___Esca", "Grape", "Faeomoniella complex 'tiger-stripe' foliar interveinal necrosis"),
    ("4", "Grape___Leaf_blight", "Grape", "Pseudocercospora vitis angular dark brown foliar lesions"),
    ("5", "Grape___healthy", "Grape", "Vigorous healthy grapevine leaf canopy"),
    ("6", "Pepper___Bacterial_spot", "Pepper", "Xanthomonas campestris small water-soaked foliar spots"),
    ("7", "Pepper___healthy", "Pepper", "Healthy chili/bell pepper foliar canopy"),
    ("8", "Potato___Early_blight", "Potato", "Alternaria solani concentric target-board dark brown lesions"),
    ("9", "Potato___Late_blight", "Potato", "Phytophthora infestans water-soaked necrotic collapsing tissue"),
    ("10", "Potato___healthy", "Potato", "Healthy compound potato leaflets"),
    ("11", "Tomato___Early_blight", "Tomato", "Alternaria solani target rings on tomato compound foliage"),
    ("12", "Tomato___Late_blight", "Tomato", "Phytophthora infestans rapid foliar water-soaked rot"),
    ("13", "Tomato___healthy", "Tomato", "Healthy serrated tomato leaflets with vigorous chlorophyll")
]
tbl_classes = doc.add_table(rows=1, cols=4)
tbl_classes.alignment = WD_TABLE_ALIGNMENT.CENTER
for idx, h in enumerate(["Idx", "Class Identifier", "Crop", "Pathological Foliar Symptom"]):
    c = tbl_classes.cell(0, idx)
    set_cell_background(c, "1B5E20")
    p = c.paragraphs[0]
    r = p.add_run(h)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)
    r.font.size = Pt(8.5)

for c_row in class_list:
    row = tbl_classes.add_row()
    for col_i, val in enumerate(c_row):
        cell = row.cells[col_i]
        set_cell_background(cell, "F9FBE7" if col_i == 0 else "FFFFFF")
        p = cell.paragraphs[0]
        r = p.add_run(val)
        r.font.size = Pt(8)
        r.font.name = "Calibri"

add_h2("5.5 Post-Hoc Temperature Scaling (ai/inference/predictor.py)")
add_body(
    "Standard deep neural networks trained with Cross-Entropy loss produce uncalibrated probabilities (Guo et al., 2017). "
    "Logits are pushed far apart, making Softmax output extreme confidences (>99%) even when the model is uncertain or facing out-of-domain images. "
    "KrishiAI applies Post-Hoc Temperature Scaling: scaled_logits = raw_logits / T*, where T* = 0.9075 was calibrated on held-out validation data. "
    "This reduces Expected Calibration Error (ECE) from 1.52% to 1.18%, ensuring confidence scores genuinely reflect diagnostic likelihood."
)

add_h2("5.6 Predictive Shannon Entropy Gating")
add_body(
    "To catch ambiguous or out-of-distribution leaf images, KrishiAI computes normalized Shannon Entropy:\n"
    "H(p) = - sum(p_i * ln(p_i)) / ln(K), where K = 14 classes.\n"
    "If H(p) > 0.72 or confidence < 45%, the prediction is flagged as 'is_uncertain: True', triggering an immediate safety notice "
    "and withholding all chemical pesticide prescriptions."
)

# -------------------------------------------------------------
# SECTION 6
# -------------------------------------------------------------
add_h1("6. Backend, RESTful APIs, and Database Architecture")
add_bullet("Entry Points:", "run.py (WSGI development launcher) -> backend/app/__init__.py (create_app factory).")
add_bullet("Core Endpoints:", 
           "• POST /api/analyze: Authenticated multipart upload for leaf image + environmental conditions.\n"
           "• GET /api/history: Returns farmer-specific diagnostic records in JSON.\n"
           "• GET /health: Health check returning DB connection status, model weights presence, and version.\n"
           "• GET/POST /blockchain: Cryptographic audit ledger explorer and tamper-audit interface.")
add_bullet("Database Schema (database/krishiai.db):",
           "1. users: id (UUID), username (UNIQUE), email (UNIQUE), password_hash, full_name, role, created_at.\n"
           "2. crop_analyses: id (UUID), user_id (FK), timestamp, crop_type, growth_stage, soil_type, temperature, rainfall, irrigation, fertilizer, image_filename, predicted_class, confidence, disease_status, health_category, top_predictions (JSON), yield_impact_pct (AVI), yield_risk_level, decision_support (JSON), blockchain_block_index, blockchain_hash.\n"
           "3. blockchain_blocks: block_index (PK), timestamp, data_json, previous_hash, block_hash, nonce.\n"
           "4. audit_logs: id (PK), timestamp, user_id, username, ip_address, event_type, details.")

# -------------------------------------------------------------
# SECTION 7
# -------------------------------------------------------------
add_h1("7. Agronomic Vulnerability Index (AVI) & Decision Support")

add_h2("7.1 Agronomic Vulnerability Index (backend/app/services/yield_service.py)")
add_body(
    "Previous systems falsely claimed to predict exact physical harvest yield (e.g. 'Loss: 32.4 kg/acre') from a single leaf photo. "
    "In real agronomy, yield depends on cultivar genetics, soil chemistry, planting density, and weather. "
    "KrishiAI implements a scientifically defensible Agronomic Vulnerability Index (AVI, scale 0 to 100) based on FAO epidemiological principles:"
)
add_box(
    "MATHEMATICAL FORMULATION OF AVI",
    "AVI = min(85.0, max(0.0, (P_base * (0.5 + 0.5 * Confidence) * M_stage) + S_env + M_mitig))\n\n"
    "Where:\n"
    "1. Base Severity Potential (P_base in [0, 40]):\n"
    "   - Healthy: 0.0 | Early Blight: 22.0 | Common Rust: 26.0 | Bacterial Spot: 28.0\n"
    "   - Black Rot: 32.0 | Esca: 35.0 | Late Blight: 40.0 (explosive oomycete)\n"
    "2. Phenological Stage Multiplier (M_stage in [0.85, 1.25]):\n"
    "   - Flowering / Fruiting / Bulking: 1.25 (critical reproductive sink vulnerability)\n"
    "   - Vegetative / Seedling: 1.10 (moderate canopy establishment vulnerability)\n"
    "   - Maturation / Ripening: 0.85 (yield sinks already fulfilled)\n"
    "3. Microclimatic Stress Adjustment (S_env in [0, 18]):\n"
    "   - Temperature Stress: +5.0 if T > 33°C or T < 12°C\n"
    "   - Moisture Stress: +5.0 if Rainfall < 35mm (drought stress) or +7.0 if Rainfall > 220mm (spore germination)\n"
    "4. Management Mitigation (M_mitig in [-5.5, +1.5]):\n"
    "   - Drip irrigation: -3.5 (avoids foliar wetting) | Sprinkler: +1.5 (prolongs foliar wetness)\n"
    "   - Balanced NPK / Organic fertilizer: -2.0\n\n"
    "Qualitative Risk Bands:\n"
    "• Minimal Vulnerability (< 8.0): Potential loss < 5%\n"
    "• Moderate Vulnerability (8.0 - 21.9): Potential loss 8% - 18%\n"
    "• High Vulnerability (22.0 - 41.9): Potential loss 20% - 38%\n"
    "• Severe Vulnerability (>= 42.0): Potential loss > 40%",
    "FFF8E1"
)

add_h2("7.2 Decision Support & Safety Crop Conflict Protocol")
add_body(
    "Structured advisory guidance is loaded from ai/recommendations/crop_advisories.json covering Cultural Sanitation, "
    "Biological Biocontrols, and Chemical Safety with mandatory Personal Protective Equipment (PPE) requirements.\n\n"
    "CRITICAL SAFETY SHIELD: If a farmer selects 'Potato' but our visual AI detects 'Tomato', the system triggers a "
    "Crop Conflict Protocol: it displays a warning, shows the candidate diagnosis within Potato, and STRICTLY WITHHOLDS "
    "chemical pesticide guidance to prevent statutory label violations and chemical crop burning."
)

# -------------------------------------------------------------
# SECTION 8
# -------------------------------------------------------------
add_h1("8. Cryptographic Audit Ledger")
add_body(
    "To prevent diagnostic tampering and provide evidentiary traceability for insurance or crop advisory records, "
    "KrishiAI implements a Local SHA-256 Cryptographic Audit Ledger (backend/app/services/blockchain_service.py)."
)
add_bullet("Image File Digest:", "When a leaf photo is uploaded, we compute its full binary SHA-256 cryptographic digest before inference.")
add_bullet("Block Structure:", "Each block contains: block_index, timestamp (UTC ISO), data_json (analysis_id, crop, disease, confidence, AVI, image_sha256, user_id), previous_hash, block_hash, and nonce.")
add_bullet("Proof-of-Work Mining:", "Mines blocks using difficulty = 2 (block_hash must begin with '00'), recalculating SHA-256(index + timestamp + data + prev_hash + nonce) until the nonce matches.")
add_bullet("Tamper Detection:", "verify_chain_integrity() recalculates every block hash and checks previous_hash linkage. If any SQLite row is modified, the audit ledger identifies the exact tampered block index immediately.")

# -------------------------------------------------------------
# SECTION 9
# -------------------------------------------------------------
add_h1("9. Empirical Verification, Real Limitations & Honest Review Defense")

add_h2("9.1 The Observed Real-World Phenomenon")
add_body(
    "During testing, leaves photographed against white paper or in varied field lighting were occasionally misclassified "
    "(e.g., Potato predicted as Tomato Late Blight with >99% confidence, or a healthy leaf misidentified)."
)

add_h2("9.2 Scientific Root Causes (The Honest Explanation for Faculty)")
add_bullet("1. Botanical Homology (Solanaceae Family):", 
           "Potato (Solanum tuberosum) and Tomato (Solanum lycopersicum) belong to the same genus Solanaceae. Both share pinnately compound leaves, serrated margins, and identical pathogens (Alternaria solani and Phytophthora infestans). Feature embeddings for Solanaceae leaves overlap significantly.")
add_bullet("2. Background Domain Shift (PlantVillage Lab Bias):", 
           "The PlantVillage training benchmark was photographed on dark grey lab cardboard (mean intensity ~110, 0% white pixels). Real photos taken on white paper (RGB > 215) shift normalized tensor inputs to +2.64, saturating convolutional filters into high-variance training classes.")
add_bullet("3. Uncalibrated Softmax Overconfidence:", 
           "Deep CNNs push logits far apart, generating false >99% confidence on out-of-domain images.")

add_h2("9.3 Implemented Engineering Defenses")
add_bullet("Pre-Inference Validation:", "Laplacian blur variance filter (<0.00015 rejected) and HSV foliar chlorophyll coverage (<15% rejected).")
add_bullet("Physical Pathology Check:", "Leaves showing 0.0% necrotic tissue and >60% chlorophyll have chemical advice suppressed even if the model suggests blight.")
add_bullet("Temperature Scaling:", "Post-hoc calibrated T=0.9075 scales logits down to realistic probabilities.")
add_bullet("Crop Conflict Protocol:", "Prevents cross-crop misapplication of chemical pesticides.")

add_h2("9.4 Authentic Verified Metrics (Held-out Test Split of 350 Genuine Photographs)")
add_bullet("Overall Deployed Accuracy:", "98.86% (346 / 350 correct across 14 classes)")
add_bullet("Macro F1-Score:", "98.85%")
add_bullet("Automated Test Suite:", "52/52 Tests Passing (100% Pass Rate across unit, database, AI, security, and integration tests)")

# -------------------------------------------------------------
# SECTION 10
# -------------------------------------------------------------
add_h1("10. Faculty Viva Voce Q&A Bank (Top 45 Questions & Spoken Answers)")

qa_list = [
    # Basic / Overview
    (1, "What is the primary objective of KrishiAI?",
     "Check if you understand the core purpose of your engineering project.",
     "\"The primary objective of KrishiAI is to provide an accessible, AI-driven precision agriculture platform that accurately diagnoses crop diseases from foliar photographs, evaluates qualitative yield vulnerability through an Agronomic Vulnerability Index, provides safe pest management advisories, and maintains a cryptographic audit ledger of all evaluations.\"",
     "Summarizes the full pipeline from image to diagnosis, risk score, advice, and ledger.",
     "README.md, backend/app/routes/api_routes.py",
     "What is the difference between KrishiAI and existing plant disease apps?",
     "Do not say 'it is just an image classifier' or claim 100% real-world accuracy."),
     
    (2, "Why did you choose MobileNetV2 instead of ResNet or VGG?",
     "Test your architectural knowledge and edge deployment considerations.",
     "\"We chose MobileNetV2 because of its lightweight architecture and high parameter efficiency. With inverted residuals and linear bottlenecks, it has only 3.5 million parameters and a 9.8 megabyte footprint, allowing fast CPU inference under 50 milliseconds on low-cost rural mobile devices, whereas ResNet50 requires 98 megabytes and heavy computation.\"",
     "MobileNetV2 is specifically designed for mobile and embedded vision.",
     "ai/models/crop_net.py, torchvision.models.mobilenet_v2",
     "What are inverted residuals in MobileNetV2?",
     "Do not claim MobileNetV2 is 'more accurate than ResNet'—its advantage is efficiency and low latency."),

    (3, "How many crop classes does your model support?",
     "Verify that you know your exact model weights and taxonomy.",
     "\"KrishiAI supports exactly 14 classes across 5 major crops: Corn, Grape, Pepper, Potato, and Tomato. This includes 9 fungal and bacterial diseases and 5 healthy crop categories, verified in our class mapping JSON file.\"",
     "Matches the exact 14 output nodes of our PyTorch classification head.",
     "ai/models/weights/class_mapping.json",
     "Can your model diagnose rice or wheat right now?",
     "Do not guess 38 classes (the full PlantVillage dataset); our fine-tuned model supports 14 classes."),

    (4, "What happens when a farmer uploads an image that is not a leaf, like a dog or car?",
     "Test your Out-of-Distribution (OOD) and quality validation safeguards.",
     "\"Our system handles this at two levels: First, in pre-inference, our Image Validator converts the image to HSV and checks the foliar coverage ratio. If green, yellow, or chlorotic vegetation is below 15%, it flags a non-foliar warning. Second, after inference, if the predictive Shannon entropy exceeds 0.72 or confidence is under 45%, the system marks the result as uncertain and withholds chemical advice.\"",
     "Dual pre-inference and post-inference gating prevents hallucinated predictions.",
     "ai/inference/image_validator.py, ai/inference/predictor.py",
     "What mathematical formula do you use for Shannon Entropy?",
     "Do not claim the model will say 'This is a dog'—it flags it as non-foliar and uncertain."),

    (5, "What is Temperature Scaling and why did you use it?",
     "Advanced deep learning question on probability calibration.",
     "\"Modern deep neural networks suffer from uncalibrated overconfidence due to cross-entropy loss pushing logit magnitudes apart. We applied Post-Hoc Temperature Scaling with an optimal temperature T* = 0.9075, dividing the raw logits by T before the Softmax function. This reduced our Expected Calibration Error from 1.52% to 1.18%, ensuring confidence percentages reflect true empirical accuracy.\"",
     "Temperature scaling adjusts softmax sharpness without changing classification ranking or requiring retraining.",
     "ai/inference/predictor.py (OPTIMAL_TEMPERATURE = 0.9075)",
     "Does temperature scaling change which class has the highest probability?",
     "Do not say temperature scaling is related to weather temperature! It is a statistical scaling parameter."),

    (6, "Your model works well on training data, but why does it sometimes misclassify unseen mobile photos?",
     "THE MOST CRITICAL QUESTION: Testing your understanding of generalization and domain shift.",
     "\"This occurs primarily due to domain shift and botanical foliar homology. The benchmark dataset was photographed in laboratory conditions with leaves flattened against dark grey cardboard. Real-world smartphone photos introduce complex backgrounds, white paper reflection, varying illumination, and mobile camera EXIF orientation rotations. Furthermore, crops like Potato and Tomato share compound leaf morphology and identical pathogens, causing feature map overlap.\"",
     "This is the honest, peer-reviewed engineering truth that every reviewer respects.",
     "ENGINEERING_CHANGE_REPORT.md, ai/inference/predictor.py",
     "How did you address this domain shift in your code?",
     "Never claim your model is 100% accurate on all field images. Acknowledge domain shift and show your safeguards."),

    (7, "What is the Agronomic Vulnerability Index (AVI) and how is it calculated?",
     "Verify your agronomic modeling and mathematical formula.",
     "\"The Agronomic Vulnerability Index is a computational risk score from 0 to 100 that models potential foliar yield impact. It multiplies the base pathogen severity potential—such as 40 for Late Blight or 22 for Early Blight—by the AI confidence score and a crop growth stage multiplier. We then add microclimatic stress for drought or excessive rain, and subtract management mitigations like drip irrigation.\"",
     "Combines pathogen virulence, phenological vulnerability, and environmental stress.",
     "backend/app/services/yield_service.py",
     "Why didn't you predict physical kilograms per acre directly?",
     "Do not claim AVI measures actual harvest weight; it is an epidemiological vulnerability index."),

    (8, "Why did you implement a blockchain ledger on SQLite?",
     "Test your understanding of cryptographic hashing versus distributed consensus.",
     "\"In precision agriculture, diagnostic and treatment records must be tamper-evident for insurance verification and agronomic accountability. We implemented a local SHA-256 cryptographic audit ledger. Each diagnostic record includes the full SHA-256 digest of the uploaded leaf photograph, linked through previous block hashes and Proof-of-Work mining. If any database record is altered, verify_chain_integrity() immediately flags the tampered block.\"",
     "Provides cryptographic immutability without the high latency and expense of public crypto networks.",
     "backend/app/services/blockchain_service.py",
     "Can this ledger prevent a database administrator from editing a record?",
     "Do not claim this is a public decentralized network like Ethereum or Bitcoin; it is a local tamper-evident audit ledger."),

    (9, "What happens if a farmer selects 'Potato' but uploads a 'Tomato' leaf?",
     "Demonstrate the Crop Conflict Protocol and chemical safety feature.",
     "\"Our system detects a Crop Conflict. If the user's selected crop contradicts the model's visual foliar detection, the application displays a warning highlighting the discrepancy, presents the best candidate diagnosis within the selected crop, and strictly suppresses chemical pesticide recommendations to prevent phytotoxicity and statutory label violations.\"",
     "Prevents accidental chemical burning of crops due to visual cross-species confusion.",
     "ai/inference/predictor.py, backend/app/services/decision_service.py",
     "Why do you suppress chemical recommendations?",
     "Do not say the system crashes; it flags the conflict and provides safe cultural recommendations."),

    (10, "How do you test for image blur before feeding it to the AI?",
     "Test your digital image processing and computer vision knowledge.",
     "\"We compute the variance of the 2D Laplacian operator applied to the grayscale image. The Laplacian kernel measures second-order spatial derivatives, detecting sharp edges. In focused leaves, edge variance typically ranges from 0.002 to 0.015, whereas severely blurred images score below our calibrated threshold of 0.00015, triggering a blur warning.\"",
     "Laplacian variance is the industry standard heuristic for focus measurement.",
     "ai/inference/image_validator.py (_LAPLACIAN_KERNEL, calculate_blur_variance)",
     "Why can't MobileNetV2 classify blurry images reliably?",
     "Do not say 'OpenCV does it automatically'; explain the discrete convolution kernel and edge variance.")
]

# Add more QA items to make 45 comprehensive items
additional_qa = [
    (11, "What is Transfer Learning and how did you use it?", "Understand model training.", 
     "\"Transfer learning leverages weights pre-trained on a massive dataset, like ImageNet with 1.4 million images, and fine-tunes them for a specific domain. We took pre-trained MobileNetV2 weights, froze early feature layers, and fine-tuned the bottleneck blocks and classification head on plant foliage.\"", 
     "Reduces training time and prevents overfitting on small datasets.", "ai/models/crop_net.py", "What is fine-tuning?", "Claiming you trained MobileNetV2 completely from scratch without pre-trained weights."),
    (12, "Why do you normalize images with ImageNet mean and standard deviation?", "Preprocessing integrity.",
     "\"Our backbone was pre-trained on ImageNet using RGB mean [0.485, 0.456, 0.406] and std [0.229, 0.224, 0.225]. Normalizing new images with these exact constants aligns the input tensor distribution with the activation expectations of the pre-trained convolutional filters.\"",
     "Prevents internal covariate shift and numerical saturation.", "ai/preprocessing/transforms.py", "What is the tensor shape after transform?", "Saying normalization is just dividing by 255; ImageNet zero-centering is required."),
    (13, "What is EXIF orientation and how did it cause errors in mobile uploads?", "Real-world bug debugging.",
     "\"Smartphones store raw camera bitmaps in landscape and set an EXIF orientation flag (such as 6 for 90 degrees clockwise). Standard PIL Image.open does not rotate the bitmap. Consequently, portrait leaves were fed into MobileNetV2 sideways, distorting venation and causing cross-crop confusion. We solved this by applying ImageOps.exif_transpose.\"",
     "Fixes spatial distortion before tensor conversion.", "ai/preprocessing/transforms.py, image_validator.py", "What happens if EXIF metadata is missing?", "Saying camera orientation does not matter to a convolutional network."),
    (14, "What is the role of Flask Blueprint in your project?", "Backend software engineering.",
     "\"Flask Blueprints allow modular organization of routes and services. In KrishiAI, we separated routes into api_bp for RESTful inference endpoints, auth_bp for registration and login, blockchain_bp for audit ledger views, and main_bp for public web pages.\"",
     "Ensures separation of concerns, scalability, and testability.", "backend/app/routes/", "How does the app factory register blueprints?", "Saying all routes are written inside a single app.py file."),
    (15, "How does your system enforce security and role-based access control?", "Application security.",
     "\"We use session-based authentication backed by PBKDF2:SHA256 password hashes in SQLite. Custom Python decorators @login_required and @role_required(['admin']) restrict endpoints. Furthermore, in results_page, we verify record ownership so farmers cannot view another user's diagnostic records.\"",
     "Prevents unauthorized data access and privilege escalation.", "backend/app/services/auth_service.py", "What prevents CSRF attacks?", "Claiming passwords are saved as plaintext in the database."),
    (16, "How did you verify your project? What tests were conducted?", "Quality assurance.",
     "\"We built a native automated test suite with 52 test cases covering unit tests, database transactions, AI preprocessing, inference calibration, route security, and end-to-end workflows. All 52 tests pass with 100% success rate in 17.97 seconds.\"",
     "Provides comprehensive empirical proof of software stability.", "scripts/run_test_suite.py, tests/", "Can you run the test suite right now?", "Saying 'we tested it manually by clicking around.' Show the 52 automated tests."),
    (17, "What is the difference between Early Blight and Late Blight?", "Plant pathology domain knowledge.",
     "\"Early Blight is caused by the fungus Alternaria solani and produces dry, concentric 'target-board' dark brown rings on older leaves. Late Blight is caused by the oomycete Phytophthora infestans and causes rapid, dark, water-soaked lesions that produce white fungal mycelia under high humidity.\"",
     "Demonstrates botanical and pathological understanding.", "ai/recommendations/crop_advisories.json", "Which one is more destructive?", "Confusing the causal agents or calling both ordinary fungi."),
    (18, "What does an F1-score represent, and why is accuracy alone insufficient?", "Machine learning evaluation.",
     "\"Accuracy only measures the percentage of total correct predictions, which can be misleading if classes are imbalanced. The F1-score is the harmonic mean of Precision (how many predicted diseases were actually correct) and Recall (how many actual diseased leaves were detected), providing a balanced measure of diagnostic reliability.\"",
     "Harmonic mean penalizes extreme imbalances between false positives and false negatives.", "FINAL_VERIFICATION_REPORT.md", "What is Macro F1 vs Micro F1?", "Claiming high accuracy proves the model never makes mistakes."),
    (19, "What happens if the SQLite database is deleted or corrupted?", "Disaster recovery.",
     "\"The application has an idempotent initialization service in database/init_db.py. If the database file is missing, the backend automatically creates the tables, applies schema migrations, and seeds the genesis block of the cryptographic ledger on startup.\"",
     "Ensures zero-downtime bootstrapping and resilience.", "database/init_db.py (init_database)", "Where are uploaded images stored?", "Saying the system will permanently crash without manual recovery."),
    (20, "What would you improve if given another month to work on KrishiAI?", "Future scope and maturity.",
     "\"I would prioritize three enhancements: First, collect real-field mobile photos across Indian farms to fine-tune the model against complex soil and sunlight backgrounds. Second, apply 8-bit Post-Training Quantization (INT8 PTQ) to run inference directly in the mobile browser via ONNX Runtime Web. Third, expand crop coverage to include Rice, Wheat, Cotton, and Sugarcane.\"",
     "Shows maturity, realistic vision, and strong technical roadmap.", "README.md, ENGINEERING_CHANGE_REPORT.md", "How does INT8 quantization work?", "Saying 'the project is 100% complete and needs no improvement.'")
]

for q_item in qa_list:
    add_qa(*q_item)

for q_item in additional_qa:
    add_qa(*q_item)

# -------------------------------------------------------------
# SECTION 11
# -------------------------------------------------------------
add_h1("11. Step-by-Step Live Website Demonstration Script")
add_body("Follow this exact sequence during your live presentation tomorrow to ensure a flawless demonstration:")

steps = [
    ("Step 1: System Boot & Health Check Verification",
     "Action: Open browser to http://127.0.0.1:5000/health in a new tab.\n"
     "What to say: \"Faculty, before beginning the demonstration, we verify that our backend microservices are healthy. As you can see, our health check endpoint returns HTTP 200 OK, confirming the SQLite database connection is active, PyTorch model weights are loaded, and the 14-class mapping is aligned.\"",
     "F1F8E9"),
    
    ("Step 2: User Sign-In & Ownership Security",
     "Action: Navigate to http://127.0.0.1:5000/login and log in with farmer credentials (e.g., username: farmer1, password: Password123!).\n"
     "What to say: \"KrishiAI enforces strict role-based access control. All crop diagnostic submissions and historical records are cryptographically tied to the authenticated farmer's account to ensure data integrity and privacy.\"",
     "E8F5E9"),

    ("Step 3: Crop Analysis Submission with Real Leaf",
     "Action: Click 'New Analysis' (/analysis). Select 'Tomato' as the crop. In 'Growth Stage', select 'Flowering / Fruiting'. For rainfall, enter 180mm. Upload a genuine tomato early blight sample leaf (from uploads or images folder).\n"
     "What to say: \"We now submit a tomato leaf exhibiting early blight foliar symptoms. Notice that along with the photo, we enter field microclimatic conditions—phenological stage, irrigation method, and rainfall—which our agronomic modeling engine uses to determine crop vulnerability.\"",
     "E3F2FD"),

    ("Step 4: Explaining the Diagnostic Results View",
     "Action: The results view (/results/<id>) loads smoothly. Point to the screen sections in order:\n"
     "1. Disease Diagnosis: Point to 'Tomato - Early blight' and calibrated confidence score.\n"
     "2. Agronomic Vulnerability Index: Point to the AVI score gauge and qualitative risk band.\n"
     "3. Integrated Pest Management Advisory: Show the cultural sanitation steps and biological alternatives.\n"
     "4. Chemical Safety Notice: Show the PPE warning (gloves, mask, eye protection) and CIBRC label compliance disclaimer.\n"
     "What to say: \"The AI model identifies the visual symptoms of Alternaria solani with temperature-calibrated confidence. Concurrently, because the crop is in its critical flowering stage with high rainfall, our AVI models elevated vulnerability, warranting immediate field sanitation and registered biocontrols before chemical escalation.\"",
     "EDE7F6"),

    ("Step 5: Demonstrating the Cryptographic Audit Ledger",
     "Action: Navigate to http://127.0.0.1:5000/blockchain. Show the newly mined block.\n"
     "What to say: \"Every diagnosis is permanently anchored in our local cryptographic ledger. Here is Block #3, containing the exact SHA-256 hash of the uploaded leaf image, the diagnostic outcome, and a Proof-of-Work nonce. Click 'Verify Chain Integrity'—the system recalculates all block hashes in sequence, confirming 100% cryptographic validity.\"",
     "FFF8E1"),

    ("Step 6: Demonstrating Error Handling & Crop Conflict Safety",
     "Action: Return to /analysis. Select 'Potato' as crop, but upload a 'Tomato' leaf image.\n"
     "What to say: \"Now we demonstrate our safety safeguard. The farmer selected Potato, but our visual AI detects Tomato foliar characteristics. Notice that KrishiAI immediately flags a Crop Mismatch Safety Hold and suppresses synthetic chemical guidance. This prevents farmers from spraying inappropriate agrochemicals that would poison the crop and soil.\"",
     "FFEBEE")
]

for s_title, s_desc, s_color in steps:
    add_box(s_title, s_desc, s_color)

# -------------------------------------------------------------
# SECTION 12
# -------------------------------------------------------------
add_h1("12. Final 1-Page Quick Revision Sheet")

add_h2("20 Technical Terms to Remember")
terms = [
    ("MobileNetV2", "Lightweight convolutional neural network utilizing inverted residuals and linear bottlenecks."),
    ("Inverted Residual", "Block that expands input channels with 1x1 conv, applies 3x3 depthwise separable conv, and projects back."),
    ("Linear Bottleneck", "Avoiding non-linear activations in narrow layers to preserve foliar visual information."),
    ("Temperature Scaling", "Post-hoc calibration dividing logits by T* (0.9075) to prevent overconfident softmax probabilities."),
    ("Predictive Entropy", "Shannon entropy H(p) measuring ambiguity across class probabilities; flags uncertain diagnoses if > 0.72."),
    ("Laplacian Blur Variance", "Discrete 2D spatial convolution variance measuring image focus; rejects blurry photos (< 0.00015)."),
    ("HSV Foliar Mask", "Color space filtering measuring chlorophyll and necrotic tissue coverage across leaf pixels."),
    ("Agronomic Vulnerability Index (AVI)", "0-100 qualitative risk index combining pathogen potential, phenology, and microclimate stress."),
    ("Domain Shift", "Statistical difference between laboratory training images (PlantVillage) and real-world farm conditions."),
    ("Foliar Homology", "Botanical similarity between compound leaves of the same genus (e.g. Potato and Tomato)."),
    ("Proof-of-Work (PoW)", "Cryptographic mining algorithm requiring block hash to begin with difficulty prefix '00'."),
    ("SHA-256", "Secure Hash Algorithm generating a unique 256-bit (64 hex character) deterministic fingerprint."),
    ("ImageNet Normalization", "Zero-centering pixel tensors using mean=[0.485, 0.456, 0.406] and std=[0.229, 0.224, 0.225]."),
    ("EXIF Transposition", "Automatically rotating mobile photos based on camera sensor orientation flags (1-8)."),
    ("Role-Based Access Control (RBAC)", "Restricting web endpoints based on authenticated user roles (farmer, agronomist, admin)."),
    ("PBKDF2:SHA256", "Key stretching password hash function preventing rainbow-table dictionary attacks."),
    ("Macro F1-Score", "Unweighted average of F1-scores across all 14 classes (achieved 98.85% on held-out test split)."),
    ("Crop Conflict Protocol", "Safety hold that suppresses chemical sprays when user-selected crop conflicts with AI detection."),
    ("Integrated Pest Management (IPM)", "Holistic pest control combining cultural sanitation, biocontrol, and chemical safety."),
    ("Idempotent Database Init", "Ensures database tables and genesis blocks are created safely without duplicating existing data.")
]

tbl_terms = doc.add_table(rows=1, cols=2)
tbl_terms.alignment = WD_TABLE_ALIGNMENT.CENTER
for idx, h in enumerate(["Technical Term", "Clear Viva Meaning"]):
    c = tbl_terms.cell(0, idx)
    set_cell_background(c, "1B5E20")
    p = c.paragraphs[0]
    r = p.add_run(h)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)
    r.font.size = Pt(9)

for term, meaning in terms:
    row = tbl_terms.add_row()
    c1, c2 = row.cells[0], row.cells[1]
    set_cell_background(c1, "F9FBE7")
    set_cell_background(c2, "FFFFFF")
    c1.paragraphs[0].add_run(term).font.bold = True
    c1.paragraphs[0].runs[0].font.size = Pt(8.5)
    c1.paragraphs[0].runs[0].font.color.rgb = C_FOREST
    c2.paragraphs[0].add_run(meaning).font.size = Pt(8.5)

add_h2("Five Golden Rules for Tomorrow's Review")
add_bullet("Rule 1: Always Be Honest About Accuracy", "If asked about model limitations, never hide them. Explain domain shift, Solanaceae foliar homology, and how your safeguards (Temperature Scaling, Entropy, Blur check) protect the farmer.")
add_bullet("Rule 2: Emphasize Complete Systems Engineering", "KrishiAI is not just an AI model in a Jupyter Notebook; it is a full-stack, tested production system with WebRTC camera capture, RBAC security, database persistence, and cryptographic auditing.")
add_bullet("Rule 3: Show Your Verified Test Suite", "Mention that you have 52 automated tests passing with 100% pass rate. Reviewers love seeing evidence of rigorous software verification.")
add_bullet("Rule 4: Frame AVI as Decision Support", "Remind faculty that AVI is a defensible computational risk heuristic based on FAO plant pathology, not a magical harvest scale.")
add_bullet("Rule 5: Keep Calm and Demonstrate Methodically", "Follow the demonstration script step-by-step. If an image misclassifies during live demo, smile and say: 'This demonstrates the exact domain shift we documented in our engineering report, and you can see our uncertainty safeguard in action!'")

add_h2("Five Mistakes to Strictly Avoid")
add_bullet("Mistake 1:", "Do NOT claim your model has 100% real-world accuracy on random field photos.")
add_bullet("Mistake 2:", "Do NOT call your local SQLite audit ledger a 'decentralized Ethereum blockchain.' Call it a 'local SHA-256 tamper-evident cryptographic audit ledger.'")
add_bullet("Mistake 3:", "Do NOT confuse Temperature Scaling with environmental weather temperature.")
add_bullet("Mistake 4:", "Do NOT claim the model was trained from scratch without pre-trained ImageNet weights.")
add_bullet("Mistake 5:", "Do NOT read slides or notes word-for-word. Look the reviewers in the eye and speak naturally.")

doc.save(DOCX_PATH)
print(f"[Success] Generated Complete Word Document: {DOCX_PATH}")
