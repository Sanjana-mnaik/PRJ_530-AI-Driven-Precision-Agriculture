import pytest
import io
import os
from backend.app import create_app
from backend.app.config.config import Config
from backend.app.services.db_service import save_analysis_record, get_analysis_by_id, delete_analysis_record
from backend.app.services.blockchain_service import get_blockchain_service

@pytest.fixture
def test_client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_analyze_csrf_enforcement(test_client):
    """POST /api/analyze requires valid CSRF token when authenticated."""
    client = test_client

    # 1. Session with user_id but NO CSRF token submitted
    with client.session_transaction() as sess:
        sess["user_id"] = "farmer-sec-1"
        sess["username"] = "farmer_sec"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "valid-session-csrf-token"

    buf = io.BytesIO(b"fake-image-bytes")
    data_no_csrf = {
        "image": (buf, "leaf.jpg"),
        "crop_type": "Tomato"
    }
    res_no_csrf = client.post("/api/analyze", data=data_no_csrf)
    assert res_no_csrf.status_code == 403
    json_no_csrf = res_no_csrf.get_json()
    assert "CSRF" in json_no_csrf["error"]

    # 2. Submitted with INVALID CSRF token
    buf2 = io.BytesIO(b"fake-image-bytes")
    data_invalid_csrf = {
        "image": (buf2, "leaf.jpg"),
        "crop_type": "Tomato",
        "csrf_token": "tampered-attacker-token"
    }
    res_invalid = client.post("/api/analyze", data=data_invalid_csrf)
    assert res_invalid.status_code == 403
    json_invalid = res_invalid.get_json()
    assert "CSRF" in json_invalid["error"]

    # 3. Submitted with VALID header CSRF token -> passes CSRF check (fails later on image validation if bytes are dummy)
    buf3 = io.BytesIO(b"dummy")
    res_valid_header = client.post(
        "/api/analyze",
        data={"image": (buf3, "leaf.jpg"), "crop_type": "Tomato"},
        headers={"X-CSRFToken": "valid-session-csrf-token"}
    )
    # Status code is 400 (corrupt image), proving it successfully passed the 403 CSRF gate
    assert res_valid_header.status_code == 400
    assert "CSRF" not in res_valid_header.get_json().get("error", "")

def test_delete_analysis_csrf_and_ownership(test_client):
    """Analysis deletion requires valid CSRF and enforces strict ownership."""
    client = test_client

    # Create dummy analysis record owned by farmer-alice
    record_data = {
        "user_id": "farmer-alice",
        "crop_type": "Tomato",
        "growth_stage": "Vegetative Stage",
        "soil_type": "Loam Soil",
        "temperature": 25.0,
        "rainfall": 100.0,
        "irrigation": "Drip Irrigation",
        "fertilizer": "Balanced NPK",
        "image_filename": "test_del_leaf.jpg",
        "original_filename": "test_del_leaf.jpg",
        "predicted_class": "Tomato___healthy",
        "confidence": 0.98,
        "disease_status": "Healthy",
        "health_category": "Healthy",
        "yield_impact_pct": 5.0,
        "yield_risk_level": "Low",
        "estimated_yield_loss_range": "0 - 5%",
        "model_version": "1.0.0"
    }
    record_id = save_analysis_record(record_data)

    try:
        # 1. Owner attempts DELETE /api/analysis/<id> WITHOUT CSRF -> 403 CSRF rejected
        with client.session_transaction() as sess:
            sess["user_id"] = "farmer-alice"
            sess["username"] = "alice"
            sess["role"] = "farmer"
            sess["_csrf_token"] = "alice-csrf-token"

        res_del_no_csrf = client.delete(f"/api/analysis/{record_id}")
        assert res_del_no_csrf.status_code == 403
        assert "CSRF" in res_del_no_csrf.get_json()["error"]

        # Record must still exist
        assert get_analysis_by_id(record_id) is not None

        # 2. Non-owner (bob) attempts DELETE with valid CSRF -> 403 Ownership rejected
        with client.session_transaction() as sess:
            sess["user_id"] = "farmer-bob"
            sess["username"] = "bob"
            sess["role"] = "farmer"
            sess["_csrf_token"] = "bob-csrf-token"

        res_bob = client.delete(f"/api/analysis/{record_id}", headers={"X-CSRFToken": "bob-csrf-token"})
        assert res_bob.status_code == 403
        assert "Access Denied" in res_bob.get_json()["error"]

        # 3. Owner attempts POST /api/analysis/<id>/delete with valid CSRF -> 200 OK
        with client.session_transaction() as sess:
            sess["user_id"] = "farmer-alice"
            sess["username"] = "alice"
            sess["role"] = "farmer"
            sess["_csrf_token"] = "alice-csrf-token"

        res_owner = client.post(f"/api/analysis/{record_id}/delete", headers={"X-CSRFToken": "alice-csrf-token"})
        assert res_owner.status_code == 200
        assert res_owner.get_json()["success"] is True

        # Record successfully deleted
        assert get_analysis_by_id(record_id) is None
    finally:
        delete_analysis_record(record_id)

