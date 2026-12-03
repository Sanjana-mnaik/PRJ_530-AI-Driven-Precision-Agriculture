import torch
import torch.nn as nn
from torchvision import models

class KrishiCropNet(nn.Module):
    """
    Lightweight Transfer Learning Classifier using MobileNetV2 architecture.
    Fine-tuned for multi-crop plant health and disease identification.
    """
    def __init__(self, num_classes=8, pretrained=True):
        super(KrishiCropNet, self).__init__()
        weights = models.MobileNet_V2_Weights.DEFAULT if pretrained else None
        self.backbone = models.mobilenet_v2(weights=weights)
        
        # Replace classifier head for target crop disease classes
        in_features = self.backbone.classifier[1].in_features
        self.backbone.classifier = nn.Sequential(
            nn.Dropout(p=0.2),
            nn.Linear(in_features, 128),
            nn.ReLU(inplace=True),
            nn.Dropout(p=0.2),
            nn.Linear(128, num_classes)
        )

    def forward(self, x):
        return self.backbone(x)

def build_model(num_classes=8, pretrained=True):
    return KrishiCropNet(num_classes=num_classes, pretrained=pretrained)
