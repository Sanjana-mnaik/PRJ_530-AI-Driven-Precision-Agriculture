"""
prepare_plantdoc_images.py
--------------------------
Extracts and sanitizes PlantDoc dataset images from the local Git repository
into external_datasets/plantdoc/images/ for Windows NTFS compatibility,
and creates external_datasets/plantdoc/class_mapping.csv.
"""

import os
import re
import csv
import subprocess
from collections import defaultdict
from PIL import Image
import io

REPO_DIR = os.path.join(os.path.dirname(__file__), '..', 'external_datasets', 'plantdoc')
OUTPUT_BASE = os.path.join(REPO_DIR, 'images')
CSV_PATH = os.path.join(REPO_DIR, 'class_mapping.csv')

# Exact mapping between PlantDoc labels and KrishiAI 14 classes
CLASS_MAPPING = {
    # Supported classes (Exact or defensible phytopathological matches)
    "Bell_pepper leaf": {
        "krishi_class": "Pepper___healthy",
        "is_supported": True,
        "reason": "Direct match: Healthy Bell Pepper foliage"
    },
    "Bell_pepper leaf spot": {
        "krishi_class": "Pepper___Bacterial_spot",
        "is_supported": True,
        "reason": "Direct match: Xanthomonas campestris pv. vesicatoria lesion on Pepper foliage"
    },
    "Corn rust leaf": {
        "krishi_class": "Corn___Common_rust",
        "is_supported": True,
        "reason": "Direct match: Puccinia sorghi pustules on Corn foliage"
    },
    "Potato leaf early blight": {
        "krishi_class": "Potato___Early_blight",
        "is_supported": True,
        "reason": "Direct match: Alternaria solani concentric ring lesions on Potato foliage"
    },
    "Potato leaf late blight": {
        "krishi_class": "Potato___Late_blight",
        "is_supported": True,
        "reason": "Direct match: Phytophthora infestans water-soaked/necrotic lesions on Potato foliage"
    },
    "Tomato Early blight leaf": {
        "krishi_class": "Tomato___Early_blight",
        "is_supported": True,
        "reason": "Direct match: Alternaria solani target-spot lesions on Tomato foliage"
    },
    "Tomato leaf": {
        "krishi_class": "Tomato___healthy",
        "is_supported": True,
        "reason": "Direct match: Healthy asymptomatic Tomato foliage"
    },
    "Tomato leaf late blight": {
        "krishi_class": "Tomato___Late_blight",
        "is_supported": True,
        "reason": "Direct match: Phytophthora infestans foliar blight on Tomato foliage"
    },
    "grape leaf": {
        "krishi_class": "Grape___healthy",
        "is_supported": True,
        "reason": "Direct match: Healthy asymptomatic Grape foliage"
    },
    "grape leaf black rot": {
        "krishi_class": "Grape___Black_rot",
        "is_supported": True,
        "reason": "Direct match: Guignardia bidwellii necrotic circular lesions on Grape foliage"
    },

    # Excluded classes (Unsupported species or diseases not in KrishiAI 14 classes)
    "Apple Scab Leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Apple (Malus domestica) is outside KrishiAI crop scope"
    },
    "Apple leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Apple (Malus domestica) is outside KrishiAI crop scope"
    },
    "Apple rust leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Apple (Malus domestica) is outside KrishiAI crop scope"
    },
    "Blueberry leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Blueberry (Cyanococcus) is outside KrishiAI crop scope"
    },
    "Cherry leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Cherry (Prunus avium) is outside KrishiAI crop scope"
    },
    "Corn Gray leaf spot": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pathogen not supported: Cercospora zeae-maydis is outside KrishiAI Corn scope (only Rust/Healthy)"
    },
    "Corn leaf blight": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pathogen not supported: Exserohilum turcicum (Northern Leaf Blight) is outside KrishiAI Corn scope"
    },
    "Peach leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Peach (Prunus persica) is outside KrishiAI crop scope"
    },
    "Raspberry leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Raspberry (Rubus idaeus) is outside KrishiAI crop scope"
    },
    "Soyabean leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Soybean (Glycine max) is outside KrishiAI crop scope"
    },
    "Squash Powdery mildew leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Squash (Cucurbita) is outside KrishiAI crop scope"
    },
    "Strawberry leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Crop species not supported: Strawberry (Fragaria) is outside KrishiAI crop scope"
    },
    "Tomato Septoria leaf spot": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pathogen not supported: Septoria lycopersici is outside KrishiAI Tomato scope (only Early/Late Blight/Healthy)"
    },
    "Tomato leaf bacterial spot": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pathogen not supported: Xanthomonas spp. on tomato is outside KrishiAI Tomato scope"
    },
    "Tomato leaf mosaic virus": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pathogen not supported: Tobacco/Tomato mosaic virus is outside KrishiAI Tomato scope"
    },
    "Tomato leaf yellow virus": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pathogen not supported: Tomato yellow leaf curl virus is outside KrishiAI Tomato scope"
    },
    "Tomato mold leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pathogen not supported: Passalora fulva (Leaf Mold) is outside KrishiAI Tomato scope"
    },
    "Tomato two spotted spider mites leaf": {
        "krishi_class": "EXCLUDED",
        "is_supported": False,
        "reason": "Pest not supported: Tetranychus urticae infestation is outside KrishiAI Tomato scope"
    }
}

