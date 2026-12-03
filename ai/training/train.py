import os
import sys
import json
import torch
import torch.nn as nn
import torch.optim as optim

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, PROJECT_ROOT)

from ai.models.crop_net import build_model
from ai.dataset.loader import get_dataloaders, get_test_dataloader
from backend.app.config.config import Config

def evaluate_on_test_split(model, test_loader, classes, device):
    """
    Evaluates model on held-out real test set.
    Calculates exact Test Accuracy, Confusion Matrix, and Per-Class / Macro Precision, Recall, F1.
    """
    model.eval()
    num_classes = len(classes)
    confusion_matrix = [[0] * num_classes for _ in range(num_classes)]
    total_test = 0
    correct_test = 0

    with torch.no_grad():
        for images, labels in test_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            _, predicted = torch.max(outputs, 1)

            total_test += labels.size(0)
            correct_test += (predicted == labels).sum().item()

            for p, l in zip(predicted, labels):
                confusion_matrix[l.item()][p.item()] += 1

    test_acc = (correct_test / total_test) * 100.0 if total_test > 0 else 0.0

    per_class_metrics = {}
    precisions = []
    recalls = []
    f1s = []

    for i in range(num_classes):
        tp = confusion_matrix[i][i]
        fp = sum(confusion_matrix[r][i] for r in range(num_classes)) - tp
        fn = sum(confusion_matrix[i][c] for c in range(num_classes)) - tp
        total_actual = tp + fn

        prec = (tp / (tp + fp)) if (tp + fp) > 0 else 0.0
        rec = (tp / (tp + fn)) if (tp + fn) > 0 else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0

        precisions.append(prec)
        recalls.append(rec)
        f1s.append(f1)

        per_class_metrics[classes[i]] = {
            "test_samples": total_actual,
            "precision": round(prec * 100.0, 2),
            "recall": round(rec * 100.0, 2),
            "f1_score": round(f1 * 100.0, 2)
        }

    macro_prec = sum(precisions) / len(precisions) * 100.0
    macro_rec = sum(recalls) / len(recalls) * 100.0
    macro_f1 = sum(f1s) / len(f1s) * 100.0

    return {
        "test_accuracy": round(test_acc, 2),
        "macro_precision": round(macro_prec, 2),
        "macro_recall": round(macro_rec, 2),
        "macro_f1": round(macro_f1, 2),
        "total_test_samples": total_test,
        "per_class": per_class_metrics,
        "confusion_matrix": confusion_matrix
    }

def calibrate_temperature(model, val_loader, device):
    """
    Finds optimal temperature T* minimizing Negative Log-Likelihood (NLL) on validation split
    following Guo et al. (2017) 'On Calibration of Modern Neural Networks'.
    """
    model.eval()
    logits_list = []
    labels_list = []
    with torch.no_grad():
        for images, labels in val_loader:
            images = images.to(device)
            outputs = model(images)
            logits_list.append(outputs.cpu())
            labels_list.append(labels)
    logits = torch.cat(logits_list, dim=0)
    labels = torch.cat(labels_list, dim=0)

    temperature = nn.Parameter(torch.ones(1) * 1.0)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.LBFGS([temperature], lr=0.01, max_iter=50)

    def eval_loss():
        optimizer.zero_grad()
        loss = criterion(logits / temperature, labels)
        loss.backward()
        return loss

    optimizer.step(eval_loss)
    optimal_t = round(float(temperature.item()), 4)
    print(f"[Temperature Calibration] Optimal Temperature T* = {optimal_t}")
    return optimal_t

