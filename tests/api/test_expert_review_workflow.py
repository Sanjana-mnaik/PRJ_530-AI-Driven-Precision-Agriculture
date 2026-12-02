import pytest
import os
import json
import sqlite3
from backend.app import create_app
from database.init_db import init_database
from backend.app.services.db_service import save_analysis_record, get_analysis_by_id

@pytest.fixture
def review_env(tmp_path):
    """Sets up an isolated test database and Flask client."""
    db_file = os.path.join(tmp_path, "test_expert_review.db")
    upload_dir = os.path.join(tmp_path, "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    
    init_database(db_file)
    old_env = os.environ.get("DATABASE_PATH")
    os.environ["DATABASE_PATH"] = db_file
    
    app = create_app()
    app.config["TESTING"] = True
    app.config["DATABASE_PATH"] = db_file
    app.config["UPLOAD_FOLDER"] = upload_dir

    # Create a test crop analysis record
    record_payload = {
        "user_id": "farmer-alice-uuid",
        "crop_type": "Tomato",
        "growth_stage": "Flowering",
        "soil_type": "Loam",
        "temperature": 28.0,
        "rainfall": 120.0,
        "irrigation": "Drip",
        "fertilizer": "NPK 19-19-19",
        "image_filename": "test_tomato_leaf.jpg",
        "original_filename": "tomato_leaf.jpg",
        "predicted_class": "Tomato___Early_blight",
        "confidence": 92.5,
        "disease_status": "Tomato - Early blight",
        "health_category": "Disease Detected",
        "top_predictions": [{"class": "Tomato___Early_blight", "confidence": 92.5}],
        "yield_impact_pct": 28.0,
        "yield_risk_level": "Moderate Risk",
        "estimated_yield_loss_range": "20% - 35%",
        "decision_support": {"summary": "Early blight detected."},
        "model_version": "v1.0",
        "blockchain_block_index": 1,
        "blockchain_hash": "00aabbcc" + "0" * 56
    }
    analysis_id = save_analysis_record(record_payload, db_path=db_file)

    try:
        with app.test_client() as client:
            yield {
                "client": client,
                "analysis_id": analysis_id,
                "db_file": db_file,
                "app": app
            }
    finally:
        import backend.app.services.blockchain_service as bcs
        bcs._blockchain_instance = None
        if old_env is not None:
            os.environ["DATABASE_PATH"] = old_env
        else:
            os.environ.pop("DATABASE_PATH", None)

# 1. Agronomist can submit a review
def test_agronomist_can_submit_review(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    res = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": "Confirmed Early blight pathology. Recommend copper oxychloride spray (2g/L) at 7-day intervals."},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert "successfully recorded" in data["message"]
    assert data["review"]["expert_reviewed_by"] == "dr_ramesh"
    assert "copper oxychloride" in data["review"]["expert_notes"]

# 2. Expert notes persist in SQLite
def test_expert_notes_persist_in_sqlite(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]
    db_file = review_env["db_file"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    notes = "Field observation: Foliar lesions exhibit concentric target-spot rings. Prune lower diseased foliage."
    client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": notes},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )

    # Query SQLite directly
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT expert_notes, expert_reviewed_by, reviewed_at FROM crop_analyses WHERE id = ?", (analysis_id,)).fetchone()
    conn.close()

    assert row is not None
    assert row["expert_notes"] == notes

# 3. Reviewer username is saved from the authenticated session
def test_reviewer_username_saved_from_session(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]
    db_file = review_env["db_file"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-2"
        sess["username"] = "specialist_anita"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    # Attempt to spoof a different reviewer username in the payload
    client.post(
        f"/api/analysis/{analysis_id}/review",
        json={
            "expert_notes": "Advisory verified.",
            "reviewer_username": "fake_spoofed_admin"
        },
        headers={"X-CSRFToken": "agro-csrf-token"}
    )

    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT expert_reviewed_by FROM crop_analyses WHERE id = ?", (analysis_id,)).fetchone()
    conn.close()

    # Must match the session username, NOT the client payload
    assert row["expert_reviewed_by"] == "specialist_anita"
    assert row["expert_reviewed_by"] != "fake_spoofed_admin"

# 4. Review timestamp is recorded
def test_review_timestamp_recorded(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]
    db_file = review_env["db_file"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    res = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": "Timely treatment required."},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )
    assert res.status_code == 200
    review_data = res.get_json()["review"]
    assert review_data["reviewed_at"] is not None

    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT reviewed_at FROM crop_analyses WHERE id = ?", (analysis_id,)).fetchone()
    conn.close()

    assert row["reviewed_at"] is not None
    assert len(row["reviewed_at"]) >= 19  # YYYY-MM-DD HH:MM:SS

# 5. Existing review is displayed when the analysis is reopened
def test_existing_review_displayed_when_reopened(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]

    # Agronomist submits review
    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    test_notes = "Verified pathology: Early blight. Fungicide protocol approved."
    client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": test_notes},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )

    # 1. Agronomist reopens results page
    res_agro = client.get(f"/results/{analysis_id}")
    assert res_agro.status_code == 200
    assert b"Agronomist Expert Review" in res_agro.data
    assert test_notes.encode() in res_agro.data
    assert b"dr_ramesh" in res_agro.data

    # 2. Owning farmer reopens results page (read-only view)
    with client.session_transaction() as sess:
        sess["user_id"] = "farmer-alice-uuid"
        sess["username"] = "alice"
        sess["role"] = "farmer"

    res_farmer = client.get(f"/results/{analysis_id}")
    assert res_farmer.status_code == 200
    assert b"Verified Agronomist Review" in res_farmer.data
    assert test_notes.encode() in res_farmer.data
    assert b"dr_ramesh" in res_farmer.data
    # Farmer must NOT see the editable review form
    assert b"submitExpertReview" not in res_farmer.data

    # 3. GET /api/analysis/<id> also contains the saved review
    res_api = client.get(f"/api/analysis/{analysis_id}")
    assert res_api.status_code == 200
    rec = res_api.get_json()["record"]
    assert rec["expert_notes"] == test_notes
    assert rec["expert_reviewed_by"] == "dr_ramesh"

# 6. Agronomist can update a review
def test_agronomist_can_update_review(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]
    db_file = review_env["db_file"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    # Initial review
    client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": "Initial note."},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )

    # Updated review
    updated_notes = "Updated note: Calibrated dosage to 1.5g/L due to low humidity."
    res_update = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": updated_notes},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )
    assert res_update.status_code == 200
    assert res_update.get_json()["success"] is True

    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT expert_notes FROM crop_analyses WHERE id = ?", (analysis_id,)).fetchone()
    conn.close()

    assert row["expert_notes"] == updated_notes

# 7. Farmer review submission is rejected
def test_farmer_review_submission_rejected(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]

    with client.session_transaction() as sess:
        sess["user_id"] = "farmer-bob-uuid"
        sess["username"] = "bob"
        sess["role"] = "farmer"
        sess["_csrf_token"] = "farmer-csrf-token"

    res = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": "Unauthorized farmer comment."},
        headers={"X-CSRFToken": "farmer-csrf-token"}
    )
    assert res.status_code == 403
    data = res.get_json()
    assert data["success"] is False
    assert "Access Denied" in data["error"]

# 8. Unauthenticated review submission is rejected
def test_unauthenticated_review_submission_rejected(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]

    res = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": "Unauthenticated comment."},
        headers={"X-CSRFToken": "some-token"}
    )
    assert res.status_code == 401
    data = res.get_json()
    assert data["success"] is False
    assert "Authentication required" in data["error"]

# 9. Missing CSRF token is rejected
def test_missing_csrf_token_rejected(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "valid-secret-token"

    # POST without CSRF header or form token
    res = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": "Valid notes but missing CSRF."}
    )
    assert res.status_code == 403
    data = res.get_json()
    assert data["success"] is False
    assert "CSRF" in data["error"]

# 10. Invalid analysis ID is handled correctly
def test_invalid_analysis_id_handled(review_env):
    client = review_env["client"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    res = client.post(
        "/api/analysis/nonexistent-analysis-uuid-99999/review",
        json={"expert_notes": "Review for missing analysis."},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )
    assert res.status_code == 404
    data = res.get_json()
    assert data["success"] is False
    assert "not found" in data["error"]

# 11. Empty notes are rejected
def test_empty_notes_rejected(review_env):
    client = review_env["client"]
    analysis_id = review_env["analysis_id"]

    with client.session_transaction() as sess:
        sess["user_id"] = "agronomist-uuid-1"
        sess["username"] = "dr_ramesh"
        sess["role"] = "agronomist"
        sess["_csrf_token"] = "agro-csrf-token"

    # Whitespace only
    res_ws = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": "    \n\t   "},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )
    assert res_ws.status_code == 400
    assert "cannot be empty" in res_ws.get_json()["error"]

    # Empty string
    res_empty = client.post(
        f"/api/analysis/{analysis_id}/review",
        json={"expert_notes": ""},
        headers={"X-CSRFToken": "agro-csrf-token"}
    )
    assert res_empty.status_code == 400
    assert "cannot be empty" in res_empty.get_json()["error"]
