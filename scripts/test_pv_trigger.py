"""
Test whether white background crop triggers on PlantVillage test images
"""

import os
import glob
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def test_on_plantvillage():
    data_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data", "test")
    all_imgs = glob.glob(os.path.join(data_dir, "*", "*.jpg"))
    print(f"Total test images: {len(all_imgs)}")
    
    triggered = 0
    for ip in all_imgs:
        arr = np.array(Image.open(ip).convert('RGB'))
        non_white = (arr[..., 0] <= 215) | (arr[..., 1] <= 215) | (arr[..., 2] <= 215)
        ratio = non_white.mean()
        # Trigger condition: non-white is between 5% and 85% (i.e. more than 15% white background)
        if 0.05 < ratio < 0.85:
            triggered += 1

    print(f"PlantVillage test images triggered by white background detector: {triggered}/{len(all_imgs)}")

if __name__ == "__main__":
    test_on_plantvillage()