def train_and_save_model(epochs=4, batch_size=16, lr=0.0008):
    """
    Train PyTorch KrishiCropNet transfer learning model on verified real PlantVillage photographs.
    Strictly real-image training only.
    Saves weights, class mapping, and evaluation metrics.
    """
    print("==========================================================")
    print("  KRISHIAI — REAL-IMAGE MODEL TRAINING & EVALUATION PIPELINE")
    print("==========================================================")
    
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[Training] Using compute device: {device}")
    
    dataset_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data")
    train_loader, val_loader, classes, class_to_idx = get_dataloaders(dataset_dir, batch_size=batch_size)
    test_loader, _, _ = get_test_dataloader(dataset_dir, batch_size=batch_size)
    
    print(f"[Dataset] Target Classes ({len(classes)}): {classes}")
    print(f"[Dataset] Real Training Samples: {len(train_loader.dataset)}")
    print(f"[Dataset] Real Validation Samples: {len(val_loader.dataset)}")
    print(f"[Dataset] Real Held-Out Test Samples: {len(test_loader.dataset)}")
    
    model = build_model(num_classes=len(classes), pretrained=True).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)
    
    best_acc = 0.0
    best_state_dict = None
    
    for epoch in range(1, epochs + 1):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item() * images.size(0)
            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            
        train_loss = running_loss / total
        train_acc = (correct / total) * 100.0
        scheduler.step()
        
        # Validation pass
        model.eval()
        val_loss = 0.0
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                loss = criterion(outputs, labels)
                
                val_loss += loss.item() * images.size(0)
                _, predicted = torch.max(outputs, 1)
                val_total += labels.size(0)
                val_correct += (predicted == labels).sum().item()
                
        val_loss = val_loss / val_total
        val_acc = (val_correct / val_total) * 100.0
        
        print(f"Epoch {epoch}/{epochs} | Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}% | Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.2f}%")
        
        if val_acc >= best_acc:
            best_acc = val_acc
            best_state_dict = {k: v.cpu().clone() for k, v in model.state_dict().items()}

    # Load best validation checkpoint for held-out testing
    if best_state_dict is not None:
        model.load_state_dict(best_state_dict)

    # Post-hoc probability calibration on validation split
    print("\n--- Calibrating Temperature Scaling (Guo et al. 2017) on Validation Split ---")
    optimal_temperature = calibrate_temperature(model, val_loader, device)

    # Final evaluation on held-out test split
    print("\n--- Evaluating Best Model on Held-Out Real-Image Test Set ---")
    test_results = evaluate_on_test_split(model, test_loader, classes, device)
    print(f"Test Accuracy:    {test_results['test_accuracy']}%")
    print(f"Macro Precision:  {test_results['macro_precision']}%")
    print(f"Macro Recall:     {test_results['macro_recall']}%")
    print(f"Macro F1-Score:   {test_results['macro_f1']}%")
    print("\nPer-Class Breakdown:")
    for cls_name, met in test_results["per_class"].items():
        print(f"  {cls_name:24s} | Samples: {met['test_samples']:2d} | Prec: {met['precision']:5.1f}% | Rec: {met['recall']:5.1f}% | F1: {met['f1_score']:5.1f}%")

    final_metrics = {
        "dataset": "PlantVillage (Hughes & Salathé 2015, CC BY-SA 3.0)",
        "provenance": "Official Penn State Plant Health Repository (genuine photographs)",
        "synthetic_images": False,
        "validation_accuracy": round(best_acc, 2),
        "optimal_temperature": optimal_temperature,
        "test_evaluation": test_results,
        "classes": classes
    }

    # Save model weights and metadata
    weights_dir = os.path.dirname(Config.MODEL_PATH)
    os.makedirs(weights_dir, exist_ok=True)
    
    # Save model checkpoint
    torch.save({
        'model_state_dict': best_state_dict if best_state_dict is not None else model.state_dict(),
        'num_classes': len(classes),
        'classes': classes,
        'model_version': Config.MODEL_VERSION,
        'metrics': final_metrics
    }, Config.MODEL_PATH)
    print(f"\n[Artifact] Saved real-image model weights to: {Config.MODEL_PATH}")
    
    # Save class mapping
    class_map = {i: cls_name for i, cls_name in enumerate(classes)}
    with open(Config.CLASS_MAP_PATH, "w") as f:
        json.dump(class_map, f, indent=2)
    print(f"[Artifact] Saved class mapping to: {Config.CLASS_MAP_PATH}")
    
    # Save metrics JSON
    metrics_path = os.path.join(weights_dir, "model_metrics.json")
    with open(metrics_path, "w") as f:
        json.dump(final_metrics, f, indent=2)
    print(f"[Artifact] Saved verified metrics to: {metrics_path}")
    print(f"[Training Complete] Final Test Accuracy: {test_results['test_accuracy']}%\n")
    return True

if __name__ == "__main__":
    train_and_save_model()