def sanitize_filename(fname):
    # Remove illegal Windows characters: \ / : * ? " < > | and URL parameters
    clean = re.sub(r'[\\/:*?"<>|=]', '_', fname)
    return clean

def main():
    print(f"Reading Git tree from: {REPO_DIR}")
    res = subprocess.run(
        ['git', '-C', REPO_DIR, 'ls-tree', '-r', 'HEAD'],
        capture_output=True, text=True, check=True
    )

    tree_entries = []
    split_counts = defaultdict(lambda: defaultdict(int))

    for line in res.stdout.strip().split('\n'):
        if not line:
            continue
        parts = line.split(maxsplit=3)
        if len(parts) < 4:
            continue
        mode, obj_type, sha, rel_path = parts
        p_parts = rel_path.split('/')
        if len(p_parts) >= 3:
            split, cls_name = p_parts[0], p_parts[1]
            split_counts[cls_name][split] += 1
            tree_entries.append((mode, obj_type, sha, rel_path, split, cls_name, p_parts[-1]))

    print(f"Total entries found: {len(tree_entries)}")

    # 1. Write class_mapping.csv
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    with open(CSV_PATH, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            "original_plantdoc_label", "krishi_class", "is_supported",
            "test_count", "train_count", "total_count", "exclusion_reason"
        ])
        for label, info in sorted(CLASS_MAPPING.items()):
            t_cnt = split_counts[label]["test"]
            tr_cnt = split_counts[label]["train"]
            writer.writerow([
                label,
                info["krishi_class"],
                info["is_supported"],
                t_cnt,
                tr_cnt,
                t_cnt + tr_cnt,
                info["reason"]
            ])

    print(f"Created class mapping table: {CSV_PATH}")

    # Summary of supported vs excluded
    total_test_supported = sum(split_counts[l]["test"] for l, i in CLASS_MAPPING.items() if i["is_supported"])
    total_test_excluded = sum(split_counts[l]["test"] for l, i in CLASS_MAPPING.items() if not i["is_supported"])
    total_train_supported = sum(split_counts[l]["train"] for l, i in CLASS_MAPPING.items() if i["is_supported"])
    total_train_excluded = sum(split_counts[l]["train"] for l, i in CLASS_MAPPING.items() if not i["is_supported"])

    print(f"\n--- DATASET COUNT SUMMARY ---")
    print(f"Test Split  : {total_test_supported} supported images | {total_test_excluded} excluded images | Total: {total_test_supported + total_test_excluded}")
    print(f"Train Split : {total_train_supported} supported images | {total_train_excluded} excluded images | Total: {total_train_supported + total_train_excluded}")
    print(f"All PlantDoc: {total_test_supported + total_train_supported} supported | {total_test_excluded + total_train_excluded} excluded | Total: {len(tree_entries)}")

    # 2. Extract supported images
    supported_labels = {l for l, i in CLASS_MAPPING.items() if i["is_supported"]}
    supported_entries = [e for e in tree_entries if e[5] in supported_labels]
    print(f"\nExtracting {len(supported_entries)} supported images into: {OUTPUT_BASE}")

    extracted = 0
    corrupted = 0
    for idx, (mode, obj_type, sha, rel_path, split, cls_name, raw_fname) in enumerate(supported_entries, 1):
        clean_cls = sanitize_filename(cls_name)
        clean_fname = sanitize_filename(raw_fname)
        target_dir = os.path.join(OUTPUT_BASE, split, clean_cls)
        os.makedirs(target_dir, exist_ok=True)
        target_path = os.path.join(target_dir, clean_fname)

        if not os.path.exists(target_path) or os.path.getsize(target_path) == 0:
            blob_bytes = None
            for attempt in range(3):
                try:
                    p = subprocess.run(
                        ['git', '-C', REPO_DIR, 'cat-file', '-p', sha],
                        capture_output=True, check=True
                    )
                    blob_bytes = p.stdout
                    break
                except subprocess.CalledProcessError:
                    import time
                    time.sleep(1.0)

            if blob_bytes is None:
                print(f"[ERROR] Failed to fetch blob {sha} for {rel_path} after 3 attempts")
                corrupted += 1
                continue

            # Verify valid image bytes with PIL
            try:
                img = Image.open(io.BytesIO(blob_bytes))
                img.verify()
                with open(target_path, 'wb') as img_f:
                    img_f.write(blob_bytes)
                extracted += 1
            except Exception as e:
                print(f"[WARNING] Corrupted image: {rel_path} ({e})")
                corrupted += 1
        else:
            extracted += 1

        if idx % 100 == 0 or idx == len(supported_entries):
            print(f"Progress: {idx}/{len(supported_entries)} extracted ({extracted} valid, {corrupted} corrupted)")

    print(f"\nExtraction complete! Total extracted: {extracted}, Corrupted: {corrupted}")

if __name__ == '__main__':
    main()
