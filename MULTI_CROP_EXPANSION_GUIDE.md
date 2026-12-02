# KrishiAI — Multi-Crop Dataset Expansion Protocol
## Standard Operating Procedure for Integrating Additional Crop Pathologies

This guide defines the formal procedure for expanding KrishiAI beyond the baseline 8 classes
(Corn, Potato, Tomato) to 6 proposed agricultural expansion crops: Grape, Chili/Pepper, Rice,
Wheat, Cotton, and Sugarcane.

### 1. Mandatory Data Quality & Provenance Principles
1. **Real Photographs Only:** All images must be verified field or extension photos. Synthetic, AI-generated, or procedurally drawn leaves are strictly barred.
2. **Open Access & Licensure:** Datasets must possess permissive research licenses (CC BY, CC BY-SA, or Open Data Commons).
3. **Zero Data Leakage:** SHA-256 hashing is enforced to prevent exact duplicates between training, validation, and independent test splits.
4. **Balanced Class Partitioning:** Minimum 100 training, 25 validation, and 25 held-out test photographs per added disease class.

### 2. Expansion Target Registry & Reputable Sources

#### Grape
- **Primary Repository:** PlantVillage (Hughes & Salathé 2015)
- **License:** Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0)
- **Classes:** `['Grape___Black_rot', 'Grape___Esca', 'Grape___Leaf_blight', 'Grape___healthy']`

#### Chili_Pepper
- **Primary Repository:** PlantVillage (Hughes & Salathé 2015)
- **License:** CC BY-SA 3.0
- **Classes:** `['Pepper__bell___Bacterial_spot', 'Pepper__bell___healthy']`

#### Rice
- **Primary Repository:** Mendeley / UCI Rice Leaf Disease Dataset (Singh et al. 2020)
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Download URL:** https://data.mendeley.com/datasets/fwspf25bph/1
- **Target Classes:** `['Rice___Bacterial_blight', 'Rice___Brown_spot', 'Rice___Leaf_smut', 'Rice___healthy']`

#### Wheat
- **Primary Repository:** CGIAR Global Wheat Disease Consortium / CIMMYT
- **License:** CC BY-SA 4.0
- **Download URL:** https://github.com/CIMMYT/WheatDiseaseDataset
- **Target Classes:** `['Wheat___Stripe_rust', 'Wheat___Leaf_rust', 'Wheat___healthy']`

#### Cotton
- **Primary Repository:** ICAR-CICR Cotton Leaf Disease Benchmark
- **License:** Open Data Commons / CC BY 4.0
- **Download URL:** https://data.mendeley.com/datasets/rh6f428t4b/1
- **Target Classes:** `['Cotton___Bacterial_blight', 'Cotton___Leaf_curl', 'Cotton___healthy']`

#### Sugarcane
- **Primary Repository:** ICAR-SBI Sugarcane Pathology Repository
- **License:** CC BY 4.0
- **Download URL:** https://data.mendeley.com/datasets/c4r67h3g4b/1
- **Target Classes:** `['Sugarcane___Red_rot', 'Sugarcane___Rust', 'Sugarcane___healthy']`

### 3. Step-by-Step Training & Integration Workflow
1. **Download Raw Data:** Place verified images in `ai/dataset/raw_expansion/{Crop_Name}/`.
2. **Integrity Validation:** Run `python ai/dataset/expand_dataset.py --verify` to filter corrupted or sub-64px files.
3. **Deduplication:** Hash all images using SHA-256 to ensure no identical samples exist.
4. **Split Generation:** Partition cleanly into 80% train, 10% validation, and 10% held-out test splits.
5. **Extend Class Mapping:** Update `class_mapping.json` with the new target class IDs.
6. **Model Fine-Tuning:** Execute `python ai/training/train.py` with expanded class count.
7. **Independent Test Evaluation:** Measure per-class precision, recall, and F1-score on the unseen held-out test set.
8. **Deploy Checkpoint:** Move the evaluated `.pth` weights to `ai/models/weights/krishi_model.pth` only after exceeding the 90.0% validation benchmark.
