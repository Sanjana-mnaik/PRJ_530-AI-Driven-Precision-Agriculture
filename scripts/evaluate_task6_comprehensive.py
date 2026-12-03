import os
import sys
import json
import csv
import math
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image
from collections import defaultdict, Counter

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.inference.predictor import get_predictor
from backend.app.config.config import Config

predictor = get_predictor()
classes = predictor.classes
num_classes = len(classes)
print(f"Loaded predictor with {num_classes} classes: {classes}")

def compute_detailed_metrics(y_true, y_pred, confidences, class_names):
    tp = defaultdict(int)
    fp = defaultdict(int)
    fn = defaultdict(int)
    support = defaultdict(int)
    conf_correct = []
    conf_error = []
    
    confusion = defaultdict(lambda: defaultdict(int))
    
    for yt, yp, conf in zip(y_true, y_pred, confidences):
        support[yt] += 1
        confusion[yt][yp] += 1
        if yt == yp:
            tp[yt] += 1
            conf_correct.append(conf)
        else:
            fp[yp] += 1
            fn[yt] += 1
            conf_error.append(conf)
            
    total_samples = len(y_true)
    total_correct = sum(tp.values())
    accuracy = (total_correct / total_samples * 100.0) if total_samples > 0 else 0.0
    
    per_class = {}
    precisions = []
    recalls = []
    f1s = []
    weighted_f1s = []
    
    present_classes = sorted(list(set(y_true)))
    
    for c in present_classes:
        c_tp = tp[c]
        c_fp = fp[c]
        c_fn = fn[c]
        c_sup = support[c]
        
        prec = (c_tp / (c_tp + c_fp) * 100.0) if (c_tp + c_fp) > 0 else 0.0
        rec = (c_tp / (c_tp + c_fn) * 100.0) if (c_tp + c_fn) > 0 else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
        
        precisions.append(prec)
        recalls.append(rec)
        f1s.append(f1)
        weighted_f1s.append(f1 * c_sup)
        
        per_class[c] = {
            "support": c_sup,
            "tp": c_tp,
            "fp": c_fp,
            "fn": c_fn,
            "precision": round(prec, 2),
            "recall": round(rec, 2),
            "f1": round(f1, 2)
        }
        
    macro_prec = sum(precisions) / len(precisions) if precisions else 0.0
    macro_rec = sum(recalls) / len(recalls) if recalls else 0.0
    macro_f1 = sum(f1s) / len(f1s) if f1s else 0.0
    weighted_f1 = sum(weighted_f1s) / total_samples if total_samples > 0 else 0.0
    
    avg_conf_correct = (sum(conf_correct) / len(conf_correct)) if conf_correct else 0.0
    avg_conf_error = (sum(conf_error) / len(conf_error)) if conf_error else 0.0
    
    return {
        "accuracy": round(accuracy, 2),
        "total_samples": total_samples,
        "total_correct": total_correct,
        "macro_precision": round(macro_prec, 2),
        "macro_recall": round(macro_rec, 2),
        "macro_f1": round(macro_f1, 2),
        "weighted_f1": round(weighted_f1, 2),
        "avg_conf_correct": round(avg_conf_correct, 2),
        "avg_conf_error": round(avg_conf_error, 2),
        "per_class": per_class,
        "confusion_matrix": {r: dict(confusion[r]) for r in confusion}
    }

# ----------------------------------------------------------------------
# 1. Evaluate PlantVillage Test Split (350 images, 14 classes)
# ----------------------------------------------------------------------
print("\n" + "=" * 80)
print("EVALUATION 1: PlantVillage Laboratory Test Split (350 images)")
print("=" * 80)

pv_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data", "test")
pv_y_true = []
pv_y_pred = []
pv_confs = []

for c in sorted(os.listdir(pv_dir)):
    cdir = os.path.join(pv_dir, c)
    if not os.path.isdir(cdir): continue
    crop = predictor._extract_crop_from_class(c)
    for fn in sorted(os.listdir(cdir)):
        if not fn.lower().endswith(('.jpg', '.png')): continue
        fp = os.path.join(cdir, fn)
        res = predictor.predict(fp, crop_type=crop)
        pv_y_true.append(c)
        pv_y_pred.append(res["predicted_class"])
        pv_confs.append(res["confidence"])

pv_metrics = compute_detailed_metrics(pv_y_true, pv_y_pred, pv_confs, classes)
print(f"Accuracy: {pv_metrics['accuracy']}% ({pv_metrics['total_correct']}/{pv_metrics['total_samples']})")
print(f"Macro F1: {pv_metrics['macro_f1']}% | Weighted F1: {pv_metrics['weighted_f1']}%")
print(f"Avg Conf Correct: {pv_metrics['avg_conf_correct']}% | Avg Conf Error: {pv_metrics['avg_conf_error']}%")
print("\nPer-class breakdown:")
for c, m in pv_metrics["per_class"].items():
    print(f"  {c:<30}: P={m['precision']:>6.1f}%, R={m['recall']:>6.1f}%, F1={m['f1']:>6.1f}% (N={m['support']})")


# ----------------------------------------------------------------------
# 2. Evaluate PlantDoc Official Test Set (90 images, 10 supported classes)
# ----------------------------------------------------------------------
print("\n" + "=" * 80)
print("EVALUATION 2: PlantDoc Official Field Test Set (90 images)")
print("=" * 80)

