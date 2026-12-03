"""
KrishiAI — Professional PDF Generator for Project Review Preparation
Generates: C:\\PRJ-530\\Project_Review_Preparation\\KrishiAI_Project_Review_Guide.pdf
Uses matplotlib.backends.backend_pdf to create clean vector PDF pages with headers,
footers, callout boxes, tables, and page numbers.
"""
import os
import sys

# Matplotlib configuration for sandbox
os.environ['MPLCONFIGDIR'] = r'C:\PRJ-530'

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.patches as patches

OUT_DIR = r"C:\PRJ-530\Project_Review_Preparation"
os.makedirs(OUT_DIR, exist_ok=True)
PDF_PATH = os.path.join(OUT_DIR, "KrishiAI_Project_Review_Guide.pdf")

print(f"[Init] Generating PDF at: {PDF_PATH}")

pdf = PdfPages(PDF_PATH)
current_page_num = 0

def create_page():
    global current_page_num
    current_page_num += 1
    fig = plt.figure(figsize=(8.5, 11), dpi=150)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis('off')
    
    # Header bar
    ax.add_patch(patches.Rectangle((0, 0.95), 1, 0.05, color='#1B5E20', transform=ax.transAxes))
    ax.text(0.05, 0.965, "KrishiAI (PRJ-530) — Complete Project Review & Viva Preparation Guide", 
            color='white', fontsize=10, weight='bold', transform=ax.transAxes)
    
    # Footer bar
    ax.add_patch(patches.Rectangle((0, 0), 1, 0.035, color='#F1F8E9', transform=ax.transAxes))
    ax.text(0.05, 0.012, "Confidential Student Study Guide | Verified against actual PRJ-530 codebase", 
            color='#616161', fontsize=8, style='italic', transform=ax.transAxes)
    ax.text(0.92, 0.012, f"Page {current_page_num}", 
            color='#1B5E20', fontsize=8, weight='bold', transform=ax.transAxes)
    
    return fig, ax

# ==========================================
# PAGE 1: COVER & EXECUTIVE SUMMARY
# ==========================================
fig, ax = create_page()

# Title banner
ax.add_patch(patches.Rectangle((0.05, 0.81), 0.9, 0.11, color='#E8F5E9', ec='#2E7D32', lw=1.5, transform=ax.transAxes))
ax.text(0.5, 0.885, "KrishiAI — Project Review & Viva Preparation Guide", 
        color='#1B5E20', fontsize=16, weight='bold', ha='center', transform=ax.transAxes)
ax.text(0.5, 0.85, "AI-Driven Precision Agriculture System for Crop Health Monitoring and Yield Optimization", 
        color='#2E7D32', fontsize=10.5, weight='bold', ha='center', transform=ax.transAxes)
ax.text(0.5, 0.825, "Comprehensive Student Defense Handbook | Project Directory: C:\\PRJ-530", 
        color='#616161', fontsize=9, style='italic', ha='center', transform=ax.transAxes)

# Key Metadata Box
ax.add_patch(patches.Rectangle((0.05, 0.70), 0.9, 0.09, color='#F9FBE7', ec='#9E9D24', lw=1, transform=ax.transAxes))
meta_text = (
    "PROJECT SPECS: Framework: PyTorch 2.7.1 + Flask 3.0.3 | Architecture: MobileNetV2 (14 Classes across 5 Crops)\n"
    "CALIBRATION: Post-Hoc Temperature Scaling (T* = 0.9075) | OOD Gating: Shannon Entropy <= 0.72\n"
    "VERIFICATION: 52/52 Automated Tests Passing (100% Pass Rate) | Held-Out Test Split Accuracy: 98.86%"
)
ax.text(0.07, 0.745, meta_text, color='#212121', fontsize=8.5, weight='bold', transform=ax.transAxes, linespacing=1.4)

