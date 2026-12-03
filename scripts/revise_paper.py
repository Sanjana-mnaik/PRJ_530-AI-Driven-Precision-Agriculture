"""
revise_paper.py
Revises KrishiAI_IEEE_Paper (2).docx into KrishiAI_IEEE_Final.docx.
Preserves authentic IEEE A4 two-column template layout, styles, figures, tables, and references,
while fixing all technical audit mismatches, placeholders, formulas, test counts, and captions.
"""
import os
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

IN_DOCX = r"c:\PRJ-530\p\KrishiAI_IEEE_Paper (2).docx"
OUT_DOCX = r"c:\PRJ-530\p\KrishiAI_IEEE_Final.docx"

doc = docx.Document(IN_DOCX)
print(f"Loaded {IN_DOCX}: {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(doc.sections)} sections")

# Helper function to set run font properties
def format_run(run, font_name="Times New Roman", size_pt=10, bold=False, italic=False, color_rgb=None):
    run.font.name = font_name
    if size_pt:
        run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    if color_rgb:
        run.font.color.rgb = color_rgb

# 1. Author Block Fix (P4)
p_author2 = doc.paragraphs[4]
p_author2.text = "Dr. Arivarasan S, Assistant Professor\nSchool of Computer Science & Engineering\nPresidency University\nBengaluru, Karnataka, India\narivarasan.selvam@gmail.com"

# 2. Fix em-dash in Abstract (P7) and Keywords (P8)
p_abs = doc.paragraphs[7]
abs_text = p_abs.text
if abs_text.startswith("Abstract") and not abs_text.startswith("Abstract—"):
    abs_text = abs_text.replace("Abstract", "Abstract—").replace("Abstract -", "Abstract—").replace("Abstract-", "Abstract—")
    p_abs.text = abs_text

p_kw = doc.paragraphs[8]
kw_text = p_kw.text
if kw_text.startswith("Keywords") and not kw_text.startswith("Keywords—"):
    kw_text = kw_text.replace("Keywords", "Keywords—").replace("Keywords -", "Keywords—").replace("Keywords-", "Keywords—")
    p_kw.text = kw_text

# 3. Section Headings (Roman Numerals and Letters)
headings_map = {
    "Introduction": "I.  INTRODUCTION",
    "Related Work": "II.  RELATED WORK",
    "Accuracy and the Field Gap": "A.  Accuracy and the Field Gap",
    "Lightweight Models, Calibration and Uncertainty": "B.  Lightweight Models, Calibration and Uncertainty",
    "Decision Support, Risk and Record Keeping": "C.  Decision Support, Risk and Record Keeping",
    "Gap and Positioning": "D.  Gap and Positioning",
    "System Design and Methods": "III.  SYSTEM DESIGN AND METHODS",
    "Design Rationale": "A.  Design Rationale",
    "Dataset and Split": "B.  Dataset and Split",
    "Implementation": "C.  Implementation and Pre-Inference Quality Checks",
    "Pre-Inference Quality Checks": "C.  Pre-Inference Quality Checks",
    "Classifier": "D.  Neural Architecture and Training Settings",
    "Calibration": "E.  Post-Hoc Probability Calibration",
    "Uncertainty Flags and Crop Conflict": "F.  Uncertainty Flags and Crop Conflict Protocol",
    "Agronomic Vulnerability Index": "G.  Agronomic Vulnerability Index (AVI)",
    "Tamper-Evident Ledger": "H.  Local Tamper-Evident Diagnostic Audit Ledger",
    "Evaluation Protocol": "I.  Evaluation Protocol",
    "Experimental Results": "IV.  EXPERIMENTAL RESULTS",
    "Held-Out Test Performance": "A.  Held-Out Test Performance",
    "Calibration": "B.  Probability Calibration Assessment",
    "Quality Checks and Crop Conflict": "C.  Pre-Inference Quality Gating and Crop Conflict Verification",
    "Software Tests": "E.  Automated Verification Test Suite",
    "Discussion": "V.  DISCUSSION",
    "Limitations and Threats to Validity": "VI.  LIMITATIONS AND THREATS TO VALIDITY",
    "Conclusion and Future Work": "VII.  CONCLUSION AND FUTURE WORK",
    "References": "REFERENCES"
}

all_paras = list(doc.paragraphs)

# Distinguish the two "Calibration" headings
exp_idx = [i for i, para in enumerate(all_paras) if "EXPERIMENTAL RESULTS" in para.text or "Experimental Results" in para.text]

