# PRJ_530 — KrishiAI: AI-Driven Precision Agriculture System
## Crop Health Monitoring, Microclimate Risk Assessment, Defensible Yield Optimization & Real-Time Camera Detection

KrishiAI is an integrated, full-stack precision agriculture platform featuring deep learning computer vision, real-time camera disease detection, cryptographic audit ledgers, defensible yield loss risk evaluation, and role-based agronomic decision support.

---

## 🌿 Strict Real-Image-Only AI Architecture (Multi-Crop Expanded)
- **Verified Real Photographs Only:** Exclusively trained, validated, and evaluated on genuine leaf photographs sourced from the peer-reviewed **PlantVillage Open Access Repository** (Hughes & Salathé 2015, Penn State, CC BY-SA 3.0).
- **Zero Synthetic Data & Zero Leakage:** Strictly zero synthetic images. Mathematically verified **zero duplicate leakage** across train, validation, and test splits using SHA-256 digests.
- **14 Target Pathology Classes Across 5 Crops (Active Loaded Model):**
  1. `Corn___Common_rust` (*Puccinia sorghi*)
  2. `Corn___healthy`
  3. `Grape___Black_rot` (*Guignardia bidwellii*)
  4. `Grape___Esca` (*Phaeomoniella / Phaeoacremonium complex*)
  5. `Grape___Leaf_blight` (*Pseudocercospora vitis*)
  6. `Grape___healthy`
  7. `Pepper___Bacterial_spot` (*Xanthomonas campestris pv. vesicatoria*)
  8. `Pepper___healthy`
  9. `Potato___Early_blight` (*Alternaria solani*)
  10. `Potato___Late_blight` (*Phytophthora infestans*)
  11. `Potato___healthy`
  12. `Tomato___Early_blight` (*Alternaria solani*)
  13. `Tomato___Late_blight` (*Phytophthora infestans*)
  14. `Tomato___healthy`
- **Data Splits (2,099 Total Real Photographs):**
  - Training: 1,400 real photographs (100 per class)
  - Validation: 349 real photographs (24-25 per class)
  - Held-out Test Set: 350 real photographs (25 per class, 100% disjoint from training)
- **Held-Out Test Set Performance (350 Held-Out Real Photographs):**
  - **Overall Test Accuracy:** **98.57%** (345 / 350 correct)
  - **Macro Precision:** **98.66%**
  - **Macro Recall:** **98.57%**
  - **Macro F1-Score:** **98.57%**
- **Probability Calibration via Temperature Scaling:**
  - Optimal Temperature $T^* = 0.9162$ (calibrated on real validation data via Negative Log-Likelihood minimization).
  - Effectively lowers Expected Calibration Error (ECE) and prevents overconfident false diagnosis.

---

## 🛡️ Image Quality, OOD Uncertainty & Crop Conflict Safeguards
- **Pre-Inference Quality Validation (`ai/inference/image_validator.py`):**
  - Validates format (JPEG, PNG, WEBP), file size, and minimum resolution (>= 64x64px).
  - **Laplacian Blur Variance ($\sigma^2_{Laplacian}$):** Measures high-frequency spatial focus; flags unreadable or severely out-of-focus photographs ($\sigma^2 < 0.00015$).
  - **HSV Foliar Pigmentation Filter:** Computes green/yellow/brown plant pigment coverage; flags non-leaf inputs (< 15% foliar coverage).
- **Out-of-Distribution (OOD) Uncertainty Handling:**
  - Evaluates normalized predictive Shannon entropy $\bar{H}(p)$ and Maximum Softmax Probability (MSP).
  - Low confidence (< 45%) or high entropy (> 0.72) triggers a cautious advisory warning rather than asserting a false diagnosis.
- **Crop Conflict Detection:**
  - Predicts across all supported classes to detect the true foliar traits.
  - If the farmer's selected crop contradicts the AI model's visual finding, the system alerts the farmer, displays both candidate diagnoses, and asks for confirmation instead of silently forcing a prediction.

---

## 🌾 Structured Agronomic Decision Support & Defensible Yield Modeling
- **Structured Knowledge Base (`ai/recommendations/crop_advisories.json`):**
  - Causal agents, visual diagnostic keys, and diagnostic limitations.
  - Cultural sanitation and field management practices.
  - Biological control formulations.
  - Conditional chemical guidance with mandatory Personal Protective Equipment (PPE) protocols, label compliance, and pre-harvest intervals (PHI).
  - Specific operational thresholds for consulting local agricultural extension officers (KVKs).
- **Agronomic Vulnerability Index (AVI, 0–100):**
  - Transparent risk score based on FAO/ICAR foliar severity scaling, phenological growth stage susceptibility (vegetative vs. reproductive sink stages), microclimatic stress (temperature and moisture extremes), and management mitigation (drip irrigation, balanced fertilization).
  - Replaces arbitrary single-percentage loss claims with qualitative risk bands: Minimal, Moderate, High, and Severe Vulnerability.

