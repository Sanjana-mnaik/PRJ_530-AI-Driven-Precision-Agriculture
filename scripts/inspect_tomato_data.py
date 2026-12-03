"""
Diagnostic inspection of images in images/tomato/ vs ai/dataset/data/
Checks:
- Dimensions, modes, color stats (mean RGB, std RGB)
- EXIF metadata
- Compares image statistics with PlantVillage training samples for Tomato classes.
"""

import os
import sys
import glob
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def inspect_dataset_and_failure_images():
    print("=" * 80)
    print("DATASET & FAILURE IMAGE DIAGNOSTIC INSPECTION")
    print("=" * 80)

    # 1. Inspect training data counts
    splits = ["train", "val", "test"]
    classes = [
        "Tomato___Early_blight",
        "Tomato___Late_blight",
        "Tomato___healthy",
        "Potato___Early_blight",
        "Potato___Late_blight",
        "Potato___healthy"
    ]

    print("\nDataset split counts:")
    for s in splits:
        print(f"--- Split: {s} ---")
        for c in classes:
            p = os.path.join(PROJECT_ROOT, "ai", "dataset", "data", s, c)
            if os.path.exists(p):
                cnt = len([f for f in os.listdir(p) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                print(f"  {c:25s}: {cnt} images")
            else:
                print(f"  {c:25s}: DIRECTORY MISSING")

    # 2. Inspect failure images in images/tomato/
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    fail_files = sorted(os.listdir(fail_dir))
    print(f"\nFailure images in {fail_dir} ({len(fail_files)} files):")
    for f in fail_files:
        fpath = os.path.join(fail_dir, f)
        img = Image.open(fpath)
        arr = np.array(img.convert('RGB'))
        mean_rgb = arr.mean(axis=(0,1))
        std_rgb = arr.std(axis=(0,1))
        exif = img.getexif()
        has_exif = len(exif) > 0
        print(f"  {f:25s} | size: {img.size} | mode: {img.mode} | RGB mean: [{mean_rgb[0]:.1f}, {mean_rgb[1]:.1f}, {mean_rgb[2]:.1f}] | EXIF tags: {len(exif)}")

    # 3. Inspect sample training images in Tomato___*
    print("\nSample training images in ai/dataset/data/train/Tomato___*:")
    for c in ["Tomato___Early_blight", "Tomato___Late_blight", "Tomato___healthy"]:
        p = os.path.join(PROJECT_ROOT, "ai", "dataset", "data", "train", c)
        imgs = glob.glob(os.path.join(p, "*.jpg"))[:3]
        for ip in imgs:
            img = Image.open(ip)
            arr = np.array(img.convert('RGB'))
            mean_rgb = arr.mean(axis=(0,1))
            print(f"  {c:22s} | {os.path.basename(ip):25s} | size: {img.size} | RGB mean: [{mean_rgb[0]:.1f}, {mean_rgb[1]:.1f}, {mean_rgb[2]:.1f}]")

if __name__ == "__main__":
    inspect_dataset_and_failure_images()
