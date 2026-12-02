import pytest
import os
import sqlite3
from database.init_db import init_database, check_db_health
from backend.app.services.db_service import save_analysis_record, get_analysis_by_id, get_all_analyses

def test_database_idempotent_init(tmp_path):
    db_file = os.path.join(tmp_path, "test_krishi.db")
    
    # First init
    assert init_database(db_file) is True
    healthy, msg = check_db_health(db_file)
    assert healthy is True

    # Second init (must not wipe or fail)
    assert init_database(db_file) is True
    healthy2, _ = check_db_health(db_file)
    assert healthy2 is True

def test_insert_and_retrieve_analysis(tmp_path):
    db_file = os.path.join(tmp_path, "test_krishi.db")
    init_database(db_file)

    payload = {
        "crop_type": "Tomato",
        "growth_stage": "Flowering",
        "soil_type": "Loam",
        "temperature": 25.5,
        "rainfall": 120.0,
        "irrigation": "Drip",
        "fertilizer": "NPK",
        "image_filename": "test_img.jpg",
        "original_filename": "leaf.jpg",
        "predicted_class": "Tomato___healthy",
        "confidence": 96.5,
        "disease_status": "Healthy",
        "health_category": "Healthy Crop",
        "top_predictions": [{"class": "Tomato___healthy", "confidence": 96.5}],
        "yield_impact_pct": 2.5,
        "yield_risk_level": "Minimal Risk",
        "estimated_yield_loss_range": "0% - 5%",
        "decision_support": {"notice": "All good"},
        "model_version": "v1.0-test"
    }

    record_id = save_analysis_record(payload, db_path=db_file)
    assert record_id is not None

    retrieved = get_analysis_by_id(record_id, db_path=db_file)
    assert retrieved is not None
    assert retrieved["crop_type"] == "Tomato"
    assert retrieved["confidence"] == 96.5
    assert retrieved["top_predictions"][0]["class"] == "Tomato___healthy"

    all_records = get_all_analyses(db_path=db_file)
    assert len(all_records) == 1
    assert all_records[0]["id"] == record_id
