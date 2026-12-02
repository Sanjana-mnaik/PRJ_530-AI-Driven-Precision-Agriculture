from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify, abort
from backend.app.services.auth_service import get_auth_service, login_required
from backend.app.services.security_service import generate_csrf_token, verify_csrf_token
from backend.app.services.db_service import get_user_stats

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login_view():
    """User Login View."""
    if session.get("user_id"):
        return redirect(url_for("main.index"))

    error = None
    if request.method == "POST":
        if not verify_csrf_token():
            error = "Security error: Invalid or missing CSRF token."
        else:
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "").strip()
            client_ip = request.remote_addr

            auth = get_auth_service()
            success, result = auth.authenticate_user(username, password, client_ip)

            if success:
                session["user_id"] = result["id"]
                session["username"] = result["username"]
                session["role"] = result["role"]
                session["full_name"] = result["full_name"]
                flash(f"Welcome back, {result['full_name']}!", "success")
                next_url = request.args.get("next")
                return redirect(next_url or url_for("main.index"))
            else:
                error = result

    csrf_token = generate_csrf_token()
    return render_template("login.html", error=error, csrf_token=csrf_token)

@auth_bp.route("/register", methods=["GET", "POST"])
def register_view():
    """User Registration View."""
    if session.get("user_id"):
        return redirect(url_for("main.index"))

    error = None
    success_msg = None
    if request.method == "POST":
        if not verify_csrf_token():
            error = "Security error: Invalid or missing CSRF token."
        else:
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "").strip()
            full_name = request.form.get("full_name", "").strip()
            role = request.form.get("role", "farmer").strip()

            if role == "admin":
                error = "Security Error: Self-registration as administrator is strictly prohibited."
            else:
                auth = get_auth_service()
                success, result = auth.register_user(username, email, password, full_name, role, allow_admin=False)

                if success:
                    flash("Registration successful! You may now log in.", "success")
                    return redirect(url_for("auth.login_view"))
                else:
                    error = result

    csrf_token = generate_csrf_token()
    return render_template("register.html", error=error, csrf_token=csrf_token)

@auth_bp.route("/logout", methods=["POST"])
def logout_view():
    """User Logout with CSRF verification."""
    if not verify_csrf_token():
        abort(403, description="CSRF token missing or invalid.")

    user_id = session.get("user_id")
    username = session.get("username")
    if user_id:
        get_auth_service().log_security_event(user_id, username, "AUTH_LOGOUT", "User logged out")
    session.clear()
    flash("You have been securely logged out.", "info")
    return redirect(url_for("main.index"))

@auth_bp.route("/profile")
@login_required
def profile_view():
    """User Profile and Activity Summary."""
    user_id = session.get("user_id")
    auth = get_auth_service()
    user = auth.get_user_by_id(user_id)
    stats = get_user_stats(user_id)
    return render_template("profile.html", user=user, stats=stats)

# API Endpoints
@auth_bp.route("/api/auth/current_user", methods=["GET"])
def current_user_api():
    """Returns details of currently authenticated session."""
    if not session.get("user_id"):
        return jsonify({"authenticated": False, "user": None}), 200
    return jsonify({
        "authenticated": True,
        "user": {
            "id": session.get("user_id"),
            "username": session.get("username"),
            "role": session.get("role"),
            "full_name": session.get("full_name")
        }
    }), 200
