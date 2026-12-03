"""
Test neutralizing white background to PlantVillage background color (110, 110, 110)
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

def neutralize_white_bg(img, white_thresh=210, target_bg=(110, 110, 110)):
    arr = np.array(img.convert('RGB')).copy()
    white_mask = (arr[..., 0] > white_thresh) & (arr[..., 1] > white_thresh) & (arr[..., 2] > white_thresh)
    arr[white_mask] = target_bg
    return Image.fromarray(arr)

def test_neutralized_predictions():
    predictor = KrishiPredictor()
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    files = sorted(os.listdir(fail_dir))

    print("=" * 100)
    print("TESTING WHITE BACKGROUND NEUTRALIZATION TO (110, 110, 110)")
    print("=" * 100)

    correct_orig = 0
    correct_neut = 0
    total = 0

    for f in files:
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        total += 1
        p = os.path.join(fail_dir, f)
        img = Image.open(p).convert('RGB')
        
        # Original
        orig_res = predictor.predict(p, crop_type="Tomato")
        
        # Neutralized
        neut_img = neutralize_white_bg(img)
        tensor = predictor.transform(neut_img).unsqueeze(0).to(predictor.device)
        with torch.no_grad():
            logits = predictor.model(tensor)
            scaled = logits / predictor.temperature
            probs = F.softmax(scaled, dim=1)[0]
            top_prob, top_idx = torch.topk(probs, 1)
            neut_class = predictor.classes[top_idx[0].item()]
            neut_conf = top_prob[0].item() * 100.0

        true_cls = "Tomato___Early_blight" if "early" in f.lower() else ("Tomato___Late_blight" if "late" in f.lower() else "Tomato___healthy")
        
        is_orig_corr = (orig_res["predicted_class"] == true_cls)
        is_neut_corr = (neut_class == true_cls)

        if is_orig_corr:
            correct_orig += 1
        if is_neut_corr:
            correct_neut += 1

        print(f"{f:22s} | True: {true_cls.replace('Tomato___',''):12s} | Orig: {orig_res['predicted_class'].replace('Tomato___',''):12s} ({orig_res['confidence']:4.1f}%) | Neut: {neut_class.replace('Tomato___',''):12s} ({neut_conf:4.1f}%)")

    print("\n" + "=" * 100)
    print(f"Original Accuracy:    {correct_orig}/{total} ({correct_orig/total*100.0:.1f}%)")
    print(f"Neutralized Accuracy: {correct_neut}/{total} ({correct_neut/total*100.0:.1f}%)")
    print("=" * 100)

if __name__ == "__main__":
    test_neutralized_predictions()
