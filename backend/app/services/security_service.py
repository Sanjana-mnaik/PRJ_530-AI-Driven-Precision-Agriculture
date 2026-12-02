import secrets
from flask import session, request, abort

def generate_csrf_token():
    """Generates or retrieves CSRF token stored in current session."""
    if "_csrf_token" not in session:
        session["_csrf_token"] = secrets.token_hex(32)
    return session["_csrf_token"]

def verify_csrf_token():
    """
    Verifies that the submitted CSRF token matches the session token.
    Checks headers (X-CSRFToken), form fields (csrf_token), and JSON body.
    Exempts GET, HEAD, OPTIONS.
    """
    if request.method in ["GET", "HEAD", "OPTIONS"]:
        return True
    
    token = request.headers.get("X-CSRFToken") or request.form.get("csrf_token")
    if not token and request.is_json:
        json_data = request.get_json(silent=True) or {}
        if isinstance(json_data, dict):
            token = json_data.get("csrf_token")

    session_token = session.get("_csrf_token")
    
    if not session_token or not token or token != session_token:
        return False
    return True

def add_security_headers(response):
    """
    Applies security headers to HTTP responses according to OWASP guidelines:
    - X-Content-Type-Options: nosniff
    - X-Frame-Options: SAMEORIGIN
    - X-XSS-Protection: 1; mode=block
    - Strict Referrer Policy
    """
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response
