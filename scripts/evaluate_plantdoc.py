"""
evaluate_plantdoc.py
--------------------
Evaluates the KrishiAI production model (ai/models/weights/krishi_model.pth)
on the external PlantDoc benchmark dataset without modifying model weights,
architecture, class mapping, or inference hyperparameters.

Outputs:
- external_datasets/plantdoc/predictions.csv
- external_datasets/plantdoc/confusion_matrix.csv
"""

import os
import sys
import json
import csv
import math
import torch
import torch.nn.functional as F
from torchvision import transforms
from PIL import Image
from collections import defaultdict

# Add project root to path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.models.crop_net import KrishiCropNet

# Configuration matching production inference (ai/inference/predictor.py)
MODEL_PATH = os.path.join(PROJECT_ROOT, 'ai', 'models', 'weights', 'krishi_model.pth')
CLASS_MAPPING_PATH = os.path.join(PROJECT_ROOT, 'ai', 'models', 'weights', 'class_mapping.json')
PLANTDOC_MAPPING_PATH = os.path.join(PROJECT_ROOT, 'external_datasets', 'plantdoc', 'class_mapping.csv')
IMAGES_BASE = os.path.join(PROJECT_ROOT, 'external_datasets', 'plantdoc', 'images')
PREDICTIONS_CSV = os.path.join(PROJECT_ROOT, 'external_datasets', 'plantdoc', 'predictions.csv')
CONFUSION_CSV = os.path.join(PROJECT_ROOT, 'external_datasets', 'plantdoc', 'confusion_matrix.csv')

OPTIMAL_TEMPERATURE = 0.9075

# Preprocessing matching production: Resize(256) -> CenterCrop(224) -> ToTensor -> Normalize
INFERENCE_TRANSFORMS = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

def load_production_model(device):
    with open(CLASS_MAPPING_PATH, 'r') as f:
        class_mapping = json.load(f)
    num_classes = len(class_mapping)

    model = KrishiCropNet(num_classes=num_classes)
    checkpoint = torch.load(MODEL_PATH, map_location=device, weights_only=False)
    
    if 'model_state_dict' in checkpoint:
        model.load_state_dict(checkpoint['model_state_dict'])
    else:
        model.load_state_dict(checkpoint)
        
    model.to(device)
    model.eval()
    return model, class_mapping

