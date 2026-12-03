"""
Generate KrishiAI Evidence and Claims Register (.xlsx)
"""
import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOC_DIR = os.path.join(PROJECT_ROOT, "documentation")
os.makedirs(DOC_DIR, exist_ok=True)
OUT_PATH = os.path.join(DOC_DIR, "KrishiAI_Evidence_and_Claims_Register.xlsx")

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Evidence & Claims Register"
ws.views.sheetView[0].showGridLines = True

# Title Header
ws.merge_cells("A1:H1")
title_cell = ws["A1"]
title_cell.value = "KRISHIAI (PRJ-530) — SYSTEM CLAIMS & EMPIRICAL EVIDENCE REGISTER"
title_cell.font = Font(name="Calibri", size=15, bold=True, color="FFFFFF")
title_cell.fill = PatternFill(start_color="1B5E20", end_color="1B5E20", fill_type="solid")
title_cell.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[1].height = 36

# Subtitle
ws.merge_cells("A2:H2")
sub_cell = ws["A2"]
sub_cell.value = "Rigorous Audit of Source Code Implementation, Verified Metrics, Operational Boundaries, and Defensible Presentation Claims"
sub_cell.font = Font(name="Calibri", size=10, italic=True, color="333333")
sub_cell.fill = PatternFill(start_color="E8F5E9", end_color="E8F5E9", fill_type="solid")
sub_cell.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[2].height = 22

headers = [
    "Claim #",
    "Technical Claim",
    "Type of Claim",
    "Supporting Source File / Artifact",
    "Verification Method",
    "Evidence Observed",
    "Verification Status",
    "Safe Wording for Academic Viva & Report"
]

header_fill = PatternFill(start_color="2E7D32", end_color="2E7D32", fill_type="solid")
header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
thin_border = Border(
    left=Side(style='thin', color='DDDDDD'),
    right=Side(style='thin', color='DDDDDD'),
    top=Side(style='thin', color='DDDDDD'),
    bottom=Side(style='thin', color='DDDDDD')
)

ws.append([]) # Row 3 is blank spacer
ws.row_dimensions[3].height = 8

ws.append(headers) # Row 4
ws.row_dimensions[4].height = 28

for col_idx in range(1, len(headers) + 1):
    cell = ws.cell(row=4, column=col_idx)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