---

## 🔒 Cryptographic Audit Ledger & Security
- **Verifiable Provenance:** Implements a local SHA-256 hash-chained tamper-evident audit ledger with Proof-of-Work nonces (difficulty = 2) in SQLite.
- **Image Integrity:** Computes SHA-256 digest of every submitted crop image and commits diagnostic parameters directly to block payloads.
- **Integrity Verification & Repair:** Built-in web dashboard at `/blockchain` and automated test suite that verifies previous-hash chaining, detects unauthorized modifications, and reconstructs valid chain state upon audit.
- **Server-Side Authorization & Privacy:**
  - Role-based permissions (`farmer`, `agronomist`, `admin`).
  - Public registration strictly rejects attempts to assign the `admin` role.
  - Farmers can view and delete only their own records (cross-user access returns `403 Forbidden`).
  - Confirmed record deletion logs `RECORD_DELETE` in audit logs, preserving an indelible audit trail.

---

## 🚀 Quick Start Guide (Windows / PowerShell)

### Prerequisites
- Windows 10/11
- Python 3.10+ (installed and on PATH)
- Git

### Option 1: One-Click Launcher (Recommended)
Double-click `start_project.bat` or run:
```cmd
start_project.bat
```

### Option 2: PowerShell Scripts
```powershell
# Automated setup (virtual env, dependencies, database, model verification)
.\scripts\setup.ps1

# Launch application server
.\scripts\run.ps1
```

### Option 3: Manual Step-by-Step
```powershell
# 1. Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download verified real dataset & train PyTorch MobileNetV2
python ai/dataset/download_real_dataset.py
python ai/training/train.py

# 4. Initialize database, tables, seed genesis block & default users
python database/init_db.py

# 5. Start Flask application server
python run.py
```

Open Web Interface: **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 🧪 Automated Testing
Run the complete automated test suite (52 tests covering AI inference, EXIF orientation handling, probability calibration, multi-crop Grape & Pepper validation, crop conflict detection, image quality validation, blur detection, database idempotency, API routes, authentication security, cryptographic ledger, record deletion, and end-to-end workflows):

```powershell
# Run with Python 3.10+ directly (no pytest installation required):
python scripts/run_test_suite.py

# Or if pytest is installed in your virtual environment:
pytest -v
```

Run comprehensive page and route verification:
```powershell
.\.venv\Scripts\python.exe verify_pages.py
```

Run dataset split audit and data leakage verification:
```powershell
.\.venv\Scripts\python.exe ai/dataset/expand_dataset.py
```

---

## 📁 Repository Architecture
```text
c:\PRJ-530/
├── ai/
│   ├── dataset/
│   │   ├── data/                 # Verified real PlantVillage photographs (train/val/test)
│   │   ├── download_real_dataset.py # Automated real-image downloader
│   │   ├── expand_dataset.py     # Dataset audit & SHA-256 leakage verification
│   │   ├── loader.py             # RealPlantDataset PyTorch DataLoader
│   │   └── MULTI_CROP_EXPANSION_GUIDE.md # Standard operating procedure for additional crops
│   ├── inference/
│   │   ├── image_validator.py    # Blur variance, foliar ratio & format validation
│   │   └── predictor.py          # Calibrated MobileNetV2 inference & crop conflict engine
│   ├── models/
│   │   ├── crop_net.py           # MobileNetV2 PyTorch architecture
│   │   └── weights/              # Trained weights (.pth) and verified metrics (.json)
│   ├── preprocessing/
│   │   └── transforms.py         # Image standardization and data augmentation
│   ├── recommendations/
│   │   └── crop_advisories.json  # Structured knowledge base with symptoms & PPE
│   └── training/
│       └── train.py              # Real-image training & test evaluation script
├── backend/
│   └── app/
│       ├── config/               # Configuration settings
│       ├── routes/               # main, api, auth, admin, blockchain blueprints
│       └── services/             # auth, db, image, yield, decision, blockchain services
├── database/
│   ├── init_db.py                # Schema initialization, migrations & genesis seeder
│   └── krishiai.db               # SQLite database
├── frontend/
│   ├── static/                   # CSS styles and JavaScript (camera & form handling)
│   └── templates/                # Jinja2 templates (index, analysis, results, history,
│                                 #                   login, register, profile, admin, blockchain)
├── scripts/                      # setup.ps1 and run.ps1
├── tests/                        # 52 unit, database, api, integration & AI tests
├── verify_pages.py               # Automated end-to-end route verification script
├── start_project.bat             # Automated Windows batch launcher
├── requirements.txt              # Pinned Python package requirements
├── run.py                        # Application entry point
├── README.md                     # Project documentation
├── FINAL_VERIFICATION_REPORT.md  # Comprehensive project verification report
└── RESEARCH_PAPER_DRAFT.md       # IEEE conference research paper draft
```