for i, p in enumerate(all_paras):
    clean_text = p.text.strip()
    # Remove any existing duplicate prefix if present
    if clean_text.startswith("E.  "):
        clean_text = clean_text[4:].strip()
    
    if p.style.name == "Heading 1":
        for k, v in headings_map.items():
            if clean_text == k or clean_text.upper() == k.upper():
                p.text = v
                break
    elif p.style.name == "Heading 2":
        if clean_text == "Accuracy and the Field Gap":
            p.text = "A.  Accuracy and the Field Gap"
        elif clean_text == "Lightweight Models, Calibration and Uncertainty":
            p.text = "B.  Lightweight Models, Calibration and Uncertainty"
        elif clean_text == "Decision Support, Risk and Record Keeping":
            p.text = "C.  Decision Support, Risk and Record Keeping"
        elif clean_text == "Gap and Positioning":
            p.text = "D.  Gap and Positioning"
        elif clean_text == "Design Rationale":
            p.text = "A.  Design Rationale"
        elif clean_text == "Dataset and Split":
            p.text = "B.  Dataset and Split"
        elif clean_text == "Pre-Inference Quality Checks":
            p.text = "C.  Pre-Inference Quality Gating"
        elif clean_text == "Classifier":
            p.text = "D.  Neural Architecture and Training Settings"
        elif clean_text == "Calibration":
            if exp_idx and i < exp_idx[0]:
                p.text = "E.  Post-Hoc Probability Calibration"
            else:
                p.text = "B.  Probability Calibration Assessment"
        elif clean_text == "Uncertainty Flags and Crop Conflict":
            p.text = "F.  Uncertainty Flags and Crop Conflict Protocol"
        elif clean_text == "Agronomic Vulnerability Index":
            p.text = "G.  Agronomic Vulnerability Index (AVI)"
        elif clean_text == "Tamper-Evident Ledger":
            p.text = "H.  Local Tamper-Evident Diagnostic Audit Ledger"
        elif clean_text == "Evaluation Protocol":
            p.text = "I.  Evaluation Protocol"
        elif clean_text == "Held-Out Test Performance":
            p.text = "A.  Held-Out Test Performance and Error Analysis"
        elif clean_text == "Quality Checks and Crop Conflict":
            p.text = "C.  Pre-Inference Quality Gating and Crop Conflict Verification"
        elif clean_text == "Software Tests" or "Automated Verification Test Suite" in clean_text:
            p.text = "D.  Automated Verification Test Suite"
    elif p.style.name == "Heading 5" and clean_text.lower() == "references":
        p.text = "REFERENCES"


# 4. Table Captions
for p in doc.paragraphs:
    if p.style.name == "table head":
        text = p.text.strip()
        if "Verified Studies" in text and not text.startswith("TABLE I"):
            p.text = "TABLE I\n" + text.upper()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif "Safeguards, Triggers" in text and not text.startswith("TABLE II"):
            p.text = "TABLE II\n" + text.upper()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif "Per-Class Results" in text and not text.startswith("TABLE III"):
            p.text = "TABLE III\n" + text.upper()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# 5. Figure Captions
for p in doc.paragraphs:
    if p.style.name == "figure caption":
        text = p.text.strip()
        if "KrishiAI diagnosis pipeline" in text and not text.startswith("Fig. 1."):
            p.text = "Fig. 1.  " + text
        elif "Confusion matrix on the 350-image test split" in text and not text.startswith("Fig. 2."):
            p.text = "Fig. 2.  " + text

# 6. Ensure Fig. 1 is cited in body text
# Check P29/P33 area
for p in doc.paragraphs:
    if "The classifier is implemented in PyTorch" in p.text:
        p.text = "The overall operational diagnosis pipeline of KrishiAI is shown in Fig. 1. The classifier is implemented in PyTorch. The pre-inference quality checks are implemented in ai/inference/image_validator.py, the neural prediction and crop conflict logic in ai/inference/predictor.py, and the audit ledger in backend/app/services/blockchain_service.py; automated tests are executed via PyTest 8.3.2."

# 7. Section III-D: Replace placeholder and describe classifier head accurately
for p in doc.paragraphs:
    if "[Training settings" in p.text:
        p.text = ("The classifier backbone is MobileNetV2 [8], initialized with ImageNet-1K pretrained weights "
                  "(MobileNet_V2_Weights.DEFAULT, 2,223,872 backbone parameters). The original ImageNet classification layer is replaced "
                  "with a two-stage bottleneck classification head (ai/models/crop_net.py): an adaptive average pooling layer, dropout "
                  "(p = 0.2), a dense linear layer (Linear(1280, 128)), ReLU activation, a second dropout layer (p = 0.2), and a final linear "
                  "layer (Linear(128, 14)) producing 14 class logits z (165,000 head parameters, yielding 2,388,872 total parameters). "
                  "The entire network (backbone and classification head) is fine-tuned end-to-end. Training was executed using the AdamW optimizer "
                  "(initial learning rate η = 0.0008, weight decay λ = 1e-4) paired with a cosine annealing learning rate scheduler "
                  "(CosineAnnealingLR) across 4 epochs with mini-batch size 16 using cross-entropy loss (CrossEntropyLoss). "
                  "Input photographs are standardized through EXIF orientation transposition, composited onto a neutral white matte "
                  "if an alpha channel is present, resized to 224 × 224 pixels via bilinear interpolation, and normalized using standard ImageNet channel "
                  "statistics (μ = [0.485, 0.456, 0.406], σ = [0.229, 0.224, 0.225]). No fixed pseudo-random seed was pinned in train.py, "
                  "which is documented as an experimental reproducibility limitation.")

