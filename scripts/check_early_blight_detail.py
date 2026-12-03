"""
Inspect top-5 predictions and logits for Early Blight 104, 105, 106
"""

import os
import sys
import torch
import torch.nn.functional as F

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.inference.predictor import KrishiPredictor

def check_logits_detail():
    predictor = KrishiPredictor()
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    
    for f in ["Early Blight_104.jpg", "Early Blight_105.jpg", "Early Blight_106.jpg"]:
        p = os.path.join(fail_dir, f)
        res = predictor.predict(p, crop_type="Tomato")
        print(f"\n--- {f} ---")
        print(f"Top class: {res['predicted_class']} ({res['confidence']}%)")
        print(f"Entropy: {res['normalized_entropy']}")
        print("Top 5 candidates:")
        for pred in res['top_predictions']:
            print(f"   {pred['class']:25s}: {pred['confidence']:5.2f}%")

if __name__ == "__main__":
    check_logits_detail()
