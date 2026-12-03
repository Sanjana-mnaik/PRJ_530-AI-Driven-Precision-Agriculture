"""
KrishiAI — Legitimate Real-Image Dataset Downloader & Splitter
Downloads genuine real-world plant leaf photographs from the official PlantVillage repository
(Hughes & Salathé 2015, Penn State, CC BY-SA 3.0).
Strictly real images only: No synthetic or AI-generated data.
Creates reproducible Train, Val, and Held-out Test splits.
"""

import os
import sys
import json
import random
import urllib.request
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATASET_DIR = os.path.join(PROJECT_ROOT, "ai", "dataset", "data")

# Direct tree URLs for specific subtrees to handle GitHub's 100k truncation
TOMATO_TREES = {
    "Tomato___Early_blight": "https://api.github.com/repos/spMohanty/PlantVillage-Dataset/git/trees/02df6aeaae1e244b176282be814c3e025e4c82d2",
    "Tomato___Late_blight": "https://api.github.com/repos/spMohanty/PlantVillage-Dataset/git/trees/8e1c2eabde01d6ddeb1943799d3c552d6e2a47a5",
    "Tomato___healthy": "https://api.github.com/repos/spMohanty/PlantVillage-Dataset/git/trees/570719429980b269e772b9782ce33d225ced66c8"
}

# Mapping for classes that were captured in the master tree
CLASS_MAPPING_MAIN = {
    "Corn___Common_rust": "raw/color/Corn_(maize)___Common_rust_",
    "Corn___healthy": "raw/color/Corn_(maize)___healthy",
    "Grape___Black_rot": "raw/color/Grape___Black_rot",
    "Grape___Esca": "raw/color/Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight": "raw/color/Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy": "raw/color/Grape___healthy",
    "Pepper___Bacterial_spot": "raw/color/Pepper,_bell___Bacterial_spot",
    "Pepper___healthy": "raw/color/Pepper,_bell___healthy",
    "Potato___Early_blight": "raw/color/Potato___Early_blight",
    "Potato___Late_blight": "raw/color/Potato___Late_blight",
    "Potato___healthy": "raw/color/Potato___healthy"
}

TRAIN_COUNT = 100
VAL_COUNT = 25
TEST_COUNT = 25

RAW_BASE_URL = "https://raw.githubusercontent.com/spMohanty/PlantVillage-Dataset/master/"

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "KrishiAI-DatasetDownloader/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

def download_single_image(url, save_path):
    """Downloads a single image from raw URL, verifies PIL integrity, and saves to disk."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            content = resp.read()
        
        temp_path = save_path + ".tmp"
        with open(temp_path, "wb") as f:
            f.write(content)
            
        with Image.open(temp_path) as img:
            img.verify()
            
        with Image.open(temp_path) as img:
            rgb_img = img.convert("RGB")
            rgb_img.save(save_path, "JPEG", quality=95)
            
        if os.path.exists(temp_path):
            os.remove(temp_path)
        return True, save_path
    except Exception as e:
        if os.path.exists(save_path + ".tmp"):
            os.remove(save_path + ".tmp")
        return False, f"{url} -> {str(e)}"

def prepare_real_dataset():
    print("=================================================================")
    print("  KRISHIAI — REAL-IMAGE DATASET ACQUISITION (PLANTVILLAGE)     ")
    print("=================================================================")
    print(f"Target Directory: {DATASET_DIR}")
    
    class_files = {cls: [] for cls in list(CLASS_MAPPING_MAIN.keys()) + list(TOMATO_TREES.keys())}
    
    # 1. Fetch main tree for Corn & Potato
    print("Fetching repository tree for Corn and Potato classes...")
    main_tree_url = "https://api.github.com/repos/spMohanty/PlantVillage-Dataset/git/trees/master?recursive=1"
    main_data = fetch_json(main_tree_url)
    for item in main_data.get("tree", []):
        if item.get("type") != "blob":
            continue
        path = item.get("path", "")
        for cls_name, repo_folder in CLASS_MAPPING_MAIN.items():
            if path.startswith(repo_folder + "/"):
                class_files[cls_name].append(path)

    # 2. Fetch specific subtrees for Tomato classes
    print("Fetching specific subtrees for Tomato classes...")
    for cls_name, tree_url in TOMATO_TREES.items():
        sub_data = fetch_json(tree_url)
        for item in sub_data.get("tree", []):
            if item.get("type") == "blob":
                file_name = item.get("path", "")
                full_raw_path = f"raw/color/{cls_name}/{file_name}"
                class_files[cls_name].append(full_raw_path)

    summary_counts = {}
    download_tasks = []

    # Ensure deterministic splits
    random.seed(42)

    for cls_name, paths in class_files.items():
        random.shuffle(paths)
        total_available = len(paths)
        
        n_train = min(TRAIN_COUNT, int(total_available * 0.68))
        n_val = min(VAL_COUNT, int(total_available * 0.16))
        n_test = min(TEST_COUNT, total_available - n_train - n_val)
        
        train_paths = paths[:n_train]
        val_paths = paths[n_train:n_train + n_val]
        test_paths = paths[n_train + n_val:n_train + n_val + n_test]

        summary_counts[cls_name] = {
            "available_in_repo": total_available,
            "train": len(train_paths),
            "val": len(val_paths),
            "test": len(test_paths),
            "total_selected": len(train_paths) + len(val_paths) + len(test_paths)
        }

        splits = [("train", train_paths), ("val", val_paths), ("test", test_paths)]
        for split_name, split_paths in splits:
            split_dir = os.path.join(DATASET_DIR, split_name, cls_name)
            os.makedirs(split_dir, exist_ok=True)
            
            for idx, rel_path in enumerate(split_paths):
                filename = f"real_{cls_name}_{split_name}_{idx+1:04d}.jpg"
                target_file = os.path.join(split_dir, filename)
                
                # Check if already downloaded and valid
                if os.path.exists(target_file) and os.path.getsize(target_file) > 1000:
                    continue
                
                parts = rel_path.split("/")
                encoded_path = "/".join(urllib.parse.quote(p) for p in parts)
                url = RAW_BASE_URL + encoded_path
                download_tasks.append((url, target_file))

    print("\nTarget Class Distribution:")
    for cls_name, counts in summary_counts.items():
        print(f"  {cls_name:24s} | Train: {counts['train']:3d} | Val: {counts['val']:2d} | Test: {counts['test']:2d} | Total: {counts['total_selected']:3d}")

    print(f"\nTotal new images to download: {len(download_tasks)}")
    
    if download_tasks:
        success_count = 0
        fail_count = 0
        with ThreadPoolExecutor(max_workers=25) as executor:
            futures = {executor.submit(download_single_image, url, path): (url, path) for url, path in download_tasks}
            for i, future in enumerate(as_completed(futures)):
                success, res = future.result()
                if success:
                    success_count += 1
                else:
                    fail_count += 1
                    print(f"Failed download: {res}")
                if (i + 1) % 100 == 0 or (i + 1) == len(download_tasks):
                    print(f"Progress: {i+1}/{len(download_tasks)} ({success_count} succeeded, {fail_count} failed)")

    print("\nDataset Download and Split Preparation Complete!")
    return summary_counts

if __name__ == "__main__":
    prepare_real_dataset()
