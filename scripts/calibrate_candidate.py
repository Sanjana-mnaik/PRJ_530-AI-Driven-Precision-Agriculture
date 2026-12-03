"""
Calibrate temperature for candidate_model.pth
"""

import os
import sys
import torch
import torch.nn as nn
import torch.optim as optim

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.models.crop_net import build_model
from ai.dataset.loader import get_dataloaders
from ai.training.train import calibrate_temperature

def calibrate_candidate():
    device = torch.device("cpu")
    _, val_loader, classes, _ = get_dataloaders(batch_size=16)
    
    cand_path = os.path.join(PROJECT_ROOT, "ai", "models", "weights", "candidate_model.pth")
    checkpoint = torch.load(cand_path, map_location=device)
    model = build_model(num_classes=len(classes), pretrained=False)
    model.load_state_dict(checkpoint['model_state_dict'])
    model.to(device)

    opt_t = calibrate_temperature(model, val_loader, device)
    print(f"Candidate Optimal Temperature: {opt_t}")

if __name__ == "__main__":
    calibrate_candidate()
