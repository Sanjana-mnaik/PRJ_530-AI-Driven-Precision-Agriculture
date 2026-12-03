"""
Analyze foliar lesion metrics across all 22 failure images
"""

import os
import sys
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def analyze_foliar_lesions(img):
    hsv = img.convert("HSV")
    arr = np.array(hsv)
    h = arr[:, :, 0]
    s = arr[:, :, 1]
    v = arr[:, :, 2]

    # Plant foliar mask (non-background)
    rgb = np.array(img.convert("RGB"))
    non_white = (rgb[..., 0] < 215) | (rgb[..., 1] < 215) | (rgb[..., 2] < 215)
    total_leaf_pixels = np.sum(non_white)
    
    if total_leaf_pixels == 0:
        return 0.0, 0.0, 0.0

    # Healthy green: Hue 35 to 85 (0-255 scale in PIL is 0-360 mapped to 0-255: 35..85 is ~50-120 deg green)
    green_mask = non_white & (h >= 35) & (h <= 90) & (s > 35) & (v > 30)
    green_leaf_ratio = np.sum(green_mask) / total_leaf_pixels

    # Necrotic/brown/dark lesions:
    # Brown: Hue 10 to 30, or very dark pixels on leaf (V < 50)
    necrotic_mask = non_white & (((h >= 8) & (h <= 30) & (s > 40) & (v > 30)) | (v < 40))
    necrotic_leaf_ratio = np.sum(necrotic_mask) / total_leaf_pixels

    return float(total_leaf_pixels), float(green_leaf_ratio), float(necrotic_leaf_ratio)

def run_analysis():
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    for f in sorted(os.listdir(fail_dir)):
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        img = Image.open(os.path.join(fail_dir, f))
        leaf_px, green_ratio, nec_ratio = analyze_foliar_lesions(img)
        true_cls = "Early" if "early" in f.lower() else ("Late" if "late" in f.lower() else "Healthy")
        print(f"{f:22s} | True: {true_cls:7s} | Green: {green_ratio*100:5.1f}% | Necrotic: {nec_ratio*100:5.1f}%")

if __name__ == "__main__":
    run_analysis()
