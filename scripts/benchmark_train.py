"""
Benchmark training speed for 1 epoch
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

def benchmark():
    train_loader, val_loader, classes, _ = get_dataloaders(batch_size=32)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")
    model = build_model(num_classes=len(classes), pretrained=False).to(device)
    optimizer = optim.AdamW(model.parameters(), lr=1e-3)
    criterion = nn.CrossEntropyLoss()

    model.train()
    start = time.time()
    for i, (imgs, lbls) in enumerate(train_loader):
        imgs, lbls = imgs.to(device), lbls.to(device)
        optimizer.zero_grad()
        out = model(imgs)
        loss = criterion(out, lbls)
        loss.backward()
        optimizer.step()
        if i % 10 == 0:
            print(f"Batch {i}/{len(train_loader)} ({time.time() - start:.1f}s)")
    total = time.time() - start
    print(f"1 epoch completed in {total:.2f} seconds.")

if __name__ == "__main__":
    benchmark()
