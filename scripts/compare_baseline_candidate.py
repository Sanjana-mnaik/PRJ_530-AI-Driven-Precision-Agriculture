"""
Compare baseline vs candidate per-class metrics on 350 held-out test images
"""

import os
import sys
import json

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def compare_metrics():
    base_file = os.path.join(PROJECT_ROOT, "ai", "models", "weights", "model_metrics.json")
    cand_file = os.path.join(PROJECT_ROOT, "ai", "models", "weights", "candidate_metrics.json")

    with open(base_file, "r") as f:
        base = json.load(f)["test_evaluation"]

    with open(cand_file, "r") as f:
        cand = json.load(f)

    print("=" * 80)
    print("PER-CLASS COMPARISON ON 350 HELD-OUT TEST SPLIT")
    print("=" * 80)
    print(f"Overall Accuracy: Baseline = {base['test_accuracy']}%  |  Candidate = {cand['candidate_test_accuracy']}%")
    print(f"Macro F1 Score:   Baseline = {base['macro_f1']}%  |  Candidate = {cand['candidate_macro_f1']}%")
    print("-" * 80)
    print(f"{'Class Name':26s} | {'Base Prec':9s} {'Base Rec':8s} {'Base F1':8s} | {'Cand Prec':9s} {'Cand Rec':8s} {'Cand F1':8s}")
    print("-" * 80)

    for cls, b_m in base["per_class"].items():
        c_m = cand["candidate_per_class"][cls]
        print(f"{cls:26s} | {b_m['precision']:8.1f}% {b_m['recall']:7.1f}% {b_m['f1_score']:7.1f}% | {c_m['precision']:8.1f}% {c_m['recall']:7.1f}% {c_m['f1_score']:7.1f}%")

if __name__ == "__main__":
    compare_metrics()
