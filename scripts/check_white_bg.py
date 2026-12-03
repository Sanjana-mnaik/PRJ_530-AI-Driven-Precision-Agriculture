"""
Check white background ratio in images/tomato vs training images
"""

import os
import glob
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def check_white_bg():
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    print("Failure images white background ratio (pixels with R,G,B > 220):")
    for f in sorted(os.listdir(fail_dir)):
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        arr = np.array(Image.open(os.path.join(fail_dir, f)).convert('RGB'))
        white_mask = (arr[..., 0] > 220) & (arr[..., 1] > 220) & (arr[..., 2] > 220)
        ratio = white_mask.mean() * 100.0
        print(f"  {f:25s} | White pixels (>220): {ratio:5.1f}%")

    print("\nTraining images white background ratio:")
    data_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data", "train")
    for cls in ["Tomato___Early_blight", "Tomato___Late_blight", "Tomato___healthy"]:
        folder = os.path.join(data_dir, cls)
        files = glob.glob(os.path.join(folder, "*.jpg"))[:10]
        ratios = []
        for f in files:
            arr = np.array(Image.open(f).convert('RGB'))
            white_mask = (arr[..., 0] > 220) & (arr[..., 1] > 220) & (arr[..., 2] > 220)
            ratios.append(white_mask.mean() * 100.0)
        print(f"  {cls:22s} | White pixels (>220) average: {np.mean(ratios):5.1f}%")

if __name__ == "__main__":
    check_white_bg()
