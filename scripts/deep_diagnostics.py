"""
Deep Diagnostic on Logits and Training Data Distribution
Analyzes:
1. Raw logits across all 14 classes for the 22 failure images
2. Comparison of logits between Tomato___Late_blight, Tomato___Early_blight, and Tomato___healthy
3. Dataset inspection: How many images are there in the full dataset? Where did the training data come from?
"""

import os
import sys
import json
import torch
import torch.nn.functional as F
import numpy as np

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.inference.predictor import KrishiPredictor
from ai.preprocessing.transforms import load_and_convert_image

def analyze_logits():
    predictor = KrishiPredictor()
    img_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    files = sorted(os.listdir(img_dir))

    print(f"Loaded predictor with classes: {predictor.classes}")
    
    # Indices
    tb_idx = predictor.classes.index("Tomato___Late_blight")
    te_idx = predictor.classes.index("Tomato___Early_blight")
    th_idx = predictor.classes.index("Tomato___healthy")
    pb_idx = predictor.classes.index("Potato___Late_blight")

    print(f"Indices: Tomato Late blight={tb_idx}, Early blight={te_idx}, Healthy={th_idx}, Potato Late blight={pb_idx}")

    print("\nLogit distribution across the 22 failure images:")
    print(f"{'Filename':25s} | {'True':18s} | {'Late_Blight':11s} | {'Early_Blight':12s} | {'Healthy':10s} | {'Potato_Late':11s} | {'Top Class':22s}")
    print("-" * 115)

    for f in files:
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        p = os.path.join(img_dir, f)
        img = load_and_convert_image(p)
        tensor = predictor.transform(img).unsqueeze(0).to(predictor.device)
        with torch.no_grad():
            logits = predictor.model(tensor)[0]
            top_idx = torch.argmax(logits).item()
            top_cls = predictor.classes[top_idx]
            true_cls = "Early" if "early" in f.lower() else ("Late" if "late" in f.lower() else "Healthy")
            print(f"{f:25s} | {true_cls:18s} | {logits[tb_idx].item():11.3f} | {logits[te_idx].item():12.3f} | {logits[th_idx].item():10.3f} | {logits[pb_idx].item():11.3f} | {top_cls:22s}")

if __name__ == "__main__":
    analyze_logits()
