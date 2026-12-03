"""
Compare direct PyTorch prediction with Flask website prediction
"""

import os
import sys
import io
import json
from PIL import Image

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.app import create_app
from ai.inference.predictor import KrishiPredictor

def compare_direct_vs_website():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    predictor = KrishiPredictor()
    test_file = os.path.join(PROJECT_ROOT, "images", "tomato", "Healthy_101.jpg")

    # 1. Direct prediction
    direct_res = predictor.predict(test_file, crop_type="Tomato")

    # 2. Website prediction via /api/analyze
    # Set session user
    with client.session_transaction() as sess:
        sess["user_id"] = "test-user-id"
        sess["username"] = "test_user"
        sess["role"] = "farmer"

    with open(test_file, "rb") as f:
        img_bytes = f.read()

    data = {
        "image": (io.BytesIO(img_bytes), "Healthy_101.jpg"),
        "crop_type": "Tomato",
        "growth_stage": "Vegetative",
        "soil_type": "Loam",
        "temperature": "25",
        "rainfall": "100",
        "irrigation": "Drip",
        "fertilizer": "NPK"
    }

    resp = client.post("/api/analyze", data=data, content_type="multipart/form-data")
    assert resp.status_code == 200, f"Failed: {resp.data}"
    web_res = resp.get_json()["data"]["prediction"]

    print("=" * 80)
    print("COMPARISON: DIRECT PYTORCH vs FLASK WEBSITE PREDICTION")
    print("=" * 80)
    print(f"Direct class:  {direct_res['predicted_class']} ({direct_res['confidence']}%)")
    print(f"Website class: {web_res['predicted_class']} ({web_res['confidence']}%)")
    print(f"Direct top 3:  {[(p['class'], p['confidence']) for p in direct_res['top_predictions']]}")
    print(f"Website top 3: {[(p['class'], p['confidence']) for p in web_res['top_predictions']]}")
    assert direct_res["predicted_class"] == web_res["predicted_class"]
    assert direct_res["confidence"] == web_res["confidence"]
    print("\nMATCH: Direct prediction and website prediction are 100% IDENTICAL.")

if __name__ == "__main__":
    compare_direct_vs_website()
