import pytest
import io
import os
import glob
from PIL import Image
from backend.app import create_app
from ai.training.train import train_and_save_model
from backend.app.config.config import Config
from backend.app.services.db_service import get_analysis_by_id
from backend.app.services.auth_service import get_auth_service

@pytest.fixture(scope="session")
def ensure_model_ready():
    if not os.path.exists(Config.MODEL_PATH) or not os.path.exists(Config.CLASS_MAP_PATH):
        train_and_save_model(epochs=1, batch_size=8)

@pytest.fixture
def app_client(tmp_path, ensure_model_ready):
    db_path = os.path.join(tmp_path, "e2e_krishi.db")
    upload_path = os.path.join(tmp_path, "uploads")
    
    os.environ["DATABASE_PATH"] = db_path
    os.environ["UPLOAD_FOLDER"] = upload_path

    app = create_app()
    app.config["TESTING"] = True
    app.config["DATABASE_PATH"] = db_path
    app.config["UPLOAD_FOLDER"] = upload_path

    with app.test_client() as client:
        yield client

def test_full_end_to_end_analysis_workflow_and_ownership(app_client):
    """
    Primary Acceptance Test:
    Farmer 1 Login -> Upload Image -> Preprocessing -> AI Inference -> Yield Analysis -> 
    Decision Support -> Database -> Blockchain Ledger -> History Retrieval -> Web Rendering ->
    Cross-user Access Rejection -> Unauthorized Deletion Rejection -> Authorized Deletion
    """
    # 0. Set authenticated session for Farmer 1
    with app_client.session_transaction() as sess:
        sess["user_id"] = "farmer-user-101"
        sess["username"] = "farmer_alice"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "e2e-test-csrf-token"

    # 1. Create test sample leaf photograph
    buf = io.BytesIO()
    img = Image.new("RGB", (224, 224), color=(34, 139, 34))
    img.save(buf, format="JPEG")
    buf.seek(0)

    data = {
        "image": (buf, "test_tomato_leaf.jpg"),
        "crop_type": "Tomato",
        "growth_stage": "Flowering Stage",
        "soil_type": "Loam Soil",
        "temperature": "28.5",
        "rainfall": "140",
        "irrigation": "Drip Irrigation",
        "fertilizer": "Balanced NPK (19-19-19)",
        "csrf_token": "e2e-test-csrf-token"
    }

    # 2. Post request to /api/analyze as Farmer 1
    response = app_client.post("/api/analyze", data=data, content_type="multipart/form-data")
    assert response.status_code == 200

    json_res = response.get_json()
    assert json_res["success"] is True
    assert "analysis_id" in json_res
    
    analysis_id = json_res["analysis_id"]
    res_data = json_res["data"]

    # 3. Assert PyTorch prediction payload
    assert "prediction" in res_data
    assert "predicted_class" in res_data["prediction"]
    assert "confidence" in res_data["prediction"]
    assert res_data["prediction"]["confidence"] > 0.0

    # 4. Assert yield analysis payload
    assert "yield_analysis" in res_data
    assert "yield_impact_pct" in res_data["yield_analysis"]
    assert "yield_risk_level" in res_data["yield_analysis"]

    # 5. Assert decision support payload
    assert "decision_support" in res_data
    assert "immediate_actions" in res_data["decision_support"]

    # 6. Assert blockchain block linkage
    assert "blockchain" in res_data
    assert res_data["blockchain"]["block_index"] is not None

    # 7. Verify record is retrieved via API /api/history for Farmer 1
    hist_res = app_client.get("/api/history")
    assert hist_res.status_code == 200
    hist_data = hist_res.get_json()
    assert hist_data["count"] >= 1
    assert hist_data["records"][0]["id"] == analysis_id

    # 8. Verify detail API endpoint /api/analysis/<id> for Farmer 1
    detail_res = app_client.get(f"/api/analysis/{analysis_id}")
    assert detail_res.status_code == 200
    detail_data = detail_res.get_json()
    assert detail_data["record"]["id"] == analysis_id

    # 9. Verify HTML results view renders successfully for Farmer 1
    view_res = app_client.get(f"/results/{analysis_id}")
    assert view_res.status_code == 200
    assert b"Crop Health &amp; Yield Analysis" in view_res.data or b"Crop Health & Yield Analysis" in view_res.data
    assert b"AVI Formula &amp; Mathematical Calculation Breakdown" in view_res.data or b"AVI Formula" in view_res.data
    assert b"Vulnerability Index (AVI)" in view_res.data

    # --- CROSS-USER SECURITY & AUTHORIZATION TESTS ---
    # 10. Switch session to Farmer 2 (different user)
    with app_client.session_transaction() as sess:
        sess["user_id"] = "farmer-user-202"
        sess["username"] = "farmer_bob"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "bob-csrf-token"

    # Farmer 2 must NOT see Farmer 1's records in history
    bob_hist_res = app_client.get("/api/history")
    assert bob_hist_res.status_code == 200
    bob_hist = bob_hist_res.get_json()
    assert bob_hist["count"] == 0

    # Farmer 2 cannot view Farmer 1's result page (403 Forbidden)
    bob_view_res = app_client.get(f"/results/{analysis_id}")
    assert bob_view_res.status_code == 403
    assert b"Access Denied" in bob_view_res.data

    # Farmer 2 cannot query Farmer 1's analysis detail via API (403 Forbidden)
    bob_detail_res = app_client.get(f"/api/analysis/{analysis_id}")
    assert bob_detail_res.status_code == 403

    # Farmer 2 cannot delete Farmer 1's record (403 Forbidden)
    bob_del_res = app_client.delete(f"/api/analysis/{analysis_id}", headers={"X-CSRFToken": "bob-csrf-token"})
    assert bob_del_res.status_code == 403
    bob_del_json = bob_del_res.get_json()
    assert bob_del_json["success"] is False

    # Check that UNAUTHORIZED_DELETE_ATTEMPT was logged in audit_logs
    audit_logs = get_auth_service().get_audit_logs(limit=10)
    unauth_logs = [l for l in audit_logs if l["event_type"] == "UNAUTHORIZED_DELETE_ATTEMPT"]
    assert len(unauth_logs) >= 1

    # Record must still exist in database
    rec_check = get_analysis_by_id(analysis_id)
    assert rec_check is not None

    # --- AUTHORIZED DELETION TEST ---
    # 11. Switch session back to Owner (Farmer 1)
    with app_client.session_transaction() as sess:
        sess["user_id"] = "farmer-user-101"
        sess["username"] = "farmer_alice"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "alice-csrf-token"

    # Farmer 1 deletes their own record
    del_res = app_client.delete(f"/api/analysis/{analysis_id}", headers={"X-CSRFToken": "alice-csrf-token"})
    assert del_res.status_code == 200
    del_json = del_res.get_json()
    assert del_json["success"] is True

    # Record must now be deleted from database
    rec_after = get_analysis_by_id(analysis_id)
    assert rec_after is None

    # Audit log must have RECORD_DELETE
    audit_logs_after = get_auth_service().get_audit_logs(limit=10)
    delete_logs = [l for l in audit_logs_after if l["event_type"] == "RECORD_DELETE"]
    assert len(delete_logs) >= 1

