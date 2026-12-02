import pytest
import os
from database.init_db import init_database
from backend.app.services.auth_service import AuthService
from werkzeug.security import check_password_hash

@pytest.fixture
def auth_service(tmp_path):
    db_file = os.path.join(tmp_path, "auth_test.db")
    init_database(db_file)
    return AuthService(db_path=db_file)

def test_user_registration_and_hash_security(auth_service):
    success, res = auth_service.register_user(
        username="farmer_test",
        email="farmer_test@farm.org",
        password="SecurePass@123",
        full_name="Test Farmer",
        role="farmer"
    )
    assert success is True
    assert res["username"] == "farmer_test"

    # Verify user exists in database and password is NOT plaintext
    user = auth_service.get_user_by_id(res["user_id"])
    assert user is not None
    assert user["username"] == "farmer_test"
    assert "password_hash" not in user  # get_user_by_id must strip hash

    # Direct DB inspection to assert secure hash
    conn = auth_service._get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE id = ?", (res["user_id"],))
    row = cursor.fetchone()
    conn.close()
    
    stored_hash = row["password_hash"]
    assert stored_hash != "SecurePass@123"
    assert stored_hash.startswith("scrypt:") or stored_hash.startswith("pbkdf2:")
    assert check_password_hash(stored_hash, "SecurePass@123") is True

def test_prevent_duplicate_registration(auth_service):
    auth_service.register_user("unique_farmer", "unique@farm.org", "Pass@123", "Farmer One")
    success, err = auth_service.register_user("unique_farmer", "other@farm.org", "Pass@123", "Farmer Two")
    assert success is False
    assert "already registered" in err

def test_authentication_workflow(auth_service):
    auth_service.register_user("auth_farmer", "auth@farm.org", "CorrectPass123", "Auth Farmer")
    
    # Valid login
    valid, user = auth_service.authenticate_user("auth_farmer", "CorrectPass123")
    assert valid is True
    assert user["username"] == "auth_farmer"

    # Invalid password
    invalid, err = auth_service.authenticate_user("auth_farmer", "WrongPass123")
    assert invalid is False
    assert "Invalid" in err

    # Non-existent user
    non_existent, err2 = auth_service.authenticate_user("ghost_user", "AnyPass123")
    assert non_existent is False

def test_disallow_admin_role_escalation(auth_service):
    """Users registering via standard registration flow cannot assign themselves admin role."""
    success, res = auth_service.register_user(
        username="hacker_farmer",
        email="hacker@farm.org",
        password="Password@123",
        full_name="Privilege Escalation Attempt",
        role="admin",
        allow_admin=False
    )
    assert success is False
    assert "administrator is strictly prohibited" in res

