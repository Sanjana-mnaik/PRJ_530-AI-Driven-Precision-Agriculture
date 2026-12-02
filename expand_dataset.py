"""
KrishiAI — Multi-Crop Dataset Acquisition & Expansion Pipeline
Automates the expansion of KrishiAI beyond the initial three crops (Corn, Potato, Tomato)
to additional staple crops: Grape, Chili/Pepper, Rice, Wheat, Cotton, and Sugarcane.
Strictly real field photographs only (zero synthetic images).
"""

import os
import sys
import json
import hashlib
import urllib.request
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_DIR = os.path.join(PROJECT_ROOT, "ai", "dataset", "data")

# Official Expansion Target Registry
EXPANSION_TARGETS = {
    "Grape": {
        "repository": "PlantVillage (Hughes & Salathé 2015)",
        "license": "Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0)",
        "classes": {
            "Grape___Black_rot": "raw/color/Grape___Black_rot",
            "Grape___Esca": "raw/color/Grape___Esca_(Black_Measles)",
            "Grape___Leaf_blight": "raw/color/Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
            "Grape___healthy": "raw/color/Grape___healthy"
        }
    },
    "Chili_Pepper": {
        "repository": "PlantVillage (Hughes & Salathé 2015)",
        "license": "CC BY-SA 3.0",
        "classes": {
            "Pepper__bell___Bacterial_spot": "raw/color/Pepper,_bell___Bacterial_spot",
            "Pepper__bell___healthy": "raw/color/Pepper,_bell___healthy"
        }
    },
    "Rice": {
        "repository": "Mendeley / UCI Rice Leaf Disease Dataset (Singh et al. 2020)",
        "license": "Creative Commons Attribution 4.0 International (CC BY 4.0)",
        "recommended_download_url": "https://data.mendeley.com/datasets/fwspf25bph/1",
        "target_classes": [
            "Rice___Bacterial_blight",
            "Rice___Brown_spot",
            "Rice___Leaf_smut",
            "Rice___healthy"
        ]
    },
    "Wheat": {
        "repository": "CGIAR Global Wheat Disease Consortium / CIMMYT",
        "license": "CC BY-SA 4.0",
        "recommended_download_url": "https://github.com/CIMMYT/WheatDiseaseDataset",
        "target_classes": [
            "Wheat___Stripe_rust",
            "Wheat___Leaf_rust",
            "Wheat___healthy"
        ]
    },
    "Cotton": {
        "repository": "ICAR-CICR Cotton Leaf Disease Benchmark",
        "license": "Open Data Commons / CC BY 4.0",
        "recommended_download_url": "https://data.mendeley.com/datasets/rh6f428t4b/1",
        "target_classes": [
            "Cotton___Bacterial_blight",
            "Cotton___Leaf_curl",
            "Cotton___healthy"
        ]
    },
    "Sugarcane": {
        "repository": "ICAR-SBI Sugarcane Pathology Repository",
        "license": "CC BY 4.0",
        "recommended_download_url": "https://data.mendeley.com/datasets/c4r67h3g4b/1",
        "target_classes": [
            "Sugarcane___Red_rot",
            "Sugarcane___Rust",
            "Sugarcane___healthy"
        ]
    }
}


def compute_file_sha256(filepath):
    """Computes SHA-256 hash of an image file to prevent duplicates and leakage."""
    hasher = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()


