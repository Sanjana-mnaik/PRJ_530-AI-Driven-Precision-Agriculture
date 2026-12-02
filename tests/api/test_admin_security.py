import pytest
import os
from backend.app import create_app
from database.init_db import init_database
from backend.app.services.security_service import generate_csrf_token

@pytest.fixture
def test_app(tmp_path):
    db_path = os.path.join(tmp_path, "admin_test.db")
    upload_path = os.path.join(tmp_path, "uploads")
    
    os.environ["DATABASE_PATH"] = db_path
    os.environ["UPLOAD_FOLDER"] = upload_path

    app = create_app()
    app.config["TESTING"] = True
    app.config["DATABASE_PATH"] = db_path
    app.config["UPLOAD_FOLDER"] = upload_path
    return app

def test_unauthenticated_user_denied_admin(test_app):
    with test_app.test_client() as client:
        # Accessing /admin without login should redirect to /login
        res = client.get("/admin", follow_redirects=False)
        assert res.status_code == 302
        assert "/login" in res.headers["Location"]

def test_farmer_user_forbidden_admin(test_app):
    with test_app.test_client() as client:
        # Set session as ordinary farmer
        with client.session_transaction() as sess:
            sess["user_id"] = "farmer-id-123"
            sess["username"] = "farmer"
            sess["role"] = "farmer"

        # Accessing /admin should redirect with flash denial
        res = client.get("/admin", follow_redirects=True)
        assert res.status_code == 200
        assert b"Access Denied" in res.data

def test_admin_user_granted_access(test_app):
    with test_app.test_client() as client:
        with client.session_transaction() as sess:
            sess["user_id"] = "admin-id-123"
            sess["username"] = "admin"
            sess["role"] = "admin"

        res = client.get("/admin")
        assert res.status_code == 200
        assert b"Administrator Management Console" in res.data
        assert b"Cryptographic Ledger" in res.data

def test_registration_prevents_admin_self_assignment(test_app):
    """Attempting to register with role=admin via public POST /register must be strictly rejected."""
    with test_app.test_client() as client:
        # First visit register page to initialize session CSRF
        client.get("/register")
        with client.session_transaction() as sess:
            token = sess.get("_csrf_token")

        reg_data = {
            "username": "self_escalate",
            "email": "escalate@farm.org",
            "password": "Password@123",
            "confirm_password": "Password@123",
            "full_name": "Privilege Escalation Farmer",
            "role": "admin",
            "csrf_token": token
        }
        res = client.post("/register", data=reg_data, follow_redirects=True)
        assert res.status_code == 200
        assert b"Self-registration as administrator is strictly prohibited" in res.data

        # Verify that the user was NOT registered as admin or created at all
        login_res = client.post("/login", data={
            "username": "self_escalate",
            "password": "Password@123"
        }, follow_redirects=True)
        with client.session_transaction() as sess:
            assert sess.get("user_id") is None, "Escalation registration must have been rejected"

def test_farmer_forbidden_blockchain_mutation(test_app):
    """Ordinary farmers cannot invoke tamper simulation or chain restoration."""
    with test_app.test_client() as client:
        with client.session_transaction() as sess:
            sess["user_id"] = "farmer-id-456"
            sess["username"] = "farmer456"
            sess["role"] = "farmer"

        tamper_res = client.post("/api/blockchain/simulate_tamper")
        assert tamper_res.status_code == 403
        assert b"Access Denied" in tamper_res.data

        restore_res = client.post("/api/blockchain/restore")
        assert restore_res.status_code == 403
        assert b"Access Denied" in restore_res.data
