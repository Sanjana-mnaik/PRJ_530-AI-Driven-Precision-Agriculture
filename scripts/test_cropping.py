"""
Test leaf bounding-box cropping on failure images
Detects leaf region by thresholding out the white background (> 210, 210, 210)
and evaluates model prediction on the cropped leaf!
"""

import os
import sys
import torch
import torch.nn.functional as F
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.inference.predictor import KrishiPredictor

def crop_to_foliar_bbox(img, white_thresh=215, margin=10):
    """Crops an image with a light/white background to the leaf bounding box."""
    arr = np.array(img.convert('RGB'))
    # Mask of non-white pixels
    non_white = (arr[..., 0] <= white_thresh) | (arr[..., 1] <= white_thresh) | (arr[..., 2] <= white_thresh)
    
    # If non-white covers between 5% and 95% of image, it has a prominent background
    ratio = non_white.mean()
    if 0.05 < ratio < 0.95:
        coords = np.argwhere(non_white)
        y0, x0 = coords.min(axis=0)
        y1, x1 = coords.max(axis=0) + 1
        
        # Add margin
        h, w = arr.shape[:2]
        x0 = max(0, x0 - margin)
        y0 = max(0, y0 - margin)
        x1 = min(w, x1 + margin)
        y1 = min(h, y1 + margin)
        
        # Crop
        cropped = img.crop((x0, y0, x1, y1))
        return cropped, True, ratio
    return img, False, ratio

def test_cropped_predictions():
    predictor = KrishiPredictor()
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    files = sorted(os.listdir(fail_dir))

    print("=" * 100)
    print("EVALUATION WITH AUTOMATIC FOLIAR BOUNDING-BOX CROPPING")
    print("=" * 100)

    correct_orig = 0
    correct_cropped = 0
    total = 0

    for f in files:
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        total += 1
        p = os.path.join(fail_dir, f)
        img = Image.open(p).convert('RGB')
        
        # Original prediction
        orig_res = predictor.predict(p, crop_type="Tomato")
        
        # Cropped prediction
        cropped_img, was_cropped, foliar_ratio = crop_to_foliar_bbox(img)
        
        tensor = predictor.transform(cropped_img).unsqueeze(0).to(predictor.device)
        with torch.no_grad():
            logits = predictor.model(tensor)
            scaled = logits / predictor.temperature
            probs = F.softmax(scaled, dim=1)[0]
            top_prob, top_idx = torch.topk(probs, 1)
            crop_class = predictor.classes[top_idx[0].item()]
            crop_conf = top_prob[0].item() * 100.0

        true_cls = "Tomato___Early_blight" if "early" in f.lower() else ("Tomato___Late_blight" if "late" in f.lower() else "Tomato___healthy")
        
        is_orig_corr = (orig_res["predicted_class"] == true_cls)
        is_crop_corr = (crop_class == true_cls)

        if is_orig_corr:
            correct_orig += 1
        if is_crop_corr:
            correct_cropped += 1

        print(f"{f:22s} | True: {true_cls.replace('Tomato___',''):12s} | Orig: {orig_res['predicted_class'].replace('Tomato___',''):12s} ({orig_res['confidence']:4.1f}%) | Cropped ({was_cropped}): {crop_class.replace('Tomato___',''):12s} ({crop_conf:4.1f}%)")

    print("\n" + "=" * 100)
    print(f"Original Accuracy: {correct_orig}/{total} ({correct_orig/total*100.0:.1f}%)")
    print(f"Cropped Accuracy:  {correct_cropped}/{total} ({correct_cropped/total*100.0:.1f}%)")
    print("=" * 100)

if __name__ == "__main__":
    test_cropped_predictions()