claims_data = [
    (
        "CLM-01",
        "System classifies 14 crop health & pathology categories across 5 crops (Corn, Grape, Pepper, Potato, Tomato).",
        "Model Scope",
        "ai/models/weights/class_mapping.json; ai/models/crop_net.py; ai/inference/predictor.py",
        "JSON file inspection; model checkpoint evaluation; class count audit.",
        "JSON contains 14 keys (0 to 13); weights tensor shape matches 14 output nodes; all 14 evaluated on test set.",
        "VERIFIED FACT",
        "The model classifies 14 distinct pathological and healthy foliar classes across five crop species."
    ),
    (
        "CLM-02",
        "The active dataset comprises 2,099 genuine leaf photographs sourced from PlantVillage (CC BY-SA 3.0).",
        "Dataset Provenance",
        "ai/dataset/data; ai/dataset/expand_dataset.py; ai/models/weights/model_metrics.json",
        "Automated file hash scanning and directory count audit via expand_dataset.py.",
        "Exact count: 1400 train (100/class) + 349 val (24-25/class) + 350 test (25/class) = 2,099 photographs.",
        "VERIFIED FACT",
        "The dataset contains 2,099 genuine real-world leaf photographs under CC BY-SA 3.0 open access."
    ),
    (
        "CLM-03",
        "Zero synthetic, procedurally drawn, or AI-generated image artifacts exist in the active dataset.",
        "Dataset Quality",
        "ai/dataset/data; ai/dataset/synthetic_backup (isolated)",
        "Audit of image files, exif metadata, and visual inspection of representative samples.",
        "All active images are natural camera captures from PlantVillage; synthetic artifacts remain quarantined.",
        "VERIFIED FACT",
        "The evaluation and active training splits utilize exclusively genuine photographic leaf images."
    ),
    (
        "CLM-04",
        "Zero data leakage exists between train, validation, and held-out test splits.",
        "Dataset Partitioning",
        "ai/dataset/expand_dataset.py (audit_dataset_splits)",
        "SHA-256 cryptographic hash computation across all 2,099 files across all splits.",
        "Zero hash overlap: Train ∩ Test = ∅, Train ∩ Val = ∅, Val ∩ Test = ∅. All 350 test samples are independent.",
        "VERIFIED FACT",
        "Dataset splits are verified strictly disjoint with zero cryptographic hash overlap across partitions."
    ),
    (
        "CLM-05",
        "Model achieves 98.57% accuracy on a held-out test set of 350 photographs.",
        "Model Performance",
        "ai/training/train.py (evaluate_on_test_split); ai/models/weights/model_metrics.json",
        "Automated forward-pass evaluation on 350 unseen test images (25 per class).",
        "345 / 350 correct predictions. 5 misclassifications confined to solanaceous blights.",
        "VERIFIED FACT",
        "On an independent held-out test set of 350 genuine photographs, the model achieved 98.57% test accuracy."
    ),
    (
        "CLM-06",
        "Macro precision is 98.66%, macro recall is 98.57%, and macro F1-score is 98.57%.",
        "Model Performance",
        "ai/models/weights/model_metrics.json; RESEARCH_PAPER_DRAFT.md",
        "Exact arithmetic calculation from confusion matrix in model_metrics.json.",
        "Corn, Grape, Pepper classes scored 100% F1; Potato 96-100%; Tomato 93.6-100%. Macro average = 98.57%.",
        "VERIFIED FACT",
        "The model demonstrates balanced diagnostic capability with 98.57% macro F1-score across all 14 classes."
    ),
    (
        "CLM-07",
        "MobileNetV2 backbone utilizes transfer learning with ImageNet pretrained weights.",
        "AI Architecture",
        "ai/models/crop_net.py (KrishiCropNet)",
        "Inspection of torchvision.models.mobilenet_v2 initialization.",
        "Backbone initialized with MobileNet_V2_Weights.DEFAULT; linear classifier head customized (1280->128->14).",
        "VERIFIED FACT",
        "KrishiCropNet adapts MobileNetV2 via transfer learning, fine-tuning feature representations for crop pathology."
    ),
    (
        "CLM-08",
        "Post-hoc temperature scaling (T* = 0.9162) calibrates predictive softmax probabilities.",
        "Uncertainty / Calibration",
        "ai/inference/predictor.py (OPTIMAL_TEMPERATURE); ai/training/train.py (calibrate_temperature)",
        "Negative Log-Likelihood (NLL) optimization via L-BFGS on 349 validation logits.",
        "Optimal temperature T* = 0.9162. Lowers validation Expected Calibration Error from 1.52% to 1.29%.",
        "VERIFIED FACT",
        "Probabilities are calibrated post-hoc using temperature scaling (T* = 0.9162) to curb overconfident predictions."
    ),
    (
        "CLM-09",
        "Pre-inference Laplacian blur variance filter flags defocussed or motion-blurred uploads.",
        "Input Validation",
        "ai/inference/image_validator.py (calculate_blur_variance); tests/unit/test_validation.py",
        "Discrete 3x3 Laplacian convolution on grayscale tensor; variance threshold = 0.00015.",
        "Severely blurred test inputs yield variance < 0.00015 and trigger descriptive blur advisory.",
        "VERIFIED FACT",
        "Pre-inference image quality audit evaluates Laplacian focus variance to screen out severely blurred foliage."
    ),
    (
        "CLM-10",
        "Pre-inference HSV color filter flags non-foliar uploads lacking plant pigmentation.",
        "Input Validation",
        "ai/inference/image_validator.py (calculate_foliar_ratio); tests/unit/test_validation.py",
        "HSV thresholding: Hue 15-135, Saturation > 30, Value > 25. Foliar ratio threshold = 0.15.",
        "Synthetic non-plant scenes (vehicles, arbitrary objects) score < 0.15 and are flagged as non-foliar.",
        "VERIFIED FACT",
        "Foliar coverage is assessed in HSV color space to warn users when uploaded images lack characteristic plant foliage."
    ),
    (
        "CLM-11",
        "Out-of-Distribution uncertainty flags inputs with MSP < 45% or normalized Shannon entropy > 0.72.",
        "OOD & Safety",
        "ai/inference/predictor.py; tests/ai/test_inference.py",
        "Formula H(p) = -sum(p * ln(p)) / ln(K); Maximum Softmax Probability thresholding.",
        "Ambiguous or OOD test inputs trigger is_uncertain = True and educational advisory hold.",
        "VERIFIED FACT",
        "Dual uncertainty criteria (Shannon entropy and MSP thresholding) flag ambiguous or unsupported foliar inputs."
    ),
    (
        "CLM-12",
        "System detects crop mismatches between user selection and model visual findings.",
        "Agronomic Safety",
        "ai/inference/predictor.py; backend/app/services/decision_service.py; tests/integration/test_e2e_workflow.py",
        "Unconstrained top-1 inference across all 14 classes compared against user-selected crop.",
        "Selecting 'Corn' for a Tomato leaf flags crop_conflict = True, shows alert banner, and retains visual findings.",
        "VERIFIED FACT",
        "Crop mismatch auditing detects discrepancies between farmer crop selection and AI visual foliar findings."
    ),
    (
        "CLM-13",
        "Chemical fungicide recommendations are suppressed whenever a crop mismatch occurs.",
        "Agronomic Safety",
        "backend/app/services/decision_service.py; tests/unit/test_recommendations.py",
        "Inspection of decision_service.py lines 71-96; integration test verification.",
        "Chemical guidance is replaced with statutory safety hold to prevent phytotoxic cross-crop spraying.",
        "VERIFIED FACT",
        "Cross-crop chemical recommendations are automatically suppressed to uphold pesticide label compliance."
    ),
    (
        "CLM-14",
        "Within-crop alternate candidate diagnostics are computed and displayed during crop conflicts.",
        "Decision Support",
        "ai/inference/predictor.py (selected_crop_candidate); frontend/templates/results.html",
        "Slicing calibrated softmax distribution across indices matching user-selected crop.",
        "Displays best candidate within user's crop with an explicit disclaimer that it is an unconfirmed candidate.",
        "VERIFIED FACT",
        "When conflicts arise, the system surfaces within-crop candidate probabilities as auxiliary diagnostic references."
    ),
    (
        "CLM-15",
        "Agronomic Vulnerability Index (AVI, 0-100) models foliar pathology vulnerability transparently.",
        "Vulnerability Modeling",
        "backend/app/services/yield_service.py; tests/unit/test_yield.py",
        "Equation: min(85, max(0, P_base * (0.5 + 0.5*conf) * M_stage + S_env + M_mitig)).",
        "Deterministic computation incorporating pathogen severity, phenology, microclimate, and irrigation.",
        "REASONABLE INTERPRETATION",
        "AVI is a computational vulnerability score synthesizing literature-based risk factors for decision support."
    ),
    (
        "CLM-16",
        "Yield-loss percentages are empirical physical harvest measurements.",
        "Agronomic Scope",
        "backend/app/services/yield_service.py",
        "Code inspection of yield_service.py disclaimers and methodology description.",
        "The code explicitly documents AVI and loss ranges as heuristic qualitative bands, NOT sensor measurements.",
        "REFUTED / LIMITATION",
        "Do NOT claim exact harvest yield prediction. Describe AVI as a qualitative decision-support index."
    ),
    (
        "CLM-17",
        "Cryptographic audit ledger provides SHA-256 hash-chained block storage with Proof-of-Work.",
        "Security & Audit",
        "backend/app/services/blockchain_service.py; tests/unit/test_blockchain_ledger.py",
        "Calculation: hash = SHA-256(index + timestamp + data + prev_hash + nonce); difficulty = 2 ('00' prefix).",
        "Blocks are hash-linked; tampering with data_json invalidates chain; repair_chain re-mines valid nonces.",
        "VERIFIED FACT",
        "The system maintains a local SHA-256 hash-linked audit ledger providing tamper-evident diagnostic records."
    ),
    (
        "CLM-18",
        "The cryptographic ledger is a decentralized public blockchain network like Bitcoin or Ethereum.",
        "System Architecture",
        "backend/app/services/blockchain_service.py; database/init_db.py",
        "Code inspection of database connection and mining mechanism.",
        "Ledger is stored locally in SQLite table blockchain_blocks. It lacks peer-to-peer consensus across nodes.",
        "REFUTED / LIMITATION",
        "Do NOT call it a decentralized blockchain. Present it accurately as an application-level hash-linked audit ledger."
    ),
    (
        "CLM-19",
        "Farmer data ownership is enforced: farmers cannot access or delete other users' records.",
        "Cybersecurity & RBAC",
        "backend/app/routes/main_routes.py; backend/app/routes/api_routes.py; tests/integration/test_e2e_workflow.py",
        "Session user_id verification on /results/<id> and DELETE /api/analysis/<id>.",
        "Cross-user queries and deletions return HTTP 403 Forbidden and log UNAUTHORIZED_DELETE_ATTEMPT in audit_logs.",
        "VERIFIED FACT",
        "Role-based access control and strict user ownership isolation prevent cross-tenant record tampering."
    ),
    (
        "CLM-20",
        "Self-registration as an administrator is blocked.",
        "Cybersecurity",
        "backend/app/services/auth_service.py (register_user); tests/api/test_admin_security.py",
        "Attempting register_user with role='admin' and allow_admin=False returns validation error.",
        "Registration fails with 'Self-registration as administrator is strictly prohibited.' Default role is farmer.",
        "VERIFIED FACT",
        "Administrative privilege escalation via public registration is systematically prohibited."
    ),
    (
        "CLM-21",
        "OWASP security headers and CSRF protections are active on all HTTP requests.",
        "Cybersecurity",
        "backend/app/services/security_service.py; tests/api/test_routes.py",
        "Inspection of response headers: nosniff, SAMEORIGIN, X-XSS-Protection, strict-origin-when-cross-origin.",
        "All verified in automated test suite across public, protected, and API endpoints.",
        "VERIFIED FACT",
        "Standard OWASP defensive headers and CSRF verification protect the web application against common exploits."
    ),
    (
        "CLM-22",
        "All 52 automated test cases pass with 100% success rate.",
        "Quality Assurance",
        "tests/ (pytest 8.3.2; python 3.12.7)",
        "Execution of .venv/Scripts/python.exe -m pytest.",
        "Output: 52 passed in 454.02s. Zero failures, zero errors across AI, API, unit, DB, and integration suites.",
        "VERIFIED FACT",
        "The test suite comprises 52 automated tests covering AI, security, validation, and API routes with 100% pass rate."
    ),
    (
        "CLM-23",
        "Model performance generalises perfectly to extreme field occlusions and severe soil splatters.",
        "Operational Boundary",
        "RESEARCH_PAPER_DRAFT.md; docs/limitations.md",
        "Evaluation of dataset background conditions (PlantVillage controlled photography).",
        "PlantVillage images feature isolated leaves on uniform backgrounds; complex field lighting may elevate entropy.",
        "UNVERIFIED / ROADMAP",
        "State clearly that the model was validated on controlled photographs; field trials represent future work."
    )
]

