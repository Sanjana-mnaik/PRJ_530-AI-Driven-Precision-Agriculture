"""
Inspect contours, aspect ratios, and visual morphology of failure images
"""

import os
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def inspect_morphology():
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    for f in sorted(os.listdir(fail_dir)):
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        p = os.path.join(fail_dir, f)
        img = Image.open(p).convert('RGB')
        arr = np.array(img)
        h, w = arr.shape[:2]
        
        # Leaf pixels (non-white: any channel < 210)
        leaf_mask = (arr[..., 0] < 210) | (arr[..., 1] < 210) | (arr[..., 2] < 210)
        leaf_ratio = leaf_mask.mean() * 100.0
        
        # Bounding box of leaf
        if leaf_mask.any():
            coords = np.argwhere(leaf_mask)
            y0, x0 = coords.min(axis=0)
            y1, x1 = coords.max(axis=0)
            bbox_w = x1 - x0
            bbox_h = y1 - y0
            aspect = bbox_w / max(1, bbox_h)
            bbox_occupancy = leaf_mask[y0:y1, x0:x1].mean() * 100.0
        else:
            bbox_w, bbox_h, aspect, bbox_occupancy = w, h, 1.0, 100.0
            
        print(f"{f:22s} | Size: {w}x{h} | Leaf Ratio: {leaf_ratio:4.1f}% | Leaf BBox: {bbox_w}x{bbox_h} (aspect {aspect:.2f}) | BBox Occupancy: {bbox_occupancy:4.1f}%")

if __name__ == "__main__":
    inspect_morphology()
