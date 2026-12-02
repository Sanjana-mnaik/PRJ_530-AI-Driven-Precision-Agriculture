# Database Architecture & Schema — KrishiAI

## Relational Database Engine
- **Database**: SQLite 3
- **File Location**: `database/krishiai.db` (Configurable via `DATABASE_PATH` env var)
- **Initialization**: Automatic and idempotent via `database/init_db.py`.

## Table Schema: `crop_analyses`

| Column Name | Data Type | Description |
|---|---|---|
| `id` | TEXT (UUID) | Primary key unique analysis identifier |
| `timestamp` | DATETIME | Record creation timestamp (Default: Current) |
| `crop_type` | TEXT | User submitted crop (Tomato, Potato, Corn) |
| `growth_stage` | TEXT | Phenological stage (Vegetative, Flowering, Fruiting) |
| `soil_type` | TEXT | Soil classification |
| `temperature` | REAL | Ambient temperature in °C |
| `rainfall` | REAL | Monthly rainfall in mm |
| `irrigation` | TEXT | Irrigation system type |
| `fertilizer` | TEXT | Nutrient management approach |
| `image_filename` | TEXT | Saved filename in `uploads/` directory |
| `original_filename` | TEXT | Original uploaded image filename |
| `predicted_class` | TEXT | PyTorch model raw prediction label |
| `confidence` | REAL | Model confidence percentage (0.0 to 100.0) |
| `disease_status` | TEXT | Formatted disease description |
| `health_category` | TEXT | "Healthy Crop" or "Disease Detected" |
| `top_predictions` | JSON | Top 3 class predictions with probabilities |
| `yield_impact_pct` | REAL | Estimated potential yield loss percentage |
| `yield_risk_level` | TEXT | Agronomic risk level (Low, Moderate, High, Severe) |
| `estimated_yield_loss_range` | TEXT | Range description string |
| `decision_support` | JSON | Structured recommendations |
| `model_version` | TEXT | Version string of inference model |

## Database Indexes
- `idx_crop_analyses_timestamp`: Index on `timestamp DESC` for fast history retrieval.
- `idx_crop_analyses_crop_type`: Index on `crop_type` for crop-specific querying.