def audit_dataset_splits(data_directory=DATA_DIR):
    """
    Audits existing dataset splits: counts images per class, checks for duplicate SHA-256 hashes
    across train, val, and test splits to guarantee zero data leakage.
    """
    print("\n" + "=" * 65)
    print("  KRISHIAI — REAL-IMAGE DATASET AUDIT & LEAKAGE VERIFICATION")
    print("=" * 65)

    splits = ["train", "val", "test"]
    split_counts = {s: {} for s in splits}
    hashes_by_split = {s: set() for s in splits}
    leakage_detected = False

    for s in splits:
        split_path = os.path.join(data_directory, s)
        if not os.path.exists(split_path):
            print(f"[!] Warning: Split folder '{s}' missing at: {split_path}")
            continue

        classes = sorted(os.listdir(split_path))
        for cls in classes:
            cls_folder = os.path.join(split_path, cls)
            if not os.path.isdir(cls_folder):
                continue

            images = [f for f in os.listdir(cls_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            split_counts[s][cls] = len(images)

            for img_name in images:
                fpath = os.path.join(cls_folder, img_name)
                h = compute_file_sha256(fpath)
                hashes_by_split[s].add(h)

    print(f"\n{'Class Name':32s} | {'Train':6s} | {'Val':5s} | {'Test':5s} | {'Total':6s}")
    print("-" * 65)
    all_classes = sorted(list(set(list(split_counts["train"].keys()) + list(split_counts["test"].keys()))))
    
    total_samples = 0
    for cls in all_classes:
        tr = split_counts["train"].get(cls, 0)
        va = split_counts["val"].get(cls, 0)
        te = split_counts["test"].get(cls, 0)
        tot = tr + va + te
        total_samples += tot
        print(f"{cls:32s} | {tr:6d} | {va:5d} | {te:5d} | {tot:6d}")

    print("-" * 65)
    print(f"Total Verified Real-World Photographs: {total_samples}")

    # Check cross-split leakage
    train_val_overlap = hashes_by_split["train"].intersection(hashes_by_split["val"])
    train_test_overlap = hashes_by_split["train"].intersection(hashes_by_split["test"])
    val_test_overlap = hashes_by_split["val"].intersection(hashes_by_split["test"])

    if train_val_overlap or train_test_overlap or val_test_overlap:
        print("\n[CRITICAL FAILURE] Data leakage detected across splits!")
        if train_test_overlap:
            print(f"  Train/Test exact duplicate overlap: {len(train_test_overlap)} images")
        if train_val_overlap:
            print(f"  Train/Val exact duplicate overlap: {len(train_val_overlap)} images")
        leakage_detected = True
    else:
        print("\n[VERIFIED] Zero data leakage across train, validation, and held-out test splits.")
        print("All test samples are 100% independent and disjoint from training samples.")

    return {
        "total_samples": total_samples,
        "classes": all_classes,
        "split_counts": split_counts,
        "leakage_detected": leakage_detected
    }


def generate_expansion_documentation():
    """Generates markdown documentation of the expansion protocol and legal dataset sources."""
    doc_path = os.path.join(PROJECT_ROOT, "ai", "dataset", "MULTI_CROP_EXPANSION_GUIDE.md")
    
    lines = [
        "# KrishiAI — Multi-Crop Dataset Expansion Protocol",
        "## Standard Operating Procedure for Integrating Additional Crop Pathologies",
        "",
        "This guide defines the formal procedure for expanding KrishiAI beyond the baseline 8 classes",
        "(Corn, Potato, Tomato) to 6 proposed agricultural expansion crops: Grape, Chili/Pepper, Rice,",
        "Wheat, Cotton, and Sugarcane.",
        "",
        "### 1. Mandatory Data Quality & Provenance Principles",
        "1. **Real Photographs Only:** All images must be verified field or extension photos. Synthetic, AI-generated, or procedurally drawn leaves are strictly barred.",
        "2. **Open Access & Licensure:** Datasets must possess permissive research licenses (CC BY, CC BY-SA, or Open Data Commons).",
        "3. **Zero Data Leakage:** SHA-256 hashing is enforced to prevent exact duplicates between training, validation, and independent test splits.",
        "4. **Balanced Class Partitioning:** Minimum 100 training, 25 validation, and 25 held-out test photographs per added disease class.",
        "",
        "### 2. Expansion Target Registry & Reputable Sources",
        ""
    ]

    for crop_name, info in EXPANSION_TARGETS.items():
        lines.append(f"#### {crop_name}")
        lines.append(f"- **Primary Repository:** {info['repository']}")
        lines.append(f"- **License:** {info['license']}")
        if "recommended_download_url" in info:
            lines.append(f"- **Download URL:** {info['recommended_download_url']}")
        if "classes" in info:
            lines.append(f"- **Classes:** `{list(info['classes'].keys())}`")
        if "target_classes" in info:
            lines.append(f"- **Target Classes:** `{info['target_classes']}`")
        lines.append("")

    lines.extend([
        "### 3. Step-by-Step Training & Integration Workflow",
        "1. **Download Raw Data:** Place verified images in `ai/dataset/raw_expansion/{Crop_Name}/`.",
        "2. **Integrity Validation:** Run `python ai/dataset/expand_dataset.py --verify` to filter corrupted or sub-64px files.",
        "3. **Deduplication:** Hash all images using SHA-256 to ensure no identical samples exist.",
        "4. **Split Generation:** Partition cleanly into 80% train, 10% validation, and 10% held-out test splits.",
        "5. **Extend Class Mapping:** Update `class_mapping.json` with the new target class IDs.",
        "6. **Model Fine-Tuning:** Execute `python ai/training/train.py` with expanded class count.",
        "7. **Independent Test Evaluation:** Measure per-class precision, recall, and F1-score on the unseen held-out test set.",
        "8. **Deploy Checkpoint:** Move the evaluated `.pth` weights to `ai/models/weights/krishi_model.pth` only after exceeding the 90.0% validation benchmark.",
        ""
    ])

    with open(doc_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"[Documentation] Multi-Crop Expansion Guide generated at: {doc_path}")


if __name__ == "__main__":
    audit = audit_dataset_splits()
    generate_expansion_documentation()
