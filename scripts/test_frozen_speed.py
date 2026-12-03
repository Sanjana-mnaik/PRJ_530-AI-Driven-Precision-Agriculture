"""
Test training time with frozen early backbone
"""

import os
import sys
import time
import torch
import torch.nn as nn
import torch.optim as optim

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.models.crop_net import build_model
from ai.dataset.loader import get_dataloaders

def test_frozen_speed():
    train_loader, val_loader, classes, _ = get_dataloaders(batch_size=32)
    device = torch.device("cpu")
    model = build_model(num_classes=len(classes), pretrained=False).to(device)
    
    # Freeze backbone features up to layer 14
    for param in model.backbone.features[:14].parameters():
        param.requires_grad = False

    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total_params = sum(p.numel() for p in model.parameters())
    print(f"Trainable params: {trainable_params:,} / {total_params:,} ({trainable_params/total_params*100:.1f}%)")

    optimizer = optim.AdamW(filter(lambda p: p.requires_grad, model.parameters()), lr=1e-3)
    criterion = nn.CrossEntropyLoss()

    model.train()
    start = time.time()
    for i, (imgs, lbls) in enumerate(train_loader):
        optimizer.zero_grad()
        out = model(imgs)
        loss = criterion(out, lbls)
        loss.backward()
        optimizer.step()
        if i == 5:
            break
    elapsed = time.time() - start
    print(f"6 batches took {elapsed:.2f}s ({elapsed/6:.2f}s/batch)")

if __name__ == "__main__":
    test_frozen_speed()