def load_plantdoc_mapping():
    mapping = {}
    with open(PLANTDOC_MAPPING_PATH, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['is_supported'].lower() == 'true':
                mapping[row['original_plantdoc_label']] = row['krishi_class']
    return mapping

def calculate_entropy(probs):
    entropy = 0.0
    for p in probs:
        if p > 1e-8:
            entropy -= p * math.log(p)
    return entropy

def compute_metrics(y_true, y_pred, classes):
    # Compute per-class and macro precision, recall, F1
    per_class = {}
    tp = defaultdict(int)
    fp = defaultdict(int)
    fn = defaultdict(int)
    support = defaultdict(int)

    for yt, yp in zip(y_true, y_pred):
        support[yt] += 1
        if yt == yp:
            tp[yt] += 1
        else:
            fp[yp] += 1
            fn[yt] += 1

    total_correct = sum(tp.values())
    total_samples = len(y_true)
    accuracy = total_correct / total_samples if total_samples > 0 else 0.0

    present_classes = sorted(list(set(y_true)))

    precisions = []
    recalls = []
    f1s = []

    for cls in present_classes:
        c_tp = tp[cls]
        c_fp = fp[cls]
        c_fn = fn[cls]
        c_sup = support[cls]

        p = c_tp / (c_tp + c_fp) if (c_tp + c_fp) > 0 else 0.0
        r = c_tp / (c_tp + c_fn) if (c_tp + c_fn) > 0 else 0.0
        f1 = (2 * p * r) / (p + r) if (p + r) > 0 else 0.0

        per_class[cls] = {
            'precision': p,
            'recall': r,
            'f1': f1,
            'support': c_sup,
            'tp': c_tp,
            'fp': c_fp,
            'fn': c_fn
        }

        precisions.append(p)
        recalls.append(r)
        f1s.append(f1)

    macro_precision = sum(precisions) / len(precisions) if precisions else 0.0
    macro_recall = sum(recalls) / len(recalls) if recalls else 0.0
    macro_f1 = sum(f1s) / len(f1s) if f1s else 0.0

    return {
        'accuracy': accuracy,
        'macro_precision': macro_precision,
        'macro_recall': macro_recall,
        'macro_f1': macro_f1,
        'total_correct': total_correct,
        'total_samples': total_samples,
        'per_class': per_class
    }

def main():
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Loading production model from: {MODEL_PATH}")
    print(f"Execution Device: {device}")
    print(f"Applied Optimal Temperature: {OPTIMAL_TEMPERATURE}")

    model, class_mapping = load_production_model(device)
    # class_mapping is str(index) -> class_name
    idx_to_class = {int(k): v for k, v in class_mapping.items()}
    class_to_idx = {v: int(k) for k, v in class_mapping.items()}
    all_krishi_classes = [idx_to_class[i] for i in range(len(idx_to_class))]

    plantdoc_map = load_plantdoc_mapping()
    print(f"Loaded {len(plantdoc_map)} supported PlantDoc class mappings.")

    # Collect images
    image_records = []
    for split in ['test', 'train']:
        split_dir = os.path.join(IMAGES_BASE, split)
        if not os.path.exists(split_dir):
            continue
        for folder_name in os.listdir(split_dir):
            folder_path = os.path.join(split_dir, folder_name)
            if not os.path.isdir(folder_path):
                continue
            # Match folder name to original PlantDoc label
            orig_label = folder_name
            if orig_label not in plantdoc_map:
                # Try unsanitized or case variants
                matched = False
                for k in plantdoc_map:
                    if k.replace(' ', '_').lower() == folder_name.lower() or k.lower() == folder_name.lower():
                        orig_label = k
                        matched = True
                        break
                if not matched:
                    continue

            gt_krishi = plantdoc_map[orig_label]
            for fname in os.listdir(folder_path):
                fpath = os.path.join(folder_path, fname)
                if os.path.isfile(fpath) and fname.lower().endswith(('.jpg', '.jpeg', '.png')):
                    image_records.append({
                        'split': split,
                        'folder': folder_name,
                        'orig_label': orig_label,
                        'gt_krishi': gt_krishi,
                        'path': fpath,
                        'filename': fname
                    })

    print(f"Found {len(image_records)} supported images to evaluate.")

    # Evaluate
    predictions = []
    print("\nRunning inference...")

    with torch.no_grad():
        for idx, rec in enumerate(image_records, 1):
            try:
                img = Image.open(rec['path']).convert('RGB')
                tensor = INFERENCE_TRANSFORMS(img).unsqueeze(0).to(device)

                raw_logits = model(tensor) # [1, 14]
                calibrated_logits = raw_logits / OPTIMAL_TEMPERATURE

                raw_probs = F.softmax(raw_logits, dim=1).squeeze(0).cpu().numpy()
                cal_probs = F.softmax(calibrated_logits, dim=1).squeeze(0).cpu().numpy()

                top_indices = cal_probs.argsort()[::-1]
                pred_idx = top_indices[0]
                top2_idx = top_indices[1]

                pred_class = idx_to_class[pred_idx]
                top2_class = idx_to_class[top2_idx]
                cal_conf = float(cal_probs[pred_idx])
                raw_conf = float(raw_probs[pred_idx])
                top2_conf = float(cal_probs[top2_idx])
                entropy = calculate_entropy(cal_probs)

                is_correct = (pred_class == rec['gt_krishi'])

                predictions.append({
                    'image_id': f"{rec['split']}_{rec['folder']}_{rec['filename']}",
                    'split': rec['split'],
                    'original_plantdoc_class': rec['orig_label'],
                    'ground_truth_krishi_class': rec['gt_krishi'],
                    'predicted_class': pred_class,
                    'is_correct': is_correct,
                    'confidence_calibrated': cal_conf,
                    'confidence_uncalibrated': raw_conf,
                    'entropy': entropy,
                    'top2_class': top2_class,
                    'top2_confidence': top2_conf,
                    'path': rec['path']
                })
            except Exception as e:
                print(f"[ERROR] Failed to process {rec['path']}: {e}")

            if idx % 100 == 0 or idx == len(image_records):
                print(f"Processed {idx}/{len(image_records)} images...")

    # Save predictions.csv
    print(f"\nWriting predictions to: {PREDICTIONS_CSV}")
    with open(PREDICTIONS_CSV, 'w', newline='', encoding='utf-8') as f:
        fieldnames = [
            'image_id', 'split', 'original_plantdoc_class',
            'ground_truth_krishi_class', 'predicted_class', 'is_correct',
            'confidence_calibrated', 'confidence_uncalibrated', 'entropy',
            'top2_class', 'top2_confidence'
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        for p in predictions:
            writer.writerow(p)

    # Compute confusion matrix
    cm = defaultdict(lambda: defaultdict(int))
    for p in predictions:
        cm[p['ground_truth_krishi_class']][p['predicted_class']] += 1

    # Save confusion_matrix.csv
    print(f"Writing confusion matrix to: {CONFUSION_CSV}")
    with open(CONFUSION_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['ground_truth_class'] + all_krishi_classes)
        for gt in all_krishi_classes:
            row = [gt] + [cm[gt][pred] for pred in all_krishi_classes]
            writer.writerow(row)

    # Print Evaluation Summaries
    print("\n" + "="*70)
    print("PLANTDOC EXTERNAL BENCHMARK EVALUATION RESULTS")
    print("="*70)

    # 1. Primary Test Split Evaluation
    test_preds = [p for p in predictions if p['split'] == 'test']
    if test_preds:
        y_true_test = [p['ground_truth_krishi_class'] for p in test_preds]
        y_pred_test = [p['predicted_class'] for p in test_preds]
        test_metrics = compute_metrics(y_true_test, y_pred_test, all_krishi_classes)

        corr_confs = [p['confidence_calibrated'] for p in test_preds if p['is_correct']]
        inc_confs = [p['confidence_calibrated'] for p in test_preds if not p['is_correct']]
        avg_corr_conf = sum(corr_confs)/len(corr_confs) if corr_confs else 0.0
        avg_inc_conf = sum(inc_confs)/len(inc_confs) if inc_confs else 0.0

        print(f"\n--- PRIMARY BENCHMARK: TEST SPLIT ({len(test_preds)} images) ---")
        print(f"Accuracy         : {test_metrics['accuracy']*100:.2f}% ({test_metrics['total_correct']}/{test_metrics['total_samples']})")
        print(f"Macro Precision  : {test_metrics['macro_precision']*100:.2f}%")
        print(f"Macro Recall     : {test_metrics['macro_recall']*100:.2f}%")
        print(f"Macro F1 Score   : {test_metrics['macro_f1']*100:.2f}%")
        print(f"Avg Conf (Correct): {avg_corr_conf*100:.2f}%")
        print(f"Avg Conf (Error)  : {avg_inc_conf*100:.2f}%")

        print("\nPer-Class Breakdown (Test Split):")
        print(f"{'Class Name':30} | {'Prec':>6} | {'Recall':>6} | {'F1':>6} | {'Support':>7}")
        print("-" * 65)
        for cls, m in sorted(test_metrics['per_class'].items()):
            print(f"{cls:30} | {m['precision']*100:5.1f}% | {m['recall']*100:5.1f}% | {m['f1']*100:5.1f}% | {m['support']:7d}")

    # 2. Combined All Images Evaluation
    y_true_all = [p['ground_truth_krishi_class'] for p in predictions]
    y_pred_all = [p['predicted_class'] for p in predictions]
    all_metrics = compute_metrics(y_true_all, y_pred_all, all_krishi_classes)

    corr_confs_all = [p['confidence_calibrated'] for p in predictions if p['is_correct']]
    inc_confs_all = [p['confidence_calibrated'] for p in predictions if not p['is_correct']]
    avg_corr_conf_all = sum(corr_confs_all)/len(corr_confs_all) if corr_confs_all else 0.0
    avg_inc_conf_all = sum(inc_confs_all)/len(inc_confs_all) if inc_confs_all else 0.0

    print(f"\n--- FULL DATASET: ALL EXTRACTED IMAGES ({len(predictions)} images) ---")
    print(f"Accuracy         : {all_metrics['accuracy']*100:.2f}% ({all_metrics['total_correct']}/{all_metrics['total_samples']})")
    print(f"Macro Precision  : {all_metrics['macro_precision']*100:.2f}%")
    print(f"Macro Recall     : {all_metrics['macro_recall']*100:.2f}%")
    print(f"Macro F1 Score   : {all_metrics['macro_f1']*100:.2f}%")
    print(f"Avg Conf (Correct): {avg_corr_conf_all*100:.2f}%")
    print(f"Avg Conf (Error)  : {avg_inc_conf_all*100:.2f}%")

    print("\nPer-Class Breakdown (All Extracted):")
    print(f"{'Class Name':30} | {'Prec':>6} | {'Recall':>6} | {'F1':>6} | {'Support':>7}")
    print("-" * 65)
    for cls, m in sorted(all_metrics['per_class'].items()):
        print(f"{cls:30} | {m['precision']*100:5.1f}% | {m['recall']*100:5.1f}% | {m['f1']*100:5.1f}% | {m['support']:7d}")

    print("\n" + "="*70)

if __name__ == '__main__':
    main()
