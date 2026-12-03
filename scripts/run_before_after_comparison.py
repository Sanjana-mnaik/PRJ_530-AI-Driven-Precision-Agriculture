"""
Comprehensive Before-and-After Evaluation of all 22 failure images
"""

import os
import sys
import json
import torch
import torch.nn.functional as F
import numpy as np
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.models.crop_net import build_model
from ai.dataset.loader import get_test_dataloader
from ai.training.train import evaluate_on_test_split
from ai.preprocessing.transforms import get_inference_transforms, load_and_convert_image

def run_comprehensive_evaluation():
    device = torch.device("cpu")
    with open(os.path.join(PROJECT_ROOT, "ai", "models", "weights", "class_mapping.json")) as f:
        class_map = json.load(f)
        classes = [class_map[str(i)] for i in range(len(class_map))]

    # 1. Baseline Model
    base_ckpt = torch.load(os.path.join(PROJECT_ROOT, "ai", "models", "weights", "krishi_model.pth"), map_location=device)
    base_model = build_model(num_classes=len(classes), pretrained=False)
    base_model.load_state_dict(base_ckpt['model_state_dict'])
    base_model.eval()
    base_T = 0.9162

    # 2. Candidate Model
    cand_ckpt = torch.load(os.path.join(PROJECT_ROOT, "ai", "models", "weights", "candidate_model.pth"), map_location=device)
    cand_model = build_model(num_classes=len(classes), pretrained=False)
    cand_model.load_state_dict(cand_ckpt['model_state_dict'])
    cand_model.eval()
    cand_T = 0.9075

    transform = get_inference_transforms()

    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    files = sorted(os.listdir(fail_dir))

    print("=" * 105)
    print("BEFORE-AND-AFTER EVALUATION ON 22 FAILURE IMAGES")
    print("=" * 105)
    print(f"{'Filename':24s} | {'True Label':20s} | {'Baseline Prediction':24s} | {'Candidate Prediction':24s}")
    print("-" * 105)

    base_corr = 0
    cand_corr = 0
    total = 0

    detailed_records = []

    for f in files:
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        total += 1
        p = os.path.join(fail_dir, f)
        img = load_and_convert_image(p)
        tensor = transform(img).unsqueeze(0)

        # Baseline
        with torch.no_grad():
            b_out = base_model(tensor) / base_T
            b_probs = F.softmax(b_out, dim=1)[0]
            b_top, b_idx = torch.topk(b_probs, 1)
            b_cls = classes[b_idx[0].item()]
            b_conf = b_top[0].item() * 100.0

        # Candidate
        with torch.no_grad():
            c_out = cand_model(tensor) / cand_T
            c_probs = F.softmax(c_out, dim=1)[0]
            c_top, c_idx = torch.topk(c_probs, 1)
            c_cls = classes[c_idx[0].item()]
            c_conf = c_top[0].item() * 100.0

        true_cls = "Tomato___Early_blight" if "early" in f.lower() else ("Tomato___Late_blight" if "late" in f.lower() else "Tomato___healthy")

        b_is_corr = (b_cls == true_cls)
        c_is_corr = (c_cls == true_cls)

        if b_is_corr:
            base_corr += 1
        if c_is_corr:
            cand_corr += 1

        b_str = f"{b_cls.replace('Tomato___','')} ({b_conf:.1f}%)"
        c_str = f"{c_cls.replace('Tomato___','')} ({c_conf:.1f}%)"
        print(f"{f:24s} | {true_cls.replace('Tomato___',''):20s} | {b_str:24s} | {c_str:24s}")

        detailed_records.append({
            "filename": f,
            "true_class": true_cls,
            "baseline_pred": b_cls,
            "baseline_conf": round(b_conf, 2),
            "baseline_correct": b_is_corr,
            "candidate_pred": c_cls,
            "candidate_conf": round(c_conf, 2),
            "candidate_correct": c_is_corr
        })

    print("-" * 105)
    print(f"Baseline Accuracy on Failure Set:  {base_corr}/{total} ({base_corr/total*100.0:.1f}%)")
    print(f"Candidate Accuracy on Failure Set: {cand_corr}/{total} ({cand_corr/total*100.0:.1f}%)")
    print("=" * 105)

    with open(os.path.join(PROJECT_ROOT, "images", "before_after_comparison.json"), "w") as f:
        json.dump(detailed_records, f, indent=2)

if __name__ == "__main__":
    run_comprehensive_evaluation()