def test_blockchain_tamper_and_restore_csrf_and_rbac(test_client):
    """Blockchain tamper/restore require admin role AND valid CSRF token."""
    client = test_client

    # 1. Unauthenticated -> 401
    res_unauth = client.post("/api/blockchain/simulate_tamper")
    assert res_unauth.status_code == 401

    # 2. Authenticated as ordinary farmer -> 403 Role Denied
    with client.session_transaction() as sess:
        sess["user_id"] = "farmer-1"
        sess["username"] = "farmer1"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "farmer-csrf-token"

    res_farmer = client.post("/api/blockchain/simulate_tamper", headers={"X-CSRFToken": "farmer-csrf-token"})
    assert res_farmer.status_code == 403
    assert b"Access Denied" in res_farmer.data

    # 3. Authenticated as admin WITHOUT CSRF -> 403 CSRF rejected
    with client.session_transaction() as sess:
        sess["user_id"] = "admin-1"
        sess["username"] = "admin1"
        sess["role"] = "admin"
        sess["_csrf_token"] = "admin-csrf-token"

    res_admin_no_csrf = client.post("/api/blockchain/simulate_tamper")
    assert res_admin_no_csrf.status_code == 403
    assert "CSRF" in res_admin_no_csrf.get_json()["error"]

    res_admin_restore_no_csrf = client.post("/api/blockchain/restore")
    assert res_admin_restore_no_csrf.status_code == 403
    assert "CSRF" in res_admin_restore_no_csrf.get_json()["error"]

    # 4. Authenticated as admin WITH valid CSRF -> 200 OK
    res_admin_tamper_ok = client.post("/api/blockchain/simulate_tamper", headers={"X-CSRFToken": "admin-csrf-token"})
    assert res_admin_tamper_ok.status_code == 200
    assert res_admin_tamper_ok.get_json()["success"] is True

    res_admin_restore_ok = client.post("/api/blockchain/restore", headers={"X-CSRFToken": "admin-csrf-token"})
    assert res_admin_restore_ok.status_code == 200
    assert res_admin_restore_ok.get_json()["success"] is True

def test_logout_method_and_csrf_protection(test_client):
    """GET /logout is rejected (405). POST /logout requires CSRF."""
    client = test_client

    with client.session_transaction() as sess:
        sess["user_id"] = "logout-user-1"
        sess["username"] = "logout_user"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "logout-csrf-token"

    # 1. GET /logout must return 405 Method Not Allowed
    res_get = client.get("/logout")
    assert res_get.status_code == 405

    # 2. POST /logout without CSRF -> 403 CSRF rejected
    res_post_no_csrf = client.post("/logout")
    assert res_post_no_csrf.status_code == 403
    assert b"CSRF token missing or invalid" in res_post_no_csrf.data

    # Session remains active
    with client.session_transaction() as sess:
        assert sess.get("user_id") == "logout-user-1"

    # 3. POST /logout with valid CSRF -> 302 Redirect to index and clears session
    res_post_valid = client.post("/logout", data={"csrf_token": "logout-csrf-token"}, follow_redirects=False)
    assert res_post_valid.status_code == 302
    assert res_post_valid.headers["Location"] in ["/", "/login", "http://localhost/"]

    with client.session_transaction() as sess:
        assert "user_id" not in sess