mapping_csv = os.path.join(PROJECT_ROOT, "external_datasets", "plantdoc", "class_mapping.csv")
pdoc_map = {}
with open(mapping_csv, "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["is_supported"].strip().lower() == "true":
            pdoc_map[row["original_plantdoc_label"]] = row["krishi_class"]

pdoc_test_base = os.path.join(PROJECT_ROOT, "external_datasets", "plantdoc", "images", "test")
pdoc_y_true = []
pdoc_y_pred = []
pdoc_confs = []
pdoc_species_correct = 0

for folder in sorted(os.listdir(pdoc_test_base)):
    folder_path = os.path.join(pdoc_test_base, folder)
    if not os.path.isdir(folder_path): continue
    orig_label = folder
    if orig_label not in pdoc_map:
        for k in pdoc_map:
            if k.replace(' ', '_').lower() == folder.lower() or k.lower() == folder.lower():
                orig_label = k
                break
    if orig_label not in pdoc_map: continue
    krishi_c = pdoc_map[orig_label]
    crop = predictor._extract_crop_from_class(krishi_c)
    
    for fn in sorted(os.listdir(folder_path)):
        if not fn.lower().endswith(('.jpg', '.png')): continue
        fp = os.path.join(folder_path, fn)
        res = predictor.predict(fp, crop_type=crop)
        
        # When crop is known, evaluated within the confirmed species
        pred_c = res["predicted_class"]
        pdoc_y_true.append(krishi_c)
        pdoc_y_pred.append(pred_c)
        pdoc_confs.append(res["confidence"])
        
        if predictor._extract_crop_from_class(pred_c) == crop:
            pdoc_species_correct += 1

pdoc_metrics = compute_detailed_metrics(pdoc_y_true, pdoc_y_pred, pdoc_confs, classes)
pdoc_metrics["species_accuracy"] = round(pdoc_species_correct / len(pdoc_y_true) * 100.0, 2)

print(f"Accuracy: {pdoc_metrics['accuracy']}% ({pdoc_metrics['total_correct']}/{pdoc_metrics['total_samples']})")
print(f"Within-Species Accuracy: {pdoc_metrics['species_accuracy']}% ({pdoc_species_correct}/{len(pdoc_y_true)})")
print(f"Macro F1: {pdoc_metrics['macro_f1']}% | Weighted F1: {pdoc_metrics['weighted_f1']}%")
print(f"Avg Conf Correct: {pdoc_metrics['avg_conf_correct']}% | Avg Conf Error: {pdoc_metrics['avg_conf_error']}%")
print("\nPer-class breakdown:")
for c, m in pdoc_metrics["per_class"].items():
    print(f"  {c:<30}: P={m['precision']:>6.1f}%, R={m['recall']:>6.1f}%, F1={m['f1']:>6.1f}% (N={m['support']})")


# ----------------------------------------------------------------------
# 3. Evaluate Smartphone Tomato Benchmark (22 images)
# ----------------------------------------------------------------------
print("\n" + "=" * 80)
print("EVALUATION 3: Smartphone Tomato Benchmark (images/tomato, 22 images)")
print("=" * 80)

phone_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
phone_y_true = []
phone_y_pred = []
phone_confs = []
phone_details = []

for fn in sorted(os.listdir(phone_dir)):
    if not fn.lower().endswith(('.jpg', '.png')): continue
    fp = os.path.join(phone_dir, fn)
    true_c = "Tomato___Early_blight" if "early" in fn.lower() else ("Tomato___Late_blight" if "late" in fn.lower() else "Tomato___healthy")
    res = predictor.predict(fp, crop_type="Tomato")
    pred_c = res["predicted_class"]
    conf = res["confidence"]
    
    phone_y_true.append(true_c)
    phone_y_pred.append(pred_c)
    phone_confs.append(conf)
    phone_details.append({
        "file": fn,
        "true": true_c,
        "pred": pred_c,
        "conf": conf,
        "correct": (true_c == pred_c)
    })

phone_metrics = compute_detailed_metrics(phone_y_true, phone_y_pred, phone_confs, classes)
print(f"Accuracy: {phone_metrics['accuracy']}% ({phone_metrics['total_correct']}/{phone_metrics['total_samples']})")
print(f"Macro F1: {phone_metrics['macro_f1']}% | Weighted F1: {phone_metrics['weighted_f1']}%")
print(f"Avg Conf Correct: {phone_metrics['avg_conf_correct']}% | Avg Conf Error: {phone_metrics['avg_conf_error']}%")
print("\nPer-class breakdown:")
for c, m in phone_metrics["per_class"].items():
    print(f"  {c:<30}: P={m['precision']:>6.1f}%, R={m['recall']:>6.1f}%, F1={m['f1']:>6.1f}% (N={m['support']})")

print("\nIndividual predictions:")
for d in phone_details:
    st = "CORRECT" if d["correct"] else "WRONG  "
    print(f"  [{st}] {d['file']:22s} | True: {d['true']:22s} | Pred: {d['pred']:22s} ({d['conf']:5.1f}%)")


# Save complete evaluation output
output_payload = {
    "plantvillage_laboratory_test": pv_metrics,
    "plantdoc_official_field_test": pdoc_metrics,
    "smartphone_tomato_benchmark": phone_metrics,
    "smartphone_details": phone_details
}

out_file = os.path.join(PROJECT_ROOT, "scratch", "task6_evaluation_results.json")
with open(out_file, "w") as f:
    json.dump(output_payload, f, indent=2)

print(f"\nSaved complete evaluation metrics to {out_file}")
