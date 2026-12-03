"""
Inspect Model Classifier Biases and Feature Embeddings
"""

import os
import sys
import torch
import torch.nn as nn

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai.inference.predictor import KrishiPredictor

def inspect_weights():
    predictor = KrishiPredictor()
    model = predictor.model
    classes = predictor.classes

    # Final linear layer is backbone.classifier[4]
    final_linear = model.backbone.classifier[4]
    print(f"Final Linear Layer: {final_linear}")
    print("\nBiases per class:")
    for i, c in enumerate(classes):
        bias_val = final_linear.bias[i].item()
        weight_norm = final_linear.weight[i].norm().item()
        print(f"  [{i:2d}] {c:25s} | Bias: {bias_val:7.4f} | Weight Norm: {weight_norm:7.4f}")

if __name__ == "__main__":
    inspect_weights()
