"""
Audit Tomato Failure Cases in images/tomato/
Evaluates all 22 images against the baseline model KrishiPredictor.
Records filename, proposed true label, raw logits top class, calibrated prediction, confidence,
top-3 candidates, entropy, and error classification.
"""

import os
import sys
import json
import torch
import torch.nn.functional as F
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.inference.predictor import KrishiPredictor
from ai.preprocessing.transforms import load_and_convert_image

def audit_failure_images():
    img_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    if not os.path.exists(img_dir):
        print(f"Directory not found: {img_dir}")
        return

    predictor = KrishiPredictor()
    files = sorted(os.listdir(img_dir))
    
    results = []

    print("=" * 100)
    print("BASELINE AUDIT OF IMAGES IN images/tomato/")
    print("=" * 100)

    for fname in files:
        if not fname.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
            continue
        
        fpath = os.path.join(img_dir, fname)

        # Infer proposed ground-truth class from filename
        fname_lower = fname.lower()
        if "early" in fname_lower:
            proposed_class = "Tomato___Early_blight"
        elif "late" in fname_lower:
            proposed_class = "Tomato___Late_blight"
        elif "healthy" in fname_lower:
            proposed_class = "Tomato___healthy"
        else:
            proposed_class = "Unknown"

        # Direct PyTorch raw prediction
        img = load_and_convert_image(fpath)
        tensor = predictor.transform(img).unsqueeze(0).to(predictor.device)
        with torch.no_grad():
            raw_logits = predictor.model(tensor)
            raw_probs = F.softmax(raw_logits, dim=1)[0]
            raw_top_idx = torch.argmax(raw_probs).item()
            raw_class = predictor.classes[raw_top_idx]
            raw_conf = raw_probs[raw_top_idx].item() * 100.0

        # Calibrated prediction from predictor.predict() with crop_type='Tomato'
        pred_res = predictor.predict(fpath, crop_type="Tomato")

        is_correct = (pred_res["predicted_class"] == proposed_class)

        res_item = {
            "filename": fname,
            "proposed_class": proposed_class,
            "raw_class": raw_class,
            "raw_conf": round(raw_conf, 2),
            "calibrated_class": pred_res["predicted_class"],
            "calibrated_conf": pred_res["confidence"],
            "is_correct": is_correct,
            "detected_crop": pred_res["detected_crop"],
            "crop_conflict": pred_res["crop_conflict"],
            "top_3": [(p["class"], p["confidence"]) for p in pred_res["top_predictions"]],
            "normalized_entropy": pred_res["normalized_entropy"],
            "is_uncertain": pred_res["is_uncertain"]
        }
        results.append(res_item)

        status = "CORRECT" if is_correct else "MISCLASSIFIED"
        print(f"[{status:13s}] {fname:25s} | True: {proposed_class:21s} | Pred: {pred_res['predicted_class']:22s} ({pred_res['confidence']:5.1f}%) | Entropy: {pred_res['normalized_entropy']:.2f}")

    total = len(results)
    correct_count = sum(1 for r in results if r["is_correct"])
    print("\n" + "=" * 100)
    print(f"SUMMARY: {correct_count}/{total} correct ({correct_count/total*100.0:.1f}%)")
    print("=" * 100)

    # Breakdown by proposed class
    for cls in ["Tomato___Early_blight", "Tomato___Late_blight", "Tomato___healthy"]:
        subset = [r for r in results if r["proposed_class"] == cls]
        sub_corr = sum(1 for r in subset if r["is_correct"])
        print(f"  {cls:25s}: {sub_corr}/{len(subset)} correct ({sub_corr/len(subset)*100.0:.1f}%)")
        for r in subset:
            if not r["is_correct"]:
                print(f"     -> {r['filename']} predicted as {r['calibrated_class']} ({r['calibrated_conf']}%) | Top3: {r['top_3']}")

    # Save to json for exact baseline comparison
    out_file = os.path.join(PROJECT_ROOT, "images", "baseline_audit_results.json")
    with open(out_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved baseline audit results to {out_file}")

if __name__ == "__main__":
    audit_failure_images()
