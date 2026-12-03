"""
Evaluate Candidate Model with Foliar Bounding-Box Cropping on Failure Images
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

from ai.models.crop_net import build_model
from ai.preprocessing.transforms import get_inference_transforms, load_and_convert_image

def crop_white_bg(img, white_thresh=215, margin=15):
    arr = np.array(img.convert('RGB'))
    non_white = (arr[..., 0] <= white_thresh) | (arr[..., 1] <= white_thresh) | (arr[..., 2] <= white_thresh)
    ratio = non_white.mean()
    if 0.05 < ratio < 0.85:
        coords = np.argwhere(non_white)
        y0, x0 = coords.min(axis=0)
        y1, x1 = coords.max(axis=0) + 1
        h, w = arr.shape[:2]
        x0 = max(0, x0 - margin)
        y0 = max(0, y0 - margin)
        x1 = min(w, x1 + margin)
        y1 = min(h, y1 + margin)
        return img.crop((x0, y0, x1, y1)), True
    return img, False

def test_cand_with_crop():
    device = torch.device("cpu")
    with open(os.path.join(PROJECT_ROOT, "ai", "models", "weights", "class_mapping.json")) as f:
        import json
        class_map = json.load(f)
        classes = [class_map[str(i)] for i in range(len(class_map))]

    cand_ckpt = torch.load(os.path.join(PROJECT_ROOT, "ai", "models", "weights", "candidate_model.pth"), map_location=device)
    cand_model = build_model(num_classes=len(classes), pretrained=False)
    cand_model.load_state_dict(cand_ckpt['model_state_dict'])
    cand_model.eval()
    cand_T = 0.9075
    transform = get_inference_transforms()

    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    files = sorted(os.listdir(fail_dir))

    correct = 0
    total = 0

    print("=" * 105)
    print("CANDIDATE MODEL + AUTOMATIC FOLIAR FRAMING ON FAILURE IMAGES")
    print("=" * 105)

    for f in files:
        if not f.lower().endswith(('.jpg', '.png')):
            continue
        total += 1
        p = os.path.join(fail_dir, f)
        raw_img = load_and_convert_image(p)
        framed_img, was_framed = crop_white_bg(raw_img)
        tensor = transform(framed_img).unsqueeze(0)

        with torch.no_grad():
            out = cand_model(tensor) / cand_T
            probs = F.softmax(out, dim=1)[0]
            top_prob, top_idx = torch.topk(probs, 1)
            pred_cls = classes[top_idx[0].item()]
            conf = top_prob[0].item() * 100.0

        true_cls = "Tomato___Early_blight" if "early" in f.lower() else ("Tomato___Late_blight" if "late" in f.lower() else "Tomato___healthy")
        is_corr = (pred_cls == true_cls)
        if is_corr:
            correct += 1
        status = "CORRECT" if is_corr else "WRONG"
        print(f"  [{status:7s}] {f:22s} | True: {true_cls.replace('Tomato___',''):12s} | Pred: {pred_cls.replace('Tomato___',''):12s} ({conf:5.1f}%) | Framed: {was_framed}")

    print("-" * 105)
    print(f"Total Correct: {correct}/{total} ({correct/total*100.0:.1f}%)")
    print("=" * 105)

if __name__ == "__main__":
    test_cand_with_crop()
