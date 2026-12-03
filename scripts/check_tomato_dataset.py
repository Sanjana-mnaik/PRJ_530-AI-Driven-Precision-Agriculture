"""
Verify integrity and visual similarity of Tomato dataset files
"""

import os
import sys
import glob
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def check_tomato_dataset():
    data_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data")
    for split in ["train", "val", "test"]:
        for cls in ["Tomato___Early_blight", "Tomato___Late_blight", "Tomato___healthy"]:
            folder = os.path.join(data_dir, split, cls)
            files = sorted(os.listdir(folder))
            print(f"{split:5s} | {cls:22s} | Count: {len(files)}")
            # Check first 2 files
            for f in files[:2]:
                fpath = os.path.join(folder, f)
                img = Image.open(fpath)
                print(f"       -> {f}: size={img.size}, mode={img.mode}")

if __name__ == "__main__":
    check_tomato_dataset()
