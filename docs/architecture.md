# System Architecture — KrishiAI

## Modular Layer Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      Presentation Layer                         │
│   Web UI (HTML5, Jinja2, CSS3, JavaScript Fetch API, Cards)     │
└────────────────────────────────┬────────────────────────────────┘
                                 │ HTTP Request / Response
┌────────────────────────────────▼────────────────────────────────┐
│                      Application Backend                        │
│   Flask 3.0 Web Application Factory & Blueprint Routing         │
│   - Main Routes (/, /analysis, /history, /results/<id>)         │
│   - API Routes (/health, /api/analyze, /api/history)           │
└──────────────┬──────────────────────────────────┬───────────────┘
               │                                  │
┌──────────────▼─────────────┐      ┌─────────────▼───────────────┐
│     AI Computer Vision     │      │   Yield & Decision Engine   │
│ - Image Preprocessing      │      │ - Multi-factor Risk Model   │
│ - PyTorch MobileNetV2      │      │ - Yield Loss Range Calc     │
│ - Softmax & Top-3 Prob     │      │ - Agronomic Action Rules    │
└──────────────┬─────────────┘      └─────────────┬───────────────┘
               │                                  │
┌──────────────▼──────────────────────────────────▼───────────────┐
│                      Data Persistence Layer                     │
│   SQLite Relational Database (database/krishiai.db)             │
│   - Table: crop_analyses (ID, Image, AI Result, Yield, Action)  │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Pipeline
1. User uploads a crop leaf image and submits field parameters (Crop Type, Growth Stage, Soil, Temp, Moisture, Irrigation, Fertilizer) on `/analysis`.
2. `POST /api/analyze` receives multipart data.
3. `image_service` validates file extension, file size (max 16MB), and PIL image integrity.
4. `transforms.preprocess_image_file` resizes image to 224x224, converts to RGB tensor, and normalizes using ImageNet mean/std.
5. `KrishiPredictor` runs forward pass through fine-tuned `MobileNetV2` PyTorch model and computes softmax class probabilities.
6. `calculate_yield_analysis` blends AI disease output with phenological stage and environmental stress parameters to calculate defensible yield loss %.
7. `generate_decision_support` builds structured immediate actions, cultural practices, and nutrient management recommendations.
8. `save_analysis_record` writes complete analysis record to SQLite `crop_analyses` table.
9. Backend returns JSON response; UI redirects to `/results/<id>` for display.
