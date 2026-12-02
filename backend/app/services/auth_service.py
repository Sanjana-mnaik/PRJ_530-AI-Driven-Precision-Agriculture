import os
import re
import uuid
import sqlite3
import time
from functools import wraps
from flask import session, request, redirect, url_for, flash, jsonify, abort
from werkzeug.security import generate_password_hash, check_password_hash
from backend.app.config.config import Config

# In-memory rate limiting tracker: {ip_or_user: [timestamp, timestamp, ...]}
_FAILED_LOGIN_ATTEMPTS = {}
MAX_FAILED_ATTEMPTS = 5
LOCKOUT_DURATION_SECONDS = 300  # 5 minutes lockout

class AuthService:
    """
    Cybersecurity & Authentication Service:
    Manages user registration, secure password hashing, role-based authorization,
    session security, and brute-force protection.
    """
    def __init__(self, db_path=None):
        self.db_path = db_path or Config.DATABASE_PATH

    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _is_rate_limited(self, identifier):
        """Checks if identifier (username or IP) has exceeded login attempt threshold."""
        now = time.time()
        attempts = _FAILED_LOGIN_ATTEMPTS.get(identifier, [])
        # Keep only attempts within lockout window
        recent_attempts = [t for t in attempts if now - t < LOCKOUT_DURATION_SECONDS]
        _FAILED_LOGIN_ATTEMPTS[identifier] = recent_attempts
        return len(recent_attempts) >= MAX_FAILED_ATTEMPTS

    def _record_failed_attempt(self, identifier):
        """Records a failed login attempt."""
        now = time.time()
        if identifier not in _FAILED_LOGIN_ATTEMPTS:
            _FAILED_LOGIN_ATTEMPTS[identifier] = []
        _FAILED_LOGIN_ATTEMPTS[identifier].append(now)

    def _clear_failed_attempts(self, identifier):
        """Clears failed attempts on successful authentication."""
        if identifier in _FAILED_LOGIN_ATTEMPTS:
            del _FAILED_LOGIN_ATTEMPTS[identifier]

    def register_user(self, username, email, password, full_name, role="farmer", allow_admin=False):
        """
        Validates credentials and registers new user with salted hash.
        Roles: 'farmer', 'agronomist'. 'admin' role requires explicit admin authorization.
        """
        username = (username or "").strip()
        email = (email or "").strip().lower()
        full_name = (full_name or "").strip()
        
        # Validation checks
        if not re.match(r"^[a-zA-Z0-9_]{3,25}$", username):
            return False, "Username must be 3-25 characters and contain only letters, numbers, or underscores."

        if not re.match(r"^[^@]+@[^@]+\.[^@]+$", email):
            return False, "Invalid email address format."

        if len(password) < 6:
            return False, "Password must be at least 6 characters long."

        if role == "admin" and not allow_admin:
            return False, "Self-registration as administrator is strictly prohibited."

        if role not in ["farmer", "agronomist", "admin"]:
            role = "farmer"

        user_id = str(uuid.uuid4())
        pw_hash = generate_password_hash(password)

        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id FROM users WHERE username = ? OR email = ?", (username, email))
            if cursor.fetchone():
                return False, "Username or email is already registered."

            cursor.execute("""
                INSERT INTO users (id, username, email, password_hash, full_name, role)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (user_id, username, email, pw_hash, full_name, role))
            conn.commit()

            # Record audit log
            self.log_security_event(user_id, username, "AUTH_REGISTER", f"Registered new account with role '{role}'")
            return True, {"user_id": user_id, "username": username, "role": role, "full_name": full_name}
        except Exception as e:
            return False, f"Registration error: {str(e)}"
        finally:
            conn.close()

    def authenticate_user(self, username, password, client_ip=None):
        """
        Authenticates user with rate-limit brute-force protection.
        """
        identifier = f"{username}@{client_ip}" if client_ip else username
        if self._is_rate_limited(identifier):
            return False, "Account temporarily locked due to too many failed attempts. Please try again in 5 minutes."

        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? OR email = ?", (username, username.lower()))
        row = cursor.fetchone()
        conn.close()

        if not row:
            self._record_failed_attempt(identifier)
            return False, "Invalid username or password."

        user = dict(row)
        if not check_password_hash(user["password_hash"], password):
            self._record_failed_attempt(identifier)
            self.log_security_event(user["id"], user["username"], "AUTH_LOGIN_FAILED", "Incorrect password entered", client_ip)
            return False, "Invalid username or password."

        # Successful login
        self._clear_failed_attempts(identifier)
        self.log_security_event(user["id"], user["username"], "AUTH_LOGIN_SUCCESS", "Successful login", client_ip)
        
        # Strip password hash before returning user dictionary
        del user["password_hash"]
        return True, user

    def get_user_by_id(self, user_id):
        """Retrieves user profile by UUID without password hash."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, full_name, role, created_at FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

    def get_all_users(self):
        """Retrieves list of all users for Admin management."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, full_name, role, created_at FROM users ORDER BY created_at DESC;")
        rows = cursor.fetchall()
        conn.close()
        return [dict(r) for r in rows]

    def update_user_role(self, user_id, new_role, admin_username="admin"):
        """Allows administrator to promote/change user roles."""
        if new_role not in ["farmer", "agronomist", "admin"]:
            return False, "Invalid role specified."

        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET role = ? WHERE id = ?", (new_role, user_id))
        conn.commit()
        conn.close()
        self.log_security_event(user_id, "SYSTEM", "ROLE_CHANGE", f"Role updated to '{new_role}' by {admin_username}")
        return True, f"User role updated to '{new_role}'."

    def log_security_event(self, user_id, username, event_type, details, ip_address=None):
        """Persists security and audit events to audit_logs table."""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO audit_logs (user_id, username, ip_address, event_type, details)
                VALUES (?, ?, ?, ?, ?)
            """, (user_id, username, ip_address or "127.0.0.1", event_type, details))
            conn.commit()
            conn.close()
        except Exception:
            pass

    def get_audit_logs(self, limit=100):
        """Retrieves recent security audit logs for Administrator inspection."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM audit_logs ORDER BY timestamp DESC LIMIT ?", (limit,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(r) for r in rows]

_auth_instance = None

def get_auth_service():
    global _auth_instance
    if _auth_instance is None:
        _auth_instance = AuthService()
    return _auth_instance

# Security Decorators
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in to access this page.", "warning")
            return redirect(url_for("auth.login_view", next=request.path))
        return f(*args, **kwargs)
    return decorated_function

def role_required(allowed_roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not session.get("user_id"):
                if request.path.startswith("/api/"):
                    return jsonify({"success": False, "error": "Authentication required."}), 401
                flash("Authentication required.", "warning")
                return redirect(url_for("auth.login_view", next=request.path))
            user_role = session.get("role", "farmer")
            if user_role not in allowed_roles:
                if request.path.startswith("/api/"):
                    return jsonify({"success": False, "error": f"Access Denied: Requires one of {allowed_roles} roles."}), 403
                flash(f"Access Denied: Requires one of {allowed_roles} roles.", "danger")
                return redirect(url_for("main.index"))
            return f(*args, **kwargs)
        return decorated_function
    return decorator