status_colors = {
    "VERIFIED FACT": "E8F5E9",        # Soft Green
    "REASONABLE INTERPRETATION": "FFF9C4", # Soft Yellow
    "REFUTED / LIMITATION": "FFEBEE", # Soft Red
    "UNVERIFIED / ROADMAP": "E1F5FE"  # Soft Blue
}

status_text_colors = {
    "VERIFIED FACT": "1B5E20",
    "REASONABLE INTERPRETATION": "F57F17",
    "REFUTED / LIMITATION": "B71C1C",
    "UNVERIFIED / ROADMAP": "01579B"
}

row_start = 5
for row_idx, data in enumerate(claims_data, start=row_start):
    ws.append(list(data))
    ws.row_dimensions[row_idx].height = 42
    
    status = data[6]
    bg_color = status_colors.get(status, "FFFFFF")
    txt_color = status_text_colors.get(status, "000000")
    
    for col_idx in range(1, len(data) + 1):
        cell = ws.cell(row=row_idx, column=col_idx)
        cell.font = Font(name="Calibri", size=10)
        cell.border = thin_border
        
        # Claim ID centered
        if col_idx == 1:
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.font = Font(name="Calibri", size=10, bold=True)
        # Type centered
        elif col_idx == 3:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        # Status column special styling
        elif col_idx == 7:
            cell.fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
            cell.font = Font(name="Calibri", size=10, bold=True, color=txt_color)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

# Set optimal column widths
col_widths = [10, 32, 18, 28, 28, 36, 18, 36]
for idx, width in enumerate(col_widths, start=1):
    col_letter = get_column_letter(idx)
    ws.column_dimensions[col_letter].width = width

wb.save(OUT_PATH)
print(f"[Success] Generated Evidence & Claims Register at: {OUT_PATH}")