def test_uploads_access_control(test_client):
    """Uploaded image files are restricted to owning farmer and admins."""
    client = test_client

    filename = "test_private_leaf_sec.jpg"
    full_path = os.path.join(Config.UPLOAD_FOLDER, filename)
    with open(full_path, "wb") as f:
        f.write(b"SAMPLE_PRIVATE_IMAGE_BYTES")

    record_data = {
        "user_id": "farmer-alice",
        "crop_type": "Potato",
        "growth_stage": "Vegetative Stage",
        "soil_type": "Loam Soil",
        "temperature": 22.0,
        "rainfall": 90.0,
        "irrigation": "Rainfed",
        "fertilizer": "High Nitrogen",
        "image_filename": filename,
        "original_filename": filename,
        "predicted_class": "Potato___healthy",
        "confidence": 0.95,
        "disease_status": "Healthy",
        "health_category": "Healthy",
        "yield_impact_pct": 0.0,
        "yield_risk_level": "Low",
        "estimated_yield_loss_range": "0 - 0%",
        "model_version": "1.0.0"
    }
    record_id = save_analysis_record(record_data)

    try:
        # 1. Unauthenticated visitor -> 302 redirect to /login
        res_unauth = client.get(f"/uploads/{filename}", follow_redirects=False)
        assert res_unauth.status_code == 302
        assert "/login" in res_unauth.headers["Location"]

        # 2. Unauthorized farmer (bob) -> 403 Access Denied
        with client.session_transaction() as sess:
            sess["user_id"] = "farmer-bob"
            sess["username"] = "bob"
            sess["role"] = "farmer"

        res_bob = client.get(f"/uploads/{filename}")
        assert res_bob.status_code == 403
        assert b"Access Denied" in res_bob.data

        # 3. Owning farmer (alice) -> 200 OK
        with client.session_transaction() as sess:
            sess["user_id"] = "farmer-alice"
            sess["username"] = "alice"
            sess["role"] = "farmer"

        res_alice = client.get(f"/uploads/{filename}")
        assert res_alice.status_code == 200
        assert res_alice.data == b"SAMPLE_PRIVATE_IMAGE_BYTES"

        # 4. Admin user -> 200 OK
        with client.session_transaction() as sess:
            sess["user_id"] = "admin-user"
            sess["username"] = "admin"
            sess["role"] = "admin"

        res_admin = client.get(f"/uploads/{filename}")
        assert res_admin.status_code == 200
        assert res_admin.data == b"SAMPLE_PRIVATE_IMAGE_BYTES"
    finally:
        delete_analysis_record(record_id)
        if 'res_alice' in locals() and hasattr(res_alice, 'close'):
            res_alice.close()
        if 'res_admin' in locals() and hasattr(res_admin, 'close'):
            res_admin.close()
        try:
            if os.path.exists(full_path):
                os.remove(full_path)
        except Exception:
            pass

def test_blockchain_public_sanitization(test_client):
    """Public blockchain responses mask user_id for non-admin requests."""
    client = test_client

    # Add a block to the chain with a specific user_id
    bc_service = get_blockchain_service()
    block = bc_service.mine_block(
        data={
            "analysis_id": "analysis-sanitized-999",
            "user_id": "farmer-super-private-id",
            "crop_type": "Tomato",
            "predicted_class": "Tomato___healthy"
        }
    )

    # 1. Unauthenticated GET /api/blockchain/blocks -> user_id is masked
    res_anon = client.get("/api/blockchain/blocks")
    assert res_anon.status_code == 200
    blocks_anon = res_anon.get_json()["blocks"]
    target_block_anon = next((b for b in blocks_anon if b["block_index"] == block["block_index"]), None)
    assert target_block_anon is not None
    assert target_block_anon["data"]["user_id"] != "farmer-super-private-id"
    assert "..." in target_block_anon["data"]["user_id"] or target_block_anon["data"]["user_id"].startswith("u-")

    # 2. Farmer GET /api/blockchain/blocks -> user_id is masked
    with client.session_transaction() as sess:
        sess["user_id"] = "farmer-charlie"
        sess["username"] = "charlie"
        sess["role"] = "farmer"

    res_farmer = client.get("/api/blockchain/blocks")
    assert res_farmer.status_code == 200
    blocks_farmer = res_farmer.get_json()["blocks"]
    target_block_farmer = next((b for b in blocks_farmer if b["block_index"] == block["block_index"]), None)
    assert target_block_farmer["data"]["user_id"] != "farmer-super-private-id"

    # 3. Admin GET /api/blockchain/blocks -> user_id is unmasked
    with client.session_transaction() as sess:
        sess["user_id"] = "admin-auditor"
        sess["username"] = "auditor"
        sess["role"] = "admin"

    res_admin = client.get("/api/blockchain/blocks")
    assert res_admin.status_code == 200
    blocks_admin = res_admin.get_json()["blocks"]
    target_block_admin = next((b for b in blocks_admin if b["block_index"] == block["block_index"]), None)
    assert target_block_admin["data"]["user_id"] == "farmer-super-private-id"
