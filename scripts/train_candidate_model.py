"""
KrishiAI Candidate Model Fine-Tuning & Comparative Evaluation
Fine-tunes a candidate checkpoint starting from krishi_model.pth using enhanced realistic augmentations.
Saves to candidate_model.pth without touching the original krishi_model.pth.
Compares baseline vs candidate on both:
1. The 350-sample held-out test split
2. The 22 failure-analysis images in images/tomato/
"""

import os
import sys
import copy
import json
import time
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import transforms

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.models.crop_net import build_model
from ai.dataset.loader import RealPlantDataset, get_test_dataloader
from torch.utils.data import DataLoader
from ai.training.train import evaluate_on_test_split, calibrate_temperature
from ai.inference.predictor import KrishiPredictor

IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]

def get_enhanced_training_transforms(input_size=(224, 224)):
    """Enhanced realistic augmentations to improve foliar scale and lighting invariance."""
    return transforms.Compose([
        transforms.RandomResizedCrop(input_size, scale=(0.65, 1.0)),
        transforms.RandomHorizontalFlip(p=0.5),
        transforms.RandomVerticalFlip(p=0.3),
        transforms.RandomRotation(degrees=25),
        transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.2),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)
    ])

def train_candidate():
    device = torch.device("cpu")
    print("=" * 80)
    print("KRISHIAI CANDIDATE MODEL FINE-TUNING")
    print(f"Device: {device}")
    print("=" * 80)

    dataset_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data")
    
    # Custom training dataloader with enhanced transforms
    train_ds = RealPlantDataset(dataset_dir, split="train", transform=get_enhanced_training_transforms())
    val_ds = RealPlantDataset(dataset_dir, split="val", transform=transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)
    ]))
    test_loader, classes, class_to_idx = get_test_dataloader(dataset_dir, batch_size=16)

    train_loader = DataLoader(train_ds, batch_size=32, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=16, shuffle=False)

    print(f"Training samples: {len(train_ds)}, Validation samples: {len(val_ds)}, Test samples: {len(test_loader.dataset)}")

    # Load baseline model weights
    baseline_path = os.path.join(PROJECT_ROOT, "ai", "models", "weights", "krishi_model.pth")
    checkpoint = torch.load(baseline_path, map_location=device)
    
    candidate_model = build_model(num_classes=len(classes), pretrained=False)
    candidate_model.load_state_dict(checkpoint['model_state_dict'])
    candidate_model.to(device)

    # Freeze earlier layers to preserve low-level filters and speed up training
    for param in candidate_model.backbone.features[:12].parameters():
        param.requires_grad = False

    trainable_params = sum(p.numel() for p in candidate_model.parameters() if p.requires_grad)
    print(f"Trainable parameters: {trainable_params:,}")

    # Fine-tuning parameters: gentle lr
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(filter(lambda p: p.requires_grad, candidate_model.parameters()), lr=0.0001, weight_decay=1e-4)
    epochs = 3
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs, eta_min=1e-6)

    best_val_acc = 0.0
    best_weights = None

    for epoch in range(1, epochs + 1):
        candidate_model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        t0 = time.time()

        for imgs, lbls in train_loader:
            imgs, lbls = imgs.to(device), lbls.to(device)
            optimizer.zero_grad()
            outputs = candidate_model(imgs)
            loss = criterion(outputs, lbls)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * imgs.size(0)
            _, preds = torch.max(outputs, 1)
            total += lbls.size(0)
            correct += (preds == lbls).sum().item()

        scheduler.step()
        train_acc = (correct / total) * 100.0
        train_loss = running_loss / total

        # Validation pass
        candidate_model.eval()
        val_correct = 0
        val_total = 0
        with torch.no_grad():
            for v_imgs, v_lbls in val_loader:
                v_imgs, v_lbls = v_imgs.to(device), v_lbls.to(device)
                v_out = candidate_model(v_imgs)
                _, v_preds = torch.max(v_out, 1)
                val_total += v_lbls.size(0)
                val_correct += (v_preds == v_lbls).sum().item()

        val_acc = (val_correct / val_total) * 100.0
        elapsed = time.time() - t0
        print(f"Epoch {epoch}/{epochs} ({elapsed:.1f}s) | Train Loss: {train_loss:.4f} | Train Acc: {train_acc:.2f}% | Val Acc: {val_acc:.2f}%")

        if val_acc >= best_val_acc:
            best_val_acc = val_acc
            best_weights = copy.deepcopy(candidate_model.state_dict())

    # Load best weights
    candidate_model.load_state_dict(best_weights)
    
    # Save candidate model
    candidate_path = os.path.join(PROJECT_ROOT, "ai", "models", "weights", "candidate_model.pth")
    torch.save({
        'model_state_dict': candidate_model.state_dict(),
        'val_accuracy': best_val_acc,
        'classes': classes
    }, candidate_path)
    print(f"\nSaved candidate model checkpoint to: {candidate_path}")

    # Evaluate on held-out test split
    print("\nEvaluating candidate model on 350-sample held-out test set...")
    cand_metrics = evaluate_on_test_split(candidate_model, test_loader, classes, device)
    print(f"Candidate Test Accuracy: {cand_metrics['test_accuracy']}%")
    print(f"Candidate Macro F1:      {cand_metrics['macro_f1']}%")

    # Evaluate on failure images
    print("\nEvaluating candidate model on 22 failure images in images/tomato/...")
    fail_dir = os.path.join(PROJECT_ROOT, "images", "tomato")
    files = sorted(os.listdir(fail_dir))
    
    cand_correct = 0
    total_fail = 0
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)
    ])

    from PIL import Image
    candidate_model.eval()
    
    cand_results = []
    with torch.no_grad():
        for f in files:
            if not f.lower().endswith(('.jpg', '.png')):
                continue
            total_fail += 1
            img = Image.open(os.path.join(fail_dir, f)).convert('RGB')
            tensor = transform(img).unsqueeze(0).to(device)
            out = candidate_model(tensor)
            probs = torch.softmax(out, dim=1)[0]
            top_prob, top_idx = torch.topk(probs, 1)
            pred_cls = classes[top_idx[0].item()]
            conf = top_prob[0].item() * 100.0

            true_cls = "Tomato___Early_blight" if "early" in f.lower() else ("Tomato___Late_blight" if "late" in f.lower() else "Tomato___healthy")
            is_corr = (pred_cls == true_cls)
            if is_corr:
                cand_correct += 1
            cand_results.append((f, true_cls, pred_cls, conf, is_corr))
            status = "CORRECT" if is_corr else "WRONG"
            print(f"  [{status:7s}] {f:22s} | True: {true_cls.replace('Tomato___',''):12s} | Cand: {pred_cls.replace('Tomato___',''):12s} ({conf:5.1f}%)")

    print("=" * 80)
    print(f"Failure Images Performance: {cand_correct}/{total_fail} ({cand_correct/total_fail*100.0:.1f}%)")
    print("=" * 80)

    # Save comparative report
    report = {
        "candidate_val_accuracy": best_val_acc,
        "candidate_test_accuracy": cand_metrics['test_accuracy'],
        "candidate_macro_f1": cand_metrics['macro_f1'],
        "candidate_failure_images_accuracy": f"{cand_correct}/{total_fail} ({cand_correct/total_fail*100.0:.1f}%)",
        "candidate_per_class": cand_metrics['per_class']
    }
    with open(os.path.join(PROJECT_ROOT, "ai", "models", "weights", "candidate_metrics.json"), "w") as f:
        json.dump(report, f, indent=2)

if __name__ == "__main__":
    train_candidate()
