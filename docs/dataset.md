# Verified Real-Image Dataset Documentation — KrishiAI (PRJ_530)

## Strict Real-Image-Only Policy
KrishiAI operates under a strict, non-negotiable **Real Plant Photographs Only** policy for all AI model development, validation, and testing.

> **Exclusion Notice:** All procedurally generated, synthetic, AI-generated, or fabricated leaf drawings are strictly prohibited and completely excluded from every data split. The historical ~320 synthetic sample generator previously used in prototype milestones has been archived and removed from active model training.

---

## Dataset Provenance & Academic Citation
- **Dataset Name:** PlantVillage Open Access Repository
- **Academic Citation:** Hughes, D., & Salathé, M. (2015). *"An open access repository of images on plant health to enable the development of mobile disease diagnostics."* arXiv:1511.08060.
- **Official Repository:** [spMohanty/PlantVillage-Dataset](https://github.com/spMohanty/PlantVillage-Dataset)
- **Licence:** Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0)
- **Acquisition Protocol:** Downloaded via `ai/dataset/download_real_dataset.py` from verified raw image color directories directly preserving original EXIF and RGB color integrity.

---

## Target Classes & Real Sample Distribution

The project supports eight targeted agricultural pathology classes across Corn, Potato, and Tomato:

| Index | Target Class Name | Crop Species | Condition | Repository Source Subtree | Train Split | Val Split | Held-Out Test Split | Total Genuine Images |
|---|---|---|---|---|---|---|---|---|
| 0 | `Corn___Common_rust` | Corn (Maize) | Fungal Pathology (*Puccinia sorghi*) | `raw/color/Corn_(maize)___Common_rust_` | 100 | 25 | 25 | 150 |
| 1 | `Corn___healthy` | Corn (Maize) | Healthy Foliage | `raw/color/Corn_(maize)___healthy` | 100 | 25 | 25 | 150 |
| 2 | `Potato___Early_blight` | Potato | Fungal Pathology (*Alternaria solani*) | `raw/color/Potato___Early_blight` | 100 | 25 | 25 | 150 |
| 3 | `Potato___Late_blight` | Potato | Oomycete Pathology (*Phytophthora infestans*) | `raw/color/Potato___Late_blight` | 100 | 25 | 25 | 150 |
| 4 | `Potato___healthy` | Potato | Healthy Foliage | `raw/color/Potato___healthy` | 100 | 24 | 25 | 149 |
| 5 | `Tomato___Early_blight` | Tomato | Fungal Pathology (*Alternaria solani*) | `raw/color/Tomato___Early_blight` | 100 | 25 | 25 | 150 |
| 6 | `Tomato___Late_blight` | Tomato | Oomycete Pathology (*Phytophthora infestans*) | `raw/color/Tomato___Late_blight` | 100 | 25 | 25 | 150 |
| 7 | `Tomato___healthy` | Tomato | Healthy Foliage | `raw/color/Tomato___healthy` | 100 | 25 | 25 | 150 |
| **TOTAL** | **8 Target Classes** | **3 Crops** | **5 Diseases, 3 Healthy** | — | **800** | **199** | **200** | **1,199** |

---

## Data Split Integrity & Leakage Prevention
1. **Deterministic Random Seed (`seed=42`):** Shuffling and assignment into splits is strictly reproducible.
2. **Zero Split Leakage:** Images allocated to the held-out test split (200 images) are isolated and are never seen during training or hyperparameter/epoch selection.
3. **Data Augmentation Constraints:** 
   - Training split: Label-preserving geometric transformations only (Random horizontal flip $p=0.5$, random rotation $\pm 15^\circ$, color jitter $\pm 10\%$).
   - Validation & Test splits: Pure inference transformations only (Resize to 224x224, center crop, ImageNet channel normalization). No augmentation applied to evaluation sets.

---

## Held-Out Real-Image Evaluation Metrics

Evaluated on the 200 held-out test photographs (never exposed during model training):

- **Overall Test Accuracy:** **98.00%** (196 / 200 correct)
- **Macro Precision:** **98.18%**
- **Macro Recall:** **98.00%**
- **Macro F1-Score:** **97.99%**

### Per-Class Test Performance:
| Class | Test Samples | Precision | Recall | F1-Score |
|---|---|---|---|---|
| `Corn___Common_rust` | 25 | 100.0% | 100.0% | 100.0% |
| `Corn___healthy` | 25 | 100.0% | 100.0% | 100.0% |
| `Potato___Early_blight` | 25 | 100.0% | 96.0% | 98.0% |
| `Potato___Late_blight` | 25 | 89.3% | 100.0% | 94.3% |
| `Potato___healthy` | 25 | 100.0% | 100.0% | 100.0% |
| `Tomato___Early_blight` | 25 | 96.2% | 100.0% | 98.0% |
| `Tomato___Late_blight` | 25 | 100.0% | 88.0% | 93.6% |
| `Tomato___healthy` | 25 | 100.0% | 100.0% | 100.0% |

### Held-Out Test Confusion Matrix (8x8):
```text
                     [Predicted Classes 0 to 7]
Actual Class      CR_c  H_c   EB_p  LB_p  H_p   EB_t  LB_t  H_t
0 Corn Rust        25    0     0     0     0     0     0     0
1 Corn Healthy      0   25     0     0     0     0     0     0
2 Potato E.Blight   0    0    24     1     0     0     0     0
3 Potato L.Blight   0    0     0    25     0     0     0     0
4 Potato Healthy    0    0     0     0    25     0     0     0
5 Tomato E.Blight   0    0     0     0     0    25     0     0
6 Tomato L.Blight   0    0     0     2     0     1    22     0
7 Tomato Healthy    0    0     0     0     0     0     0    25
```

---

## Real-World Field Conditions vs. Offline Lab Evaluation
- **Benchmark Setting:** PlantVillage leaf images were captured under controlled lighting conditions with uniform backgrounds.
- **Field Deployability Notice:** When capturing photographs in the open field using the real-time device camera, variable sunlight, deep shadows, complex soil backgrounds, moisture droplets, and dual infections may degrade prediction confidence.
- **Guidance to Users:** Users are advised to hold the leaf steady, ensure natural diffused lighting, avoid glare, and frame a single leaf in focus. The application clearly discloses that predictions are decision-support estimates and not infallible agronomic certifications.