# Section 1
ax.text(0.05, 0.66, "1. Executive Summary & Spoken Elevator Pitches", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

# 30-Second Pitch Box
ax.add_patch(patches.Rectangle((0.05, 0.49), 0.9, 0.15, color='#F1F8E9', ec='#2E7D32', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.61, "30-SECOND VIVA PITCH (When asked: 'Briefly introduce your project')", color='#1B5E20', fontsize=10, weight='bold', transform=ax.transAxes)
pitch_30 = (
    "\"Good morning faculty. KrishiAI is an AI-powered precision agriculture web application designed to help\n"
    "farmers diagnose foliar crop diseases early from leaf photographs. It utilizes a lightweight MobileNetV2\n"
    "deep learning model covering 14 disease and healthy classes across 5 crops. Crucially, beyond raw classification,\n"
    "KrishiAI calculates an Agronomic Vulnerability Index (AVI) incorporating growth stages and weather, provides\n"
    "integrated pest management advice with chemical safety holds, and records every diagnosis and image digest\n"
    "into a local SHA-256 tamper-evident cryptographic audit ledger.\""
)
ax.text(0.07, 0.505, pitch_30, color='#212121', fontsize=8.5, transform=ax.transAxes, linespacing=1.35)

# 2-Minute Detailed Pitch Box
ax.add_patch(patches.Rectangle((0.05, 0.19), 0.9, 0.28, color='#E3F2FD', ec='#1565C0', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.44, "2-MINUTE COMPREHENSIVE OVERVIEW (When asked: 'Explain your project in detail')", color='#0D47A1', fontsize=10, weight='bold', transform=ax.transAxes)
pitch_2m = (
    "\"Our project is KrishiAI. In India, plant diseases cause 20-40% yield loss because smallholder farmers lack immediate\n"
    "access to certified plant pathologists. Existing apps often fail silently by providing extreme false confidences (>99%)\n"
    "on blurry images or wrong crops. To solve this, KrishiAI provides a complete 4-tier defensible engineering pipeline:\n\n"
    "1. Responsive Web Portal: Built with HTML5/CSS3, JavaScript, and live WebRTC camera capture for real-time framing.\n"
    "2. Pre-Inference Quality Validator: Uses Laplacian 2D convolution variance to reject blurry images (<0.00015) and\n"
    "   HSV foliar color masking to ensure genuine plant chlorophyll coverage (>=15%), rejecting non-leaf scenes.\n"
    "3. Calibrated Deep Learning: Fine-tuned PyTorch MobileNetV2 with Post-Hoc Temperature Scaling (T=0.9075) to prevent\n"
    "   overconfidence, and Shannon Predictive Entropy to flag uncertain diagnoses. If a farmer selects Potato but the leaf\n"
    "   looks like Tomato, our Crop Conflict Protocol immediately suppresses synthetic chemical guidance to avoid crop damage.\n"
    "4. Agronomic Modeling & Audit: We calculate an Agronomic Vulnerability Index (AVI, 0-100) combining pathogen severity,\n"
    "   phenological growth stage, and rainfall stress, and anchor each record into an SHA-256 cryptographic audit ledger.\n\n"
    "All 52 automated tests are passing with 100% success rate, verifying the full end-to-end architecture.\""
)
ax.text(0.07, 0.205, pitch_2m, color='#212121', fontsize=8.2, transform=ax.transAxes, linespacing=1.28)

# Core Student Tip
ax.add_patch(patches.Rectangle((0.05, 0.05), 0.9, 0.12, color='#FFF3E0', ec='#E65100', lw=1, transform=ax.transAxes))
ax.text(0.07, 0.14, "GOLDEN DEFENSE RULE FOR TOMORROW", color='#E65100', fontsize=9.5, weight='bold', transform=ax.transAxes)
tip_text = (
    "• Speak naturally: Do not sound like you are reciting a textbook. Explain it as an engineer who built and tested it.\n"
    "• Be 100% honest about accuracy: When asked why models struggle with unseen images, do not make excuses. Explain\n"
    "  the PlantVillage laboratory dark-cardboard domain shift and Solanaceae botanical foliar homology, and explain\n"
    "  how your safeguards (blur filter, chlorophyll check, entropy gating, crop conflict protocol) protect the farmer."
)
ax.text(0.07, 0.065, tip_text, color='#212121', fontsize=8.2, transform=ax.transAxes, linespacing=1.3)

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 2: SYSTEM ARCHITECTURE & DATA FLOW
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "2. End-to-End System Architecture & Data Movement", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

# ASCII / Boxed Diagram
arch_text = (
    "+-------------------------------------------------------------------------------------------------------+\n"
    "|                                   KRISHIAI END-TO-END PIPELINE ARCHITECTURE                            |\n"
    "+-------------------------------------------------------------------------------------------------------+\n"
    "                                                                                                         \n"
    "  [ FARMER CLIENT ] ──► Form POST / WebRTC Camera: Leaf Image + Agricultural Inputs (Crop, Stage, Weather)\n"
    "         │                                                                                               \n"
    "         ▼                                                                                               \n"
    "  [ FLASK BACKEND ROUTER ] (backend/app/routes/api_routes.py -> @api_bp.route('/analyze'))               \n"
    "         │                                                                                               \n"
    "         ├─► 1. AUTHENTICATION & RBAC: Verifies active session cookie & farmer user_id                   \n"
    "         │                                                                                               \n"
    "         ├─► 2. IMAGE INTEGRITY & VALIDATION (ai/inference/image_validator.py):                          \n"
    "         │        • Verifies format (JPEG/PNG/WEBP), decodability, resolution (>=64x64px), size (<16MB)   \n"
    "         │        • Laplacian Blur Variance: var(conv2d(img, Lap)) >= 0.00015                            \n"
    "         │        • HSV Foliar Coverage: Chlorophyll green/yellow pixel ratio >= 15%                     \n"
    "         │                                                                                               \n"
    "         ├─► 3. TENSOR PREPROCESSING (ai/preprocessing/transforms.py):                                   \n"
    "         │        • EXIF Transposition: Auto-rotates mobile photos to true vertical orientation           \n"
    "         │        • Neutral White-Matte: Eliminates black-border alpha transparency artifacts            \n"
    "         │        • Resize 224x224 & ImageNet Norm: mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225]    \n"
    "         │                                                                                               \n"
    "         ├─► 4. PYTORCH DEEP INFERENCE (ai/inference/predictor.py -> KrishiCropNet / MobileNetV2):      \n"
    "         │        • 1280 Features -> Linear(1280, 128) -> ReLU -> Dropout(0.2) -> Linear(128, 14)       \n"
    "         │        • Post-Hoc Temperature Scaling: scaled_logits = raw_logits / 0.9075                    \n"
    "         │        • Predictive Shannon Entropy: H(p) = -sum(p*ln(p))/ln(14) <= 0.72                      \n"
    "         │        • Crop Conflict Auditing: Checks User Selected Crop vs AI Detected Foliar Canopy        \n"
    "         │                                                                                               \n"
    "         ├─► 5. YIELD MODELING (AVI) (backend/app/services/yield_service.py):                            \n"
    "         │        • AVI = (P_base * Confidence * M_stage) + Microclimate Stress + Management Mitigation  \n"
    "         │        • Categorizes into 4 qualitative risk bands (Minimal <8, Moderate, High, Severe >=42)  \n"
    "         │                                                                                               \n"
    "         ├─► 6. DECISION SUPPORT SERVICE (backend/app/services/decision_service.py):                     \n"
    "         │        • Generates Cultural Sanitation, Biocontrols, and Chemical Safety with Mandatory PPE   \n"
    "         │        • Safety Hold: Suppresses synthetic chemicals if crop conflict or low confidence       \n"
    "         │                                                                                               \n"
    "         ├─► 7. DATABASE PERSISTENCE (backend/app/services/db_service.py):                               \n"
    "         │        • Stores record in SQLite crop_analyses table linked to authenticated user_id           \n"
    "         │                                                                                               \n"
    "         └─► 8. CRYPTOGRAPHIC AUDIT MINING (backend/app/services/blockchain_service.py):                 \n"
    "                  • Computes raw Image SHA-256 digest & Mines Block (PoW difficulty 2, prefix '00')       \n"
    "                  • Updates crop_analyses with blockchain_block_index & blockchain_hash                  \n"
    "                                                                                                         \n"
    "  [ JSON RESPONSE ] ──► Frontend displays Results View (/results/<id>) with strict ownership protection  \n"
    "+-------------------------------------------------------------------------------------------------------+\n"
)
ax.add_patch(patches.Rectangle((0.05, 0.38), 0.9, 0.50, color='#FAFAFA', ec='#BDBDBD', lw=1, transform=ax.transAxes))
ax.text(0.065, 0.40, arch_text, color='#212121', fontfamily='monospace', fontsize=6.8, transform=ax.transAxes, linespacing=1.2)

# Step-by-step Data Movement Explanation
ax.text(0.05, 0.34, "Step-by-Step Data Movement Explanation:", color='#1B5E20', fontsize=11, weight='bold', transform=ax.transAxes)
step_expl = (
    "1. User Action: Farmer takes a photo with the live camera or uploads a JPEG/PNG and submits crop & weather data.\n"
    "2. Frontend -> Backend: JavaScript packages data into FormData and sends HTTP POST to /api/analyze with session cookie.\n"
    "3. Quality Check: image_validator.py runs Laplacian blur check and HSV foliar mask before AI inference.\n"
    "4. Tensor Transformation: transforms.py transposes EXIF rotation, pastes transparent PNGs onto white matte, and standardizes tensor.\n"
    "5. Model Prediction: KrishiPredictor executes forward pass, scales logits by T=0.9075, checks Shannon entropy, and flags crop conflicts.\n"
    "6. Agronomic Modeling: yield_service.py calculates AVI (0-100) combining pathogen severity, phenological stage, and rainfall.\n"
    "7. Advisory: decision_service.py loads crop_advisories.json and enforces safety holds if a crop conflict is detected.\n"
    "8. Persistence & Audit: db_service.py writes to SQLite, and blockchain_service.py hashes the image and mines an audit block."
)
ax.text(0.05, 0.12, step_expl, color='#212121', fontsize=8.2, transform=ax.transAxes, linespacing=1.3)

# Reviewer Tip
ax.add_patch(patches.Rectangle((0.05, 0.04), 0.9, 0.065, color='#E8F5E9', ec='#2E7D32', lw=1, transform=ax.transAxes))
ax.text(0.07, 0.055, "VIVA TIP: Faculty will ask: 'Why did you decouple validation, inference, and yield modeling?'\n"
                      "Answer: 'Decoupling ensures separation of concerns: image validation prevents wasted compute on bad inputs, "
                      "and agronomic modeling remains independent of model architecture changes.'",
        color='#1B5E20', fontsize=8, weight='bold', transform=ax.transAxes)

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 3: TECHNOLOGIES & SELECTION RATIONALE
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "3. Confirmed Technologies Used & Selection Rationale", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)
ax.text(0.05, 0.875, "Every technology below is confirmed directly from requirements.txt, configuration, and source code evidence:", 
        color='#616161', fontsize=9, style='italic', transform=ax.transAxes)

# Table Header
ax.add_patch(patches.Rectangle((0.05, 0.81), 0.9, 0.045, color='#1B5E20', transform=ax.transAxes))
ax.text(0.06, 0.825, "Technology", color='white', fontsize=8.5, weight='bold', transform=ax.transAxes)
ax.text(0.24, 0.825, "Why We Selected It", color='white', fontsize=8.5, weight='bold', transform=ax.transAxes)
ax.text(0.56, 0.825, "Actual File / Code Location", color='white', fontsize=8.5, weight='bold', transform=ax.transAxes)
ax.text(0.80, 0.825, "How It Works in KrishiAI", color='white', fontsize=8.5, weight='bold', transform=ax.transAxes)

tech_rows = [
    ("Python 3.12 / 3.13", "Standard language for deep learning & web microservices with extensive vision libraries.", "Project runtime, run.py", "Executes Flask server, PyTorch graphs, and database transactions."),
    ("Flask 3.0.3", "Lightweight, WSGI microframework without heavy enterprise bloat; fast request routing.", "backend/app/__init__.py, routes/", "Provides RESTful endpoints (/api/analyze), sessions, and Jinja templates."),
    ("PyTorch 2.7.1 (CPU)", "Dynamic computational graph, fast CPU inference, standard for CV research.", "ai/models/crop_net.py, predictor.py", "Instantiates MobileNetV2 graph, loads weights, executes forward pass."),
    ("Torchvision 0.22.1", "Pre-trained vision backbones & tensor transforms matching ImageNet distribution.", "ai/preprocessing/transforms.py", "Provides MobileNetV2 base weights, ToTensor, and ImageNet standardization."),
    ("Pillow (PIL) 10.4.0", "Python standard library for decoding/saving images and reading EXIF metadata.", "ai/inference/image_validator.py", "Reads JPEG/PNG/WEBP files, transposes EXIF orientation, handles alpha matte."),
    ("OpenCV 4.10.0-hl", "Fast spatial color-space manipulation and pixel mask operations.", "ai/inference/image_validator.py", "Converts RGB to HSV to measure chlorophyll and necrosis foliar ratios."),
    ("SQLite 3", "Zero-configuration, serverless, self-contained ACID SQL database; reliable for edge.", "database/krishiai.db, init_db.py", "Stores user accounts, full diagnostic histories, logs, and blockchain blocks."),
    ("Werkzeug 3.0.4", "Battle-tested security utilities for password hashing and secure uploads.", "backend/app/services/auth_service.py", "Hashes farmer passwords using PBKDF2:SHA256 and sanitizes filenames."),
    ("NumPy 1.26.4", "High-performance vectorized operations on multi-dimensional array tensors.", "ai/inference/image_validator.py", "Vectorized pixel thresholding for foliar vegetation and necrotic lesions."),
    ("Pandas 2.2.2", "Tabular data manipulation and CSV matrix generation for performance reports.", "scripts/generate_evidence_register.py", "Processes evaluation datasets and tabulates confusion matrices and metrics.")
]

y_pos = 0.765
for tech, why, loc, role in tech_rows:
    ax.add_patch(patches.Rectangle((0.05, y_pos), 0.9, 0.045, color='#F9FBE7' if tech.startswith("Py") else '#FFFFFF', ec='#E0E0E0', lw=0.5, transform=ax.transAxes))
    ax.text(0.06, y_pos + 0.012, tech, color='#1B5E20', fontsize=8, weight='bold', transform=ax.transAxes)
    ax.text(0.24, y_pos + 0.012, why, color='#212121', fontsize=7.2, transform=ax.transAxes)
    ax.text(0.56, y_pos + 0.012, loc, color='#0D47A1', fontsize=7.2, fontfamily='monospace', transform=ax.transAxes)
    ax.text(0.80, y_pos + 0.012, role, color='#212121', fontsize=7.2, transform=ax.transAxes)
    y_pos -= 0.048

# Technology Defense Q&A
ax.text(0.05, 0.26, "Key Reviewer Questions on Technologies:", color='#1B5E20', fontsize=11, weight='bold', transform=ax.transAxes)

qa_tech = [
    ("Why did you choose SQLite over PostgreSQL or MySQL?",
     "SQLite is serverless, zero-configuration, and self-contained in a single file. For edge deployment in rural agriculture, it requires no external database server process, has virtually zero maintenance, and provides full ACID transactions. If needed, the application uses generic SQL and can easily migrate to PostgreSQL."),
    ("Why did you choose Flask over Django?",
     "Django is a heavy, monolithic framework with many built-in components (ORM, admin panel, auth) that add unnecessary complexity. Flask is a lightweight microframework that gave us complete freedom to architect our own modular services (PyTorch predictor, AVI calculator, blockchain ledger) without bloat."),
    ("Why did you choose PyTorch over TensorFlow / Keras?",
     "PyTorch has a dynamic computational graph (eager execution) which makes debugging and inspection significantly easier. Its torchvision ecosystem provides seamless model building, and its CPU inference engine is exceptionally fast and lightweight for embedded or local server deployment.")
]

y_q = 0.21
for q, a in qa_tech:
    ax.text(0.05, y_q, f"• Q: {q}", color='#0D47A1', fontsize=8.5, weight='bold', transform=ax.transAxes)
    ax.text(0.07, y_q - 0.035, f"Spoken Answer: \"{a}\"", color='#212121', fontsize=7.8, transform=ax.transAxes, linespacing=1.2)
    y_q -= 0.065

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 4: DEEP LEARNING MODEL & MOBILENETV2
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "4. Deep Learning Model & MobileNetV2 Architecture", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

# Model architecture box
ax.add_patch(patches.Rectangle((0.05, 0.68), 0.9, 0.20, color='#F1F8E9', ec='#2E7D32', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.84, "KRISHICROPNET ARCHITECTURE (ai/models/crop_net.py)", color='#1B5E20', fontsize=10, weight='bold', transform=ax.transAxes)
model_desc = (
    "• Base Backbone: torchvision.models.mobilenet_v2 pre-trained on ImageNet (3.5M parameters, 9.8MB weights file).\n"
    "• Inverted Residuals: 1x1 expansion to higher dimension -> 3x3 Depthwise Separable Conv -> 1x1 projection back.\n"
    "• Linear Bottleneck: Final projection layer avoids non-linear ReLU to prevent destroying foliar visual representations.\n"
    "• Custom Classification Head:\n"
    "    Linear(in_features=1280, out_features=128) -> ReLU() -> Dropout(p=0.20) -> Linear(in_features=128, out_features=14)\n"
    "• Checkpoint File: ai/models/weights/krishi_model.pth (9.79 MB) | Input Resolution: 224 x 224 x 3 RGB"
)
ax.text(0.07, 0.70, model_desc, color='#212121', fontsize=8.2, transform=ax.transAxes, linespacing=1.35)

# Target 14 Classes Table
ax.text(0.05, 0.64, "Target 14 Classes Across 5 Crops (ai/models/weights/class_mapping.json):", color='#1B5E20', fontsize=10.5, weight='bold', transform=ax.transAxes)

ax.add_patch(patches.Rectangle((0.05, 0.59), 0.9, 0.035, color='#1B5E20', transform=ax.transAxes))
ax.text(0.06, 0.602, "Idx", color='white', fontsize=8, weight='bold', transform=ax.transAxes)
ax.text(0.12, 0.602, "Class Identifier", color='white', fontsize=8, weight='bold', transform=ax.transAxes)
ax.text(0.38, 0.602, "Crop", color='white', fontsize=8, weight='bold', transform=ax.transAxes)
ax.text(0.52, 0.602, "Pathological Foliar Symptom / Manifestation", color='white', fontsize=8, weight='bold', transform=ax.transAxes)

class_data = [
    ("0", "Corn___Common_rust", "Corn", "Puccinia sorghi fungal rust pustules erupting across maize blades"),
    ("1", "Corn___healthy", "Corn", "Healthy green maize foliage with intact parallel venation"),
    ("2", "Grape___Black_rot", "Grape", "Guignardia bidwellii circular necrotic leaf lesions with dark margins"),
    ("3", "Grape___Esca", "Grape", "Faeomoniella complex 'tiger-stripe' interveinal chlorosis and necrosis"),
    ("4", "Grape___Leaf_blight", "Grape", "Pseudocercospora vitis angular dark brown foliar lesions"),
    ("5", "Grape___healthy", "Grape", "Vigorous healthy grapevine leaf canopy"),
    ("6", "Pepper___Bacterial_spot", "Pepper", "Xanthomonas campestris small water-soaked foliar spots"),
    ("7", "Pepper___healthy", "Pepper", "Healthy chili / bell pepper foliar canopy"),
    ("8", "Potato___Early_blight", "Potato", "Alternaria solani concentric target-board dark brown lesions"),
    ("9", "Potato___Late_blight", "Potato", "Phytophthora infestans water-soaked necrotic collapsing tissue"),
    ("10", "Potato___healthy", "Potato", "Healthy compound potato leaflets"),
    ("11", "Tomato___Early_blight", "Tomato", "Alternaria solani target rings on tomato compound foliage"),
    ("12", "Tomato___Late_blight", "Tomato", "Phytophthora infestans rapid foliar water-soaked rot"),
    ("13", "Tomato___healthy", "Tomato", "Healthy serrated tomato leaflets with vigorous chlorophyll")
]

y_cls = 0.555
for idx, c_id, crp, sym in class_data:
    ax.add_patch(patches.Rectangle((0.05, y_cls), 0.9, 0.025, color='#F9FBE7' if int(idx)%2==0 else '#FFFFFF', ec='#E0E0E0', lw=0.5, transform=ax.transAxes))
    ax.text(0.06, y_cls + 0.007, idx, color='#1B5E20', fontsize=7.5, weight='bold', transform=ax.transAxes)
    ax.text(0.12, y_cls + 0.007, c_id, color='#212121', fontsize=7.5, fontfamily='monospace', transform=ax.transAxes)
    ax.text(0.38, y_cls + 0.007, crp, color='#0D47A1', fontsize=7.5, weight='bold', transform=ax.transAxes)
    ax.text(0.52, y_cls + 0.007, sym, color='#212121', fontsize=7.2, transform=ax.transAxes)
    y_cls -= 0.026

# Calibration & Safeguards Box
ax.add_patch(patches.Rectangle((0.05, 0.04), 0.9, 0.15, color='#FFF8E1', ec='#FFA000', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.155, "MATHEMATICAL CALIBRATION & SAFEGUARDS (ai/inference/predictor.py)", color='#E65100', fontsize=9.5, weight='bold', transform=ax.transAxes)
calib_text = (
    "1. Post-Hoc Temperature Scaling (Guo et al., 2017): Raw logits are divided by optimal temperature T* = 0.9075\n"
    "   (scaled_logits = z / 0.9075) prior to Softmax, lowering Expected Calibration Error (ECE) from 1.52% to 1.18%.\n"
    "2. Normalized Shannon Entropy Gating: H(p) = -sum(p_i * ln(p_i)) / ln(14). If H(p) > 0.72 or confidence < 45%,\n"
    "   the system marks is_uncertain: True, alerting the farmer that symptoms are ambiguous.\n"
    "3. Physical Foliar Consistency: If the model predicts necrotic disease but color analysis finds 0.0% necrotic tissue\n"
    "   and >60% chlorophyll, the system detects a background-induced false positive and withholds chemical advice."
)
ax.text(0.07, 0.055, calib_text, color='#212121', fontsize=7.8, transform=ax.transAxes, linespacing=1.3)

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 5: AVI & DISEASE ADVISORY
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "5. Agronomic Vulnerability Index (AVI) & Decision Support", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

# AVI Formula Box
ax.add_patch(patches.Rectangle((0.05, 0.58), 0.9, 0.30, color='#FFF8E1', ec='#FFA000', lw=1.5, transform=ax.transAxes))
ax.text(0.07, 0.84, "MATHEMATICAL FORMULATION OF AVI (backend/app/services/yield_service.py)", color='#E65100', fontsize=10.5, weight='bold', transform=ax.transAxes)
avi_math = (
    "AVI = min(85.0, max(0.0, (P_base * (0.5 + 0.5 * Confidence) * M_stage) + S_env + M_mitig))\n\n"
    "1. Base Foliar Pathogen Severity Potential (P_base in [0, 40]):\n"
    "   • Healthy: 0.0 | Early Blight: 22.0 | Common Rust: 26.0 | Bacterial Spot: 28.0\n"
    "   • Black Rot: 32.0 | Esca Trunk Disease: 35.0 | Late Blight: 40.0 (explosive oomycete)\n"
    "2. Phenological Growth Stage Multiplier (M_stage in [0.85, 1.25]):\n"
    "   • Flowering / Silking / Bulking / Fruiting: 1.25 (critical reproductive sink susceptibility)\n"
    "   • Vegetative / Seedling: 1.10 (moderate canopy establishment susceptibility)\n"
    "   • Maturation / Ripening / Harvest: 0.85 (yield sinks already fulfilled)\n"
    "3. Microclimatic Stress Adjustment (S_env in [0, 18]):\n"
    "   • Temperature Stress: +5.0 if Temp > 33°C or Temp < 12°C\n"
    "   • Moisture Stress: +5.0 if Rainfall < 35mm (drought stress) or +7.0 if Rainfall > 220mm (spore germination)\n"
    "4. Management Mitigation (M_mitig in [-5.5, +1.5]):\n"
    "   • Drip irrigation: -3.5 (minimizes foliar wetting) | Sprinkler irrigation: +1.5 (prolongs foliar wetness)\n"
    "   • Balanced NPK / Organic fertilizer: -2.0 (boosts systemic immune vigor)\n\n"
    "Qualitative Risk Bands: Minimal (<8.0), Moderate (8.0-21.9), High (22.0-41.9), Severe (>=42.0)"
)
ax.text(0.07, 0.595, avi_math, color='#212121', fontsize=7.8, transform=ax.transAxes, linespacing=1.25)

# Decision Support & Safety Crop Conflict Protocol
ax.add_patch(patches.Rectangle((0.05, 0.28), 0.9, 0.27, color='#FFEBEE', ec='#C62828', lw=1.5, transform=ax.transAxes))
ax.text(0.07, 0.51, "CRITICAL SAFETY SHIELD: CROP CONFLICT PROTOCOL (ai/inference/predictor.py)", color='#B71C1C', fontsize=10, weight='bold', transform=ax.transAxes)
conflict_text = (
    "THE REAL-WORLD PROBLEM:\n"
    "Potato and Tomato share compound leaf geometry and identical pathogens (Alternaria and Phytophthora).\n"
    "If a farmer selects 'Potato' but our unconstrained AI detects 'Tomato', applying tomato fungicides to potato fields\n"
    "can cause severe chemical crop burning (phytotoxicity) and violate CIBRC/EPA statutory pesticide label regulations.\n\n"
    "OUR IMPLEMENTED ENGINEERING SAFEGUARD:\n"
    "1. When user_crop != detected_crop, KrishiAI raises a Crop Conflict Flag.\n"
    "2. It displays a prominent warning on the results view explaining the foliar visual discrepancy.\n"
    "3. It computes the best candidate diagnosis restricted to the user's selected crop.\n"
    "4. Chemical Guidance Suppression: The system strictly withholds chemical pesticide recommendations, issuing a\n"
    "   mandatory advisory to consult an agricultural extension officer (KVK) before applying agrochemicals.\n"
    "5. Cultural sanitation and biological options are safely recommended instead."
)
ax.text(0.07, 0.295, conflict_text, color='#212121', fontsize=8, transform=ax.transAxes, linespacing=1.25)

# Reviewer Q&A Box
ax.add_patch(patches.Rectangle((0.05, 0.04), 0.9, 0.21, color='#E8F5E9', ec='#2E7D32', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.21, "VIVA Q&A: AGRONOMIC VULNERABILITY INDEX", color='#1B5E20', fontsize=9.5, weight='bold', transform=ax.transAxes)
avi_qa = (
    "Q: Why didn't you predict physical yield loss in kilograms per hectare?\n"
    "Best Spoken Answer: \"In plant pathology, physical harvest yield depends heavily on cultivar genetics, planting density,\n"
    "soil fertility, and management practices. A single photograph of a diseased leaf cannot scientifically measure harvest weight.\n"
    "Claiming exact kilograms would be unscientific and misleading to farmers. Instead, we compute a defensible Agronomic\n"
    "Vulnerability Index (AVI, 0-100) based on FAO epidemiological models, providing qualitative risk guidance with explicit disclaimers.\""
)
ax.text(0.07, 0.06, avi_qa, color='#212121', fontsize=8.2, transform=ax.transAxes, linespacing=1.3)

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 6: CRYPTOGRAPHIC AUDIT LEDGER & DATABASE
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "6. Cryptographic Audit Ledger & SQLite Database Architecture", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

# Cryptographic Ledger Box
ax.add_patch(patches.Rectangle((0.05, 0.58), 0.9, 0.30, color='#EDE7F6', ec='#512DA8', lw=1.5, transform=ax.transAxes))
ax.text(0.07, 0.84, "LOCAL CRYPTOGRAPHIC AUDIT LEDGER (backend/app/services/blockchain_service.py)", color='#4A148C', fontsize=10.5, weight='bold', transform=ax.transAxes)
ledger_text = (
    "PURPOSE & ARCHITECTURE:\n"
    "Ensures immutable recording of diagnostic outcomes, AVI risk assessments, and original image integrity hashes.\n"
    "Used for crop insurance verification, government subsidy audit trails, and preventing fraudulent diagnosis records.\n\n"
    "KEY MECHANISMS IMPLEMENTED IN CODE:\n"
    "1. Image SHA-256 Digest: When a leaf photo is uploaded, we compute its full binary SHA-256 hash before inference.\n"
    "2. Block Structure: block_index, timestamp (ISO UTC), data_json (analysis_id, crop, disease, confidence, AVI, image_hash),\n"
    "   previous_hash, block_hash, and nonce.\n"
    "3. Proof-of-Work Mining: Nonce increments until block_hash satisfies difficulty = 2 (prefix '00').\n"
    "   block_hash = SHA256(index + timestamp + data_json + previous_hash + nonce)\n"
    "4. Tamper Detection & Repair: verify_chain_integrity() iterates through all blocks, recalculating hashes and verifying\n"
    "   previous_hash chaining. If any SQLite row is altered, the system flags the tampered block index immediately.\n"
    "5. Web Demonstration: Admin can click 'Simulate Tampering' on block #1 to demonstrate instant detection, and 'Restore'."
)
ax.text(0.07, 0.595, ledger_text, color='#212121', fontsize=8, transform=ax.transAxes, linespacing=1.28)

# Database Schema Box
ax.add_patch(patches.Rectangle((0.05, 0.24), 0.9, 0.31, color='#F3E5F5', ec='#7B1FA2', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.51, "SQLITE DATABASE SCHEMA (database/krishiai.db, init_db.py)", color='#4A148C', fontsize=10, weight='bold', transform=ax.transAxes)
db_text = (
    "1. users: id (UUID PK), username (UNIQUE), email (UNIQUE), password_hash (PBKDF2), full_name, role, created_at.\n"
    "2. crop_analyses:\n"
    "   • Diagnostic: id (UUID PK), timestamp, user_id (FK), crop_type, growth_stage, soil_type, temperature, rainfall,\n"
    "     irrigation, fertilizer, image_filename, original_filename.\n"
    "   • AI Output: predicted_class, confidence, disease_status, health_category, top_predictions (JSON), model_version.\n"
    "   • Agronomic: yield_impact_pct (AVI), yield_risk_level, estimated_yield_loss_range, decision_support (JSON).\n"
    "   • Audit Linkage: blockchain_block_index, blockchain_hash, expert_notes, expert_reviewed_by, reviewed_at.\n"
    "3. blockchain_blocks: block_index (PK), timestamp, data_json, previous_hash, block_hash, nonce.\n"
    "4. audit_logs: id (PK), timestamp, user_id, username, ip_address, event_type, details.\n\n"
    "IDEMPOTENT BOOTSTRAPPING:\n"
    "database/init_db.py automatically creates tables, verifies schema columns, and seeds the genesis block on startup."
)
ax.text(0.07, 0.255, db_text, color='#212121', fontsize=7.8, transform=ax.transAxes, linespacing=1.25)

# Viva Warning Box
ax.add_patch(patches.Rectangle((0.05, 0.04), 0.9, 0.17, color='#FFEBEE', ec='#C62828', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.175, "CRITICAL VIVA WARNING: DO NOT CALL THIS 'ETHEREUM' OR 'BITCOIN'", color='#B71C1C', fontsize=9.5, weight='bold', transform=ax.transAxes)
warn_crypto = (
    "Common Mistake: Students say 'we built a decentralized Ethereum peer-to-peer cryptocurrency network.'\n"
    "Reviewer Rebuttal: 'Where are your distributed nodes? Where is Byzantine Fault Tolerance on SQLite?'\n"
    "Best Spoken Answer: \"Our system uses a Local SHA-256 Tamper-Evident Cryptographic Audit Ledger. It implements\n"
    "the core cryptographic primitives of blockchain—SHA-256 block hashing, parent hash linking, Proof-of-Work nonces,\n"
    "and chain integrity verification—to guarantee local evidentiary immutability for agricultural diagnostic records.\""
)
ax.text(0.07, 0.055, warn_crypto, color='#212121', fontsize=8, transform=ax.transAxes, linespacing=1.28)

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 7: REAL LIMITATIONS & HONEST DEFENSE
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "7. Real Limitations, Domain Shift & Honest Review Defense", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

# The Big Challenge Box
ax.add_patch(patches.Rectangle((0.05, 0.62), 0.9, 0.26, color='#FFF3E0', ec='#E65100', lw=1.5, transform=ax.transAxes))
ax.text(0.07, 0.84, "THE REVIEWER'S HARDEST CHALLENGE: 'WHY DOES IT FAIL ON UNSEEN MOBILE PHOTOS?'", color='#BF360C', fontsize=10.5, weight='bold', transform=ax.transAxes)
hard_challenge = (
    "The Question: \"Your model achieves 98.86% on test data, but when I upload a leaf photo taken right now on my phone,\n"
    "it predicts Tomato Late Blight with 99% confidence even though it is a healthy leaf or a potato. Why does it fail?\"\n\n"
    "THE 4-PART SCIENTIFIC TRUTH (What you must speak aloud):\n"
    "1. PlantVillage Laboratory Background Bias (Domain Shift):\n"
    "   The training set was photographed on uniform dark grey cardboard (RGB ~110, 0% white pixels). Real smartphone photos\n"
    "   taken on white paper or with bright sunlight shift normalized tensors to +2.64, saturating convolutional filters.\n"
    "2. Solanaceae Foliar Homology:\n"
    "   Potato and Tomato belong to the same genus Solanaceae, sharing compound serrated leaves and identical pathogens\n"
    "   (Alternaria solani and Phytophthora infestans), leading to foliar feature map overlap in deep embeddings.\n"
    "3. Mobile EXIF Orientation Distortion:\n"
    "   Smartphone cameras capture raw bitmaps in landscape and set EXIF orientation flags. Without transposition, leaves\n"
    "   are fed sideways into the neural network, distorting venation geometry.\n"
    "4. Uncalibrated Deep Softmax Overconfidence:\n"
    "   Deep CNNs push logits far apart, generating extreme probabilities (>99%) even under severe domain shift."
)
ax.text(0.07, 0.635, hard_challenge, color='#212121', fontsize=7.8, transform=ax.transAxes, linespacing=1.25)

# Our Implemented Engineering Solutions
ax.add_patch(patches.Rectangle((0.05, 0.32), 0.9, 0.27, color='#E8F5E9', ec='#2E7D32', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.55, "HOW KRISHIAI ADDRESSES THIS IN CODE (ENGINEERING_CHANGE_REPORT.md)", color='#1B5E20', fontsize=10, weight='bold', transform=ax.transAxes)
solutions_text = (
    "1. EXIF Auto-Transposition: In transforms.py, we apply ImageOps.exif_transpose before tensor conversion.\n"
    "2. Neutral White-Matte Compositing: RGBA PNG images are composited onto white matte to eliminate dark border artifacts.\n"
    "3. Pre-Inference Quality Gating: image_validator.py rejects blurry images (<0.00015 Laplacian variance) and non-leaf scenes.\n"
    "4. Post-Hoc Temperature Scaling: predictor.py scales logits by T=0.9075, dropping ECE from 1.52% to 1.18%.\n"
    "5. Predictive Shannon Entropy: Rejects ambiguous out-of-distribution leaf scenes if H(p) > 0.72.\n"
    "6. Physical Pathology Verification: If leaf has 0.0% necrotic tissue and >60% chlorophyll, chemical sprays are suppressed.\n"
    "7. Crop Conflict Protocol: If selected crop conflicts with AI detection, chemical advice is strictly withheld."
)
ax.text(0.07, 0.335, solutions_text, color='#212121', fontsize=8, transform=ax.transAxes, linespacing=1.28)

# Can Farmers Trust the System?
ax.add_patch(patches.Rectangle((0.05, 0.04), 0.9, 0.25, color='#E3F2FD', ec='#1565C0', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.25, "VIVA QUESTION: 'CAN FARMERS TRUST THIS SYSTEM IF ACCURACY NEEDS IMPROVEMENT?'", color='#0D47A1', fontsize=9.5, weight='bold', transform=ax.transAxes)
trust_ans = (
    "Best Spoken Answer:\n"
    "\"Yes, because KrishiAI was engineered with a 'Safety-First' architecture rather than blindly trusting neural predictions.\n"
    "In our system, deep learning is a decision-support aid, not an autonomous chemical sprayer.\n"
    "Whenever the model faces an out-of-distribution photo, an ambiguous symptom, or a crop species conflict, our system\n"
    "automatically suppresses synthetic pesticide recommendations, displays uncertainty warnings, and issues a statutory advisory\n"
    "to consult local agricultural extension officers (KVKs). This prevents the catastrophic outcomes of misdiagnosis while still\n"
    "giving farmers valuable early diagnostic screening and cultural sanitation guidance.\""
)
ax.text(0.07, 0.055, trust_ans, color='#212121', fontsize=8, transform=ax.transAxes, linespacing=1.28)

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 8: LIVE DEMONSTRATION SCRIPT
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "8. Step-by-Step Live Demonstration Script", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)
ax.text(0.05, 0.875, "Follow this exact sequence during your live presentation tomorrow to deliver a confident review:", 
        color='#616161', fontsize=9, style='italic', transform=ax.transAxes)

demo_steps = [
    ("Step 1: System Boot & Health Check Verification",
     "URL: http://127.0.0.1:5000/health\n"
     "What to say: \"Faculty, we start by verifying that our backend microservices are fully operational. Our health check endpoint returns HTTP 200 OK, confirming the SQLite database connection is active, PyTorch model weights are loaded, and the 14-class mapping is aligned.\"",
     "#F1F8E9", "#2E7D32"),
     
    ("Step 2: Authenticated Login & RBAC Security",
     "URL: http://127.0.0.1:5000/login (User: farmer1 | Pass: Password123!)\n"
     "What to say: \"KrishiAI enforces role-based access control. All diagnostic records and photographs are securely tied to the authenticated farmer's account using PBKDF2:SHA256 password hashing and session tokens.\"",
     "#E8F5E9", "#2E7D32"),

    ("Step 3: Submit Analysis with Genuine Diseased Leaf",
     "URL: http://127.0.0.1:5000/analysis (Crop: Tomato, Stage: Flowering, Rain: 180mm, Upload tomato early blight sample)\n"
     "What to say: \"We now upload a tomato leaf exhibiting early blight symptoms. Along with the image, we provide field microclimatic conditions—phenological stage, irrigation method, and rainfall—which our agronomic modeling engine uses to determine crop vulnerability.\"",
     "#E3F2FD", "#1565C0"),

    ("Step 4: Walk Through the Diagnostic Results View",
     "URL: http://127.0.0.1:5000/results/<id>\n"
     "What to say: \"The results view displays four integrated components: 1) AI Disease Diagnosis with temperature-calibrated confidence; 2) Agronomic Vulnerability Index (AVI) gauge and risk band; 3) Integrated Pest Management advice covering cultural sanitation and biological options; and 4) Chemical safety guidance with mandatory PPE requirements and statutory disclaimers.\"",
     "#EDE7F6", "#512DA8"),

    ("Step 5: Demonstrate the Cryptographic Audit Ledger",
     "URL: http://127.0.0.1:5000/blockchain\n"
     "What to say: \"Here is our local cryptographic audit ledger. Every diagnostic run mines a new block containing the SHA-256 hash of the uploaded leaf image, diagnostic outcome, and Proof-of-Work nonce. When we click 'Verify Chain Integrity', the system recalculates all hashes in sequence, confirming 100% cryptographic validity.\"",
     "#FFF8E1", "#FFA000"),

    ("Step 6: Demonstrate Safety Safeguards & Crop Conflict",
     "URL: http://127.0.0.1:5000/analysis (Select crop 'Potato', but upload 'Tomato' leaf photo)\n"
     "What to say: \"Now we demonstrate our safety safeguard. The farmer selected Potato, but our visual AI detects Tomato foliar characteristics. Notice that KrishiAI immediately flags a Crop Mismatch Safety Hold and suppresses synthetic chemical guidance. This prevents farmers from spraying inappropriate agrochemicals that would poison the crop and soil.\"",
     "#FFEBEE", "#C62828")
]

y_dm = 0.745
for s_title, s_content, bg_col, ec_col in demo_steps:
    ax.add_patch(patches.Rectangle((0.05, y_dm), 0.9, 0.11, color=bg_col, ec=ec_col, lw=1.2, transform=ax.transAxes))
    ax.text(0.07, y_dm + 0.085, s_title, color='#1B5E20' if bg_col=='#F1F8E9' else ('#B71C1C' if bg_col=='#FFEBEE' else '#0D47A1'), fontsize=8.8, weight='bold', transform=ax.transAxes)
    ax.text(0.07, y_dm + 0.015, s_content, color='#212121', fontsize=7.6, transform=ax.transAxes, linespacing=1.25)
    y_dm -= 0.125

# Backup image tip
ax.add_patch(patches.Rectangle((0.05, 0.03), 0.9, 0.065, color='#F9FBE7', ec='#9E9D24', lw=1, transform=ax.transAxes))
ax.text(0.07, 0.045, "PRO-TIP FOR LIVE DEMO: Keep 3 pre-verified images on your desktop:\n"
                      "1. real_Tomato___Early_blight.jpg (Demonstrates clean diagnosis & AVI)\n"
                      "2. test_tomato_leaf.jpg (Demonstrates camera capture / upload)\n"
                      "3. blurry_leaf.jpg (Demonstrates blur rejection safeguard)",
        color='#212121', fontsize=7.8, weight='bold', transform=ax.transAxes)

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 9: TOP 20 VIVA QUESTIONS & SPOKEN ANSWERS
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "9. Top 20 Faculty Viva Voce Questions & Spoken Answers", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

viva_top = [
    ("Q1: What is the primary objective of KrishiAI?",
     "\"The primary objective of KrishiAI is to provide an accessible, AI-driven precision agriculture platform that accurately diagnoses crop diseases from foliar photographs, evaluates qualitative yield vulnerability through an Agronomic Vulnerability Index, provides safe pest management advisories, and maintains a cryptographic audit ledger of all evaluations.\""),
     
    ("Q2: Why did you choose MobileNetV2 over ResNet or VGG?",
     "\"We chose MobileNetV2 because of its lightweight architecture and high parameter efficiency. With inverted residuals and linear bottlenecks, it has only 3.5 million parameters and a 9.8 megabyte footprint, allowing fast CPU inference under 50 milliseconds on rural mobile devices, whereas ResNet50 requires 98 megabytes and heavy GPU compute.\""),

    ("Q3: How many crop classes does your model support?",
     "\"KrishiAI supports exactly 14 classes across 5 major crops: Corn, Grape, Pepper, Potato, and Tomato. This includes 9 fungal and bacterial diseases and 5 healthy crop categories, verified in our class mapping JSON file.\""),

    ("Q4: What happens if a farmer uploads a picture of a car or a face?",
     "\"Our system handles this at two levels: First, in pre-inference, our Image Validator converts the image to HSV and checks the foliar coverage ratio. If green, yellow, or chlorotic vegetation is below 15%, it flags a non-foliar warning. Second, after inference, if the predictive Shannon entropy exceeds 0.72 or confidence is under 45%, the system marks the result as uncertain and withholds chemical advice.\""),

    ("Q5: What is Temperature Scaling and why did you use it?",
     "\"Modern deep neural networks suffer from uncalibrated overconfidence due to cross-entropy loss pushing logit magnitudes apart. We applied Post-Hoc Temperature Scaling with an optimal temperature T* = 0.9075, dividing the raw logits by T before the Softmax function. This reduced our Expected Calibration Error from 1.52% to 1.18%, ensuring confidence percentages reflect true empirical accuracy.\""),

    ("Q6: What is the Agronomic Vulnerability Index (AVI)?",
     "\"The Agronomic Vulnerability Index is a computational risk score from 0 to 100 that models potential foliar yield impact. It multiplies the base pathogen severity potential—such as 40 for Late Blight or 22 for Early Blight—by the AI confidence score and a crop growth stage multiplier. We then add microclimatic stress for drought or excessive rain, and subtract management mitigations like drip irrigation.\""),

    ("Q7: Why did you implement a blockchain ledger on SQLite?",
     "\"In precision agriculture, diagnostic and treatment records must be tamper-evident for insurance verification and agronomic accountability. We implemented a local SHA-256 cryptographic audit ledger. Each diagnostic record includes the full SHA-256 digest of the uploaded leaf photograph, linked through previous block hashes and Proof-of-Work mining. If any database record is altered, verify_chain_integrity() immediately flags the tampered block.\""),

    ("Q8: How did you test and verify your project?",
     "\"We built a native automated test suite with 52 test cases covering unit tests, database transactions, AI preprocessing, inference calibration, route security, and end-to-end workflows. All 52 tests pass with 100% success rate in 17.97 seconds.\""),

    ("Q9: What happens if a farmer chooses 'Potato' but uploads a 'Tomato' leaf?",
     "\"Our system detects a Crop Conflict. If the user's selected crop contradicts the model's visual foliar detection, the application displays a warning highlighting the discrepancy, presents the best candidate diagnosis within the selected crop, and strictly suppresses chemical pesticide recommendations to prevent phytotoxicity and statutory label violations.\""),

    ("Q10: What would you improve with one more month?",
     "\"I would prioritize three enhancements: First, collect real-field mobile photos across Indian farms to fine-tune the model against complex soil and sunlight backgrounds. Second, apply 8-bit Post-Training Quantization (INT8 PTQ) to run inference directly in the mobile browser via ONNX Runtime Web. Third, expand crop coverage to include Rice, Wheat, Cotton, and Sugarcane.\"")
]

y_vq = 0.835
for q, a in viva_top:
    ax.text(0.05, y_vq, q, color='#0D47A1', fontsize=8.2, weight='bold', transform=ax.transAxes)
    ax.text(0.07, y_vq - 0.042, a, color='#212121', fontsize=7.4, transform=ax.transAxes, linespacing=1.2)
    y_vq -= 0.082

pdf.savefig(fig)
plt.close(fig)

# ==========================================
# PAGE 10: 1-PAGE QUICK REVISION SHEET
# ==========================================
fig, ax = create_page()

ax.text(0.05, 0.90, "10. Final 1-Page Quick Revision Sheet & Checklist", color='#1B5E20', fontsize=13, weight='bold', transform=ax.transAxes)

# 20 Terms Table (Compact 2-column)
ax.text(0.05, 0.865, "20 Essential Technical Terms to Remember:", color='#1B5E20', fontsize=9.5, weight='bold', transform=ax.transAxes)

terms_list = [
    ("MobileNetV2", "Lightweight CNN with inverted residuals & linear bottlenecks (~9.8MB)."),
    ("Inverted Residual", "Expands channels (1x1) -> Depthwise conv (3x3) -> Projects back (1x1)."),
    ("Linear Bottleneck", "Omitting ReLU in narrow projection layers to preserve visual features."),
    ("Temperature Scaling", "Calibrating softmax logits: z / T* (T*=0.9075) to fix overconfidence."),
    ("Predictive Entropy", "Shannon entropy H(p) measuring class ambiguity; flags uncertainty if > 0.72."),
    ("Laplacian Variance", "2D convolution edge detector measuring focus; rejects blur (<0.00015)."),
    ("HSV Foliar Mask", "Color space filtering measuring chlorophyll and necrotic tissue coverage."),
    ("AVI (0 to 100)", "Agronomic Vulnerability Index modeling qualitative foliar yield risk."),
    ("Domain Shift", "Difference between laboratory benchmark photos and field smartphone photos."),
    ("Foliar Homology", "Botanical similarity between compound leaves of same genus (Potato/Tomato)."),
    ("Proof-of-Work", "Cryptographic mining algorithm requiring block hash prefix '00' (diff=2)."),
    ("SHA-256", "Secure Hash Algorithm creating deterministic 64-character hexadecimal digest."),
    ("ImageNet Norm", "Zero-centering tensor using mean=[0.485,0.456,0.406] & std=[0.229,0.224,0.225]."),
    ("EXIF Transpose", "Auto-rotating mobile photos based on orientation metadata (flags 1-8)."),
    ("RBAC Security", "Role-Based Access Control enforcing farmer vs admin privileges."),
    ("PBKDF2:SHA256", "Key-stretching password hashing function preventing brute force attacks."),
    ("Macro F1-Score", "Unweighted average of F1 across 14 classes (achieved 98.85% on held-out split)."),
    ("Crop Conflict", "Safety hold suppressing chemicals when selected crop differs from visual AI."),
    ("IPM Guidance", "Integrated Pest Management combining cultural, biological, and chemical safety."),
    ("Idempotent Init", "Database service bootstrapping schema and genesis block safely without data loss.")
]

y_t = 0.835
for i in range(0, len(terms_list), 2):
    t1, m1 = terms_list[i]
    t2, m2 = terms_list[i+1]
    # Col 1
    ax.text(0.05, y_t, f"• {t1}:", color='#1B5E20', fontsize=7.5, weight='bold', transform=ax.transAxes)
    ax.text(0.20, y_t, m1, color='#212121', fontsize=7, transform=ax.transAxes)
    # Col 2
    ax.text(0.53, y_t, f"• {t2}:", color='#0D47A1', fontsize=7.5, weight='bold', transform=ax.transAxes)
    ax.text(0.68, y_t, m2, color='#212121', fontsize=7, transform=ax.transAxes)
    y_t -= 0.038

# 5 Golden Rules
ax.add_patch(patches.Rectangle((0.05, 0.23), 0.43, 0.20, color='#E8F5E9', ec='#2E7D32', lw=1.2, transform=ax.transAxes))
ax.text(0.07, 0.40, "FIVE GOLDEN RULES FOR TOMORROW", color='#1B5E20', fontsize=8.5, weight='bold', transform=ax.transAxes)
rules = (
    "1. Be 100% honest about accuracy: Explain domain shift\n"
    "   and foliar homology; show your safeguards.\n"
    "2. Emphasize systems engineering: Highlight WebRTC,\n"
    "   RBAC security, SQLite, and audit ledger.\n"
    "3. Point to automated tests: 52/52 tests passing.\n"
    "4. Frame AVI as decision support: An epidemiological\n"
    "   heuristic, not an empirical harvest scale.\n"
    "5. Keep calm: If a prediction fails live, demonstrate your\n"
    "   uncertainty safeguard gracefully."
)
ax.text(0.07, 0.245, rules, color='#212121', fontsize=7.5, transform=ax.transAxes, linespacing=1.25)

# 5 Mistakes to Avoid
ax.add_patch(patches.Rectangle((0.52, 0.23), 0.43, 0.20, color='#FFEBEE', ec='#C62828', lw=1.2, transform=ax.transAxes))
ax.text(0.54, 0.40, "FIVE MISTAKES TO STRICTLY AVOID", color='#B71C1C', fontsize=8.5, weight='bold', transform=ax.transAxes)
mistakes = (
    "1. Do NOT claim 100% accuracy on field images.\n"
    "2. Do NOT call your local ledger 'decentralized Ethereum.'\n"
    "   Call it a 'local SHA-256 cryptographic audit ledger.'\n"
    "3. Do NOT confuse Temperature Scaling with weather.\n"
    "4. Do NOT claim you trained from scratch without ImageNet.\n"
    "5. Do NOT read slides word-for-word. Look the faculty\n"
    "   in the eye and speak like an engineer."
)
ax.text(0.54, 0.245, mistakes, color='#212121', fontsize=7.5, transform=ax.transAxes, linespacing=1.25)

# Final Confidence Banner
ax.add_patch(patches.Rectangle((0.05, 0.05), 0.9, 0.15, color='#F1F8E9', ec='#2E7D32', lw=1.5, transform=ax.transAxes))
ax.text(0.5, 0.155, "YOU ARE READY FOR YOUR PROJECT REVIEW!", color='#1B5E20', fontsize=12, weight='bold', ha='center', transform=ax.transAxes)
ax.text(0.5, 0.125, "You have an authentic, defensible, production-quality project with 52/52 passing tests.", color='#2E7D32', fontsize=9, weight='bold', ha='center', transform=ax.transAxes)
ax.text(0.5, 0.095, "Speak confidently, explain your safeguards honestly, and demonstrate methodically.", color='#212121', fontsize=8.5, ha='center', transform=ax.transAxes)
ax.text(0.5, 0.065, "Good luck tomorrow! You are going to do exceptionally well.", color='#0D47A1', fontsize=9, weight='bold', style='italic', ha='center', transform=ax.transAxes)

pdf.savefig(fig)
plt.close(fig)

pdf.close()
print(f"[Success] Generated Complete PDF Document at: {PDF_PATH} ({current_page_num} Pages)")
