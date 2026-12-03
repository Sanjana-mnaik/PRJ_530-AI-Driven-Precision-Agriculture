"""
Detailed visual and color analysis of all 22 failure images
"""

import os
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def analyze_visual_features():
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    files = sorted(os.listdir(fail_dir))
    
    print("Detailed visual breakdown of images/tomato/:")
    for f in files:
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        p = os.path.join(fail_dir, f)
        img = Image.open(p).convert('RGB')
        arr = np.array(img)
        
        # Color distribution
        r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
        
        # Green pixels (chlorophyll): G > R + 15 and G > B + 15
        green_mask = (g > r + 10) & (g > b + 10)
        green_ratio = green_mask.mean() * 100.0
        
        # Brown/Necrotic pixels: R > 80, G > 40, B < 80, R > G, R > B + 20
        brown_mask = (r > 70) & (g > 30) & (b < 100) & (r > g) & (r > b + 15)
        brown_ratio = brown_mask.mean() * 100.0
        
        # White background pixels
        white_mask = (r > 210) & (g > 210) & (b > 210)
        white_ratio = white_mask.mean() * 100.0
        
        # Dark pixels (shadow/dark background)
        dark_mask = (r < 50) & (g < 50) & (b < 50)
        dark_ratio = dark_mask.mean() * 100.0

        print(f"{f:22s} | White: {white_ratio:4.1f}% | Green: {green_ratio:4.1f}% | Brown/Necrotic: {brown_ratio:4.1f}% | Dark: {dark_ratio:4.1f}%")

if __name__ == "__main__":
    analyze_visual_features()
