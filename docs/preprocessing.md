# Image Preprocessing Pipeline — KrishiAI

## Pipeline Sequence

```
Uploaded Image File (JPG/PNG/WEBP)
       │
       ▼
1. Security & File Validation (Extension, Size <16MB, PIL Header Check)
       │
       ▼
2. Image Load & RGB Format Conversion (`PIL.Image.convert('RGB')`)
       │
       ▼
3. Spatial Resizing (`transforms.Resize((224, 224))`)
       │
       ▼
4. Tensor Conversion (`transforms.ToTensor()` -> Float32 [0.0, 1.0])
       │
       ▼
5. ImageNet Standardization (`transforms.Normalize`)
   - Mean: [0.485, 0.456, 0.406]
   - Std:  [0.229, 0.224, 0.225]
       │
       ▼
6. Batch Unsqueeze (`tensor.unsqueeze(0)` -> Shape: [1, 3, 224, 224])
```

## Technical Parameters
- **Input Dimensions**: $224 \times 224$ pixels
- **Color Format**: RGB 3-Channel Tensor
- **Normalization Formula**: 
  $$x_{\text{norm}} = \frac{x - \mu}{\sigma}$$
- **Module Implementation**: `ai/preprocessing/transforms.py`
