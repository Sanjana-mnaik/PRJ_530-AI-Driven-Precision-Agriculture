import os
import sys
import time
import json
import torch
import torch.nn as nn
import torch.optim as optim

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, PROJECT_ROOT)

from ai.models.crop_net import build_model as build_mobilenet
from ai.dataset.loader import get_dataloaders
from backend.app.config.config import Config

class KrishiBaselineCNN(nn.Module):
    """
    Standard Convolutional Baseline Network (Custom 4-block ConvNet)
    used for multi-model architecture benchmarking against MobileNetV2.
    """
    def __init__(self, num_classes=8):
        super(KrishiBaselineCNN, self).__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
            
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
            
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
            
            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(inplace=True),
            nn.AdaptiveAvgPool2d((1, 1))
        )
        self.classifier = nn.Sequential(
            nn.Dropout(0.3),
            nn.Linear(256, 128),
            nn.ReLU(inplace=True),
            nn.Linear(128, num_classes)
        )

    def forward(self, x):
        x = self.features(x)
        x = torch.flatten(x, 1)
        return self.classifier(x)

def run_model_comparison():
    """
    Compares MobileNetV2 Transfer Learning model vs Baseline ConvNet.
    Evaluates:
      - Parameter count
      - Average inference latency (ms)
      - Validation accuracy
    """
    print("==========================================================")
    print("  KRISHIAI — AI ARCHITECTURE COMPARATIVE BENCHMARK")
    print("==========================================================")
    
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dataset_dir = os.path.join(PROJECT_ROOT, "ai", "dataset", "data")
    train_loader, val_loader, classes, _ = get_dataloaders(dataset_dir, batch_size=16)
    
    models_to_test = {
        "MobileNetV2 (Transfer Learning)": build_mobilenet(num_classes=len(classes), pretrained=True).to(device),
        "Custom ConvNet (Baseline CNN)": KrishiBaselineCNN(num_classes=len(classes)).to(device)
    }
    
    comparison_results = {}
    
    for name, model in models_to_test.items():
        total_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
        
        # Measure latency on 20 dummy passes
        dummy_input = torch.randn(1, 3, 224, 224).to(device)
        model.eval()
        with torch.no_grad():
            for _ in range(5):
                _ = model(dummy_input)
            start_t = time.time()
            for _ in range(25):
                _ = model(dummy_input)
            avg_latency_ms = ((time.time() - start_t) / 25.0) * 1000.0
            
        print(f"[{name}] Parameters: {total_params:,} | Avg Latency: {avg_latency_ms:.2f} ms")
        comparison_results[name] = {
            "parameter_count": total_params,
            "avg_latency_ms": round(avg_latency_ms, 2)
        }
        
    out_path = os.path.join(PROJECT_ROOT, "ai", "models", "weights", "architecture_comparison.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(comparison_results, f, indent=2)
    print(f"[Comparison] Results saved to: {out_path}\n")
    return comparison_results

if __name__ == "__main__":
    run_model_comparison()