def test_camera_capture_workflow(app_client):
    """
    Verifies that real-time camera-captured image files (camera_leaf_capture.jpg)
    are successfully processed through the full AI and persistence pipeline.
    """
    with app_client.session_transaction() as sess:
        sess["user_id"] = "farmer-user-camera"
        sess["username"] = "farmer_camera"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "e2e-test-csrf-token"

    # Use real leaf photo for genuine pathology verification
    potato_files = glob.glob(os.path.join(Config.PROJECT_ROOT, "ai", "dataset", "data", "test", "Potato___healthy", "*.jpg"))
    if potato_files:
        with open(potato_files[0], "rb") as f:
            buf = io.BytesIO(f.read())
    else:
        buf = io.BytesIO()
        img = Image.new("RGB", (320, 240), color=(45, 120, 50))
        img.save(buf, format="JPEG")
        buf.seek(0)

    data = {
        "image": (buf, "camera_leaf_capture.jpg"),
        "crop_type": "Potato",
        "growth_stage": "Vegetative Stage",
        "soil_type": "Loam Soil",
        "temperature": "22.0",
        "rainfall": "90",
        "irrigation": "Sprinkler System",
        "fertilizer": "Balanced NPK (19-19-19)",
        "csrf_token": "e2e-test-csrf-token"
    }

    response = app_client.post("/api/analyze", data=data, content_type="multipart/form-data")
    assert response.status_code == 200
    res_json = response.get_json()
    assert res_json["success"] is True
    assert "analysis_id" in res_json
    assert res_json["data"]["prediction"]["predicted_class"].startswith("Potato")