# 8. Section III-G: Fix AVI formula bound (85.0 instead of 100) and text
for p in doc.paragraphs:
    if p.style.name == "equation" and "AVI = min(100" in p.text:
        p.text = "\tAVI = min(85.0, max(0, Psev · Mstage + Senv + Mmit))\t(6)"

for p in doc.paragraphs:
    if "The Agronomic Vulnerability Index (AVI) is a rule-based score from 0 to 100" in p.text:
        p.text = ("The Agronomic Vulnerability Index (AVI) is a rule-based score bounded in [0.0, 85.0] intended to rank epidemiological risk, "
                  "not to estimate empirical harvest loss in kilograms per hectare,")

for p in doc.paragraphs:
    if "Scores below 8 are labelled Minimal" in p.text:
        p.text = ("Scores below 8.0 are labelled Minimal Vulnerability (Low Risk, < 5% estimated impact), 8.0 to below 22.0 Moderate (Active Monitoring, 8%–18%), "
                  "22.0 to below 42.0 High (Targeted Intervention, 20%–38%), and 42.0 or greater Severe Vulnerability (Urgent Protection, > 40%). "
                  "The maximum score is bounded by a ceiling of 85.0 in the source code (backend/app/services/yield_service.py#L90), ensuring that compounding stress "
                  "penalties do not scale into uninterpretable values. Healthy foliage follows AVI = max(0.0, min(15.0, Senv + Mmit)), while uncertain predictions "
                  "follow AVI = 15.0 + 0.5 · Senv. The formulation reflects general epidemiological principles of host stage and microclimatic stress [16], "
                  "but the numeric weights are heuristic design parameters and have not been calibrated against weigh-scale field harvest loss data.")

# 9. Section IV-E: Software Tests Count (52 instead of 46)
for p in doc.paragraphs:
    if "All 46 automated PyTest tests passed" in p.text:
        p.text = ("All 52 automated tests in the comprehensive verification suite (scripts/run_test_suite.py) passed with a 100% pass rate "
                  "(24.35 s execution time). The suite exercises 12 modules: pre-inference input validation and format gates (7 tests), "
                  "spatial preprocessing and neutral alpha compositing (5 tests), calibrated inference and crop conflict auditing (5 tests), "
                  "confidence formatting (1 test), AVI boundary caps and score calculations (3 tests), structured disease advisories and chemical "
                  "suppression holds (4 tests), user authentication and PBKDF2 password hashing (4 tests), cryptographic ledger mining, block linkage, "
                  "and tamper detection (3 tests), database initialization and CRUD persistence (2 tests), administrative security and role-based "
                  "access control (5 tests), API route security headers and protected redirects (9 tests), and end-to-end multi-crop workflows including "
                  "camera WebRTC capture (4 tests). These automated tests confirm software verification and determinism, while agronomic efficacy "
                  "remains subject to field trials.")

# 10. Combine Error Analysis & Domain Shift into Section IV-A
for p in doc.paragraphs:
    if "All five errors (Fig. 2) involve blight classes" in p.text:
        p.text = ("All five errors in the baseline milestone checkpoint (Fig. 2) involve blight classes: one potato early-blight image was predicted as late blight "
                  "and one late-blight image as early blight, and three tomato late-blight images were predicted as tomato early blight. An active fine-tuned candidate "
                  "checkpoint (ai/models/weights/krishi_model.pth) further resolved the potato late-blight misclassification, achieving 346 of 350 correct predictions "
                  "(98.86% overall test accuracy, 98.96% macro precision, 98.86% macro recall, and 98.85% macro F1-score), leaving only 4 Solanaceae foliar errors. "
                  "The biological cause is high morphological homology between early and late blight concentric necrotic lesions across Solanaceae foliar tissue. "
                  "To evaluate vulnerability to domain shift outside controlled laboratory cardboard, 22 real-world tomato leaf photographs "
                  "(Early Blight N=8, Late Blight N=7, Healthy N=7) captured against ambient white desk surfaces were audited "
                  "(scripts/audit_tomato_failure_cases.py). Under these uncontrolled white backgrounds, overall accuracy collapsed to 31.8% (7 of 22 correct). "
                  "Early Blight (0/8) and Healthy foliage (0/7) were 100% misclassified as Late Blight, while Late Blight achieved 7/7 recall. "
                  "ImageNet normalization of white pixels (RGB > 215) creates extreme positive tensor values (z > +2.64) that falsely saturate Late Blight filters, "
                  "validating the necessity of KrishiAI's pre-inference foliar coverage filters and physical chlorophyll consistency checks.")


# Save modified document
doc.save(OUT_DOCX)
print(f"Successfully saved revised manuscript to {OUT_DOCX}!")
