"""
Compare leaf pixel color statistics: Healthy_101.jpg vs PlantVillage Tomato___healthy
"""

import os
import glob
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def compare_leaf_colors():
    print("=" * 80)
    print("COMPARING LEAF PIXEL STATISTICS (EXCLUDING BACKGROUND)")
    print("=" * 80)

    # 1. Failure Healthy images
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    for f in ["Healthy_101.jpg", "Healthy_102.jpg", "Early Blight_101.jpg", "Late Blight_100.jpg"]:
        p = os.path.join(fail_dir, f)
        arr = np.array(Image.open(p).convert('RGB'))
        # Leaf pixels only (non-white: < 210)
        leaf_mask = (arr[..., 0] < 210) | (arr[..., 1] < 210) | (arr[..., 2] < 210)
        leaf_pixels = arr[leaf_mask]
        print(f"FAILURE: {f:20s} | Count: {len(leaf_pixels):6d} | Mean [R,G,B]: [{leaf_pixels[:,0].mean():.1f}, {leaf_pixels[:,1].mean():.1f}, {leaf_pixels[:,2].mean():.1f}] | Std [R,G,B]: [{leaf_pixels[:,0].std():.1f}, {leaf_pixels[:,1].std():.1f}, {leaf_pixels[:,2].std():.1f}]")

    # 2. PlantVillage training images
    train_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data", "train")
    for cls in ["Tomato___healthy", "Tomato___Early_blight", "Tomato___Late_blight"]:
        imgs = glob.glob(os.path.join(train_dir, cls, "*.jpg"))[:3]
        for ip in imgs:
            arr = np.array(Image.open(ip).convert('RGB'))
            # Leaf pixels (greenish or non-dark background: > 30 and < 220)
            leaf_mask = (arr[..., 0] > 30) & (arr[..., 1] > 30) & (arr[..., 2] > 30)
            leaf_pixels = arr[leaf_mask]
            print(f"TRAIN:   {cls:20s} | {os.path.basename(ip):25s} | Mean [R,G,B]: [{leaf_pixels[:,0].mean():.1f}, {leaf_pixels[:,1].mean():.1f}, {leaf_pixels[:,2].mean():.1f}]")

if __name__ == "__main__":
    compare_leaf_colors()
