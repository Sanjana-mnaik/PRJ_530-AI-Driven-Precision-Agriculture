import pytest
import io
import os
from PIL import Image
from backend.app import create_app
from ai.training.train import train_and_save_model
from backend.app.config.config import Config

@pytest.fixture(scope="session")
def ensure_model_ready():
    if not os.path.exists(Config.MODEL_PATH) or not os.path.exists(Config.CLASS_MAP_PATH):
        train_and_save_model(epochs=1, batch_size=8)

@pytest.fixture
def client(tmp_path, ensure_model_ready):
    db_path = os.path.join(tmp_path, "test_app.db")
    upload_path = os.path.join(tmp_path, "uploads")
    
    os.environ["DATABASE_PATH"] = db_path
    os.environ["UPLOAD_FOLDER"] = upload_path

    app = create_app()
    app.config["TESTING"] = True
    app.config["DATABASE_PATH"] = db_path
    app.config["UPLOAD_FOLDER"] = upload_path

    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    res = client.get("/health")
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "OK"
    assert data["database"]["healthy"] is True

def test_index_page(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"KrishiAI" in res.data
    assert b"Verified Crop Pathology Showcase" in res.data
    assert b"Corn" in res.data
    assert b"Potato" in res.data
    assert b"Tomato" in res.data

def test_unauthenticated_protected_pages_redirect(client):
    """Visitors must be redirected to login when trying to access protected pages."""
    res_analysis = client.get("/analysis", follow_redirects=False)
    assert res_analysis.status_code == 302
    assert "/login" in res_analysis.headers["Location"]

    res_history = client.get("/history", follow_redirects=False)
    assert res_history.status_code == 302
    assert "/login" in res_history.headers["Location"]

    res_profile = client.get("/profile", follow_redirects=False)
    assert res_profile.status_code == 302
    assert "/login" in res_profile.headers["Location"]

def test_authenticated_farmer_access_pages(client):
    """Authenticated farmers can access analysis, history, and profile."""
    with client.session_transaction() as sess:
        sess["user_id"] = "test-farmer-uuid"
        sess["username"] = "farmer_green"
        sess["role"] = "farmer"

    res_analysis = client.get("/analysis")
    assert res_analysis.status_code == 200
    assert b"New Precision Crop Analysis" in res_analysis.data
    assert b"Live Camera Capture" in res_analysis.data

    res_history = client.get("/history")
    assert res_history.status_code == 200
    assert b"Analysis History" in res_history.data

    res_profile = client.get("/profile")
    assert res_profile.status_code == 200
    assert b"User Profile" in res_profile.data

def test_unauthenticated_api_rejection(client):
    """Unauthenticated API requests to analyze and history must return 401."""
    res_api_hist = client.get("/api/history")
    assert res_api_hist.status_code == 401

    buf = io.BytesIO(b"dummy")
    res_api_analyze = client.post("/api/analyze", data={"image": (buf, "leaf.jpg")})
    assert res_api_analyze.status_code == 401

def test_login_page(client):
    res = client.get("/login")
    assert res.status_code == 200
    assert b"Account Login" in res.data

def test_register_page(client):
    res = client.get("/register")
    assert res.status_code == 200
    assert b"Create Farmer / Expert Account" in res.data

def test_blockchain_page(client):
    res = client.get("/blockchain")
    assert res.status_code == 200
    assert b"Cryptographic Audit Ledger" in res.data

def test_security_headers_present(client):
    res = client.get("/health")
    assert res.headers.get("X-Content-Type-Options") == "nosniff"
    assert res.headers.get("X-Frame-Options") == "SAMEORIGIN"
    assert res.headers.get("X-XSS-Protection") == "1; mode=block"
