"""
Inspect Background and Intensity Distribution of Tomato Training Images
"""

import os
import glob
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def analyze_intensities():
    data_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data", "train")
    for cls in ["Tomato___Early_blight", "Tomato___Late_blight", "Tomato___healthy"]:
        folder = os.path.join(data_dir, cls)
        files = glob.glob(os.path.join(folder, "*.jpg"))
        means = []
        for f in files:
            arr = np.array(Image.open(f).convert('RGB'))
            means.append(arr.mean())
        print(f"{cls:22s} | Count: {len(files)} | Mean intensity: {np.mean(means):.1f} | Min: {np.min(means):.1f} | Max: {np.max(means):.1f}")

    print("\nFailure images in images/tomato/:")
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    for f in sorted(os.listdir(fail_dir)):
        if f.lower().endswith(('.jpg', '.png')):
            arr = np.array(Image.open(os.path.join(fail_dir, f)).convert('RGB'))
            print(f"  {f:25s} | Mean intensity: {arr.mean():.1f} | [R,G,B]: [{arr[...,0].mean():.1f}, {arr[...,1].mean():.1f}, {arr[...,2].mean():.1f}]")

if __name__ == "__main__":
    analyze_intensities()