def test_crop_conflict_workflow(app_client):
    """
    Verifies that when a farmer selects 'Corn' for a real Tomato leaf photograph,
    the system correctly flags the crop conflict in the API response and advisory.
    """
    with app_client.session_transaction() as sess:
        sess["user_id"] = "farmer-user-conflict"
        sess["username"] = "farmer_conflict"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "e2e-test-csrf-token"

    tomato_files = glob.glob(os.path.join(Config.PROJECT_ROOT, "ai", "dataset", "data", "test", "Tomato___healthy", "*.jpg"))
    assert len(tomato_files) > 0

    with open(tomato_files[0], "rb") as f:
        buf = io.BytesIO(f.read())

    data = {
        "image": (buf, "tomato_selected_as_corn.jpg"),
        "crop_type": "Corn",
        "growth_stage": "Vegetative Stage",
        "temperature": "25.0",
        "rainfall": "100",
        "csrf_token": "e2e-test-csrf-token"
    }

    response = app_client.post("/api/analyze", data=data, content_type="multipart/form-data")
    assert response.status_code == 200
    res_json = response.get_json()
    assert res_json["success"] is True

    pred = res_json["data"]["prediction"]
    assert pred["detected_crop"] == "Tomato"
    assert pred["crop_conflict"] is True
    assert "Corn" in pred["conflict_warning"]
    assert "Tomato" in pred["conflict_warning"]

    # Verify decision support suppressed chemicals for mismatched crop
    dec = res_json["data"]["decision_support"]
    assert dec["crop_conflict"] is True
    assert "SUPPRESSED" in dec["chemical_guidance"]["advisory_threshold"]
    assert "Withheld" in dec["chemical_guidance"]["active_ingredients_reference"]
    assert "withheld" in dec["biological_options"][0].lower()

    # Verify candidate diagnosis within selected crop
    assert dec["selected_crop_candidate"] is not None
    assert dec["selected_crop_candidate"]["crop"] == "Corn"
    assert "Corn" in dec["selected_crop_candidate"]["class"]
    actions_str = " ".join(dec["immediate_actions"])
    assert "CROP MISMATCH SAFETY HOLD" in actions_str
    assert "Candidate diagnosis within selected crop 'Corn'" in actions_str


def test_invalid_image_upload_rejected(app_client):
    """
    Verifies that non-image or corrupted files submitted to /api/analyze
    are safely rejected with a 400 Bad Request and descriptive error message.
    """
    with app_client.session_transaction() as sess:
        sess["user_id"] = "farmer-user-test"
        sess["username"] = "farmer_test"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "e2e-test-csrf-token"

    corrupted_buf = io.BytesIO(b"NOT_A_REAL_IMAGE_DATA_CORRUPT")
    data = {
        "image": (corrupted_buf, "corrupt.jpg"),
        "crop_type": "Tomato",
        "csrf_token": "e2e-test-csrf-token"
    }

    response = app_client.post("/api/analyze", data=data, content_type="multipart/form-data")
    assert response.status_code == 400
    res_json = response.get_json()
    assert res_json["success"] is False
    assert "error" in res_json
