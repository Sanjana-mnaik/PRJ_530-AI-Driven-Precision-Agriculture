# AI & Machine Learning Model — KrishiAI

## Neural Network Architecture
The core crop disease classifier uses **MobileNetV2** transfer learning:
- **Pretrained Backbone**: Pretrained on ImageNet for feature extraction.
- **Custom Classifier Head**:
  - Dropout layer ($p=0.2$)
  - Dense linear layer ($1280 \to 128$ units)
  - ReLU activation
  - Dropout layer ($p=0.2$)
  - Dense output layer ($128 \to 8$ class logits)

## Training Configuration & Metrics
- **Loss Function**: Cross-Entropy Loss (`nn.CrossEntropyLoss`)
- **Optimizer**: Adam Optimizer (`lr = 0.001`)
- **Training Epochs**: 5 Epochs
- **Validation Accuracy**: $55.00\%$
- **Model Artifacts Saved**:
  - Model Checkpoint: `ai/models/weights/krishi_model.pth`
  - Class Mapping: `ai/models/weights/class_mapping.json`

## Inference Mechanism
- The `KrishiPredictor` class loads weights into `eval()` mode.
- Computes Softmax probabilities over target classes:
  $$P(y = i | x) = \frac{e^{z_i}}{\sum_{j=1}^{K} e^{z_j}}$$
- Returns top-ranked predicted class, percentage confidence, and top-3 prediction breakdown.
