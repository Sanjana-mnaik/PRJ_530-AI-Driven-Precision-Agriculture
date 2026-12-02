from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash, session
from backend.app.services.auth_service import get_auth_service, role_required
from backend.app.services.db_service import get_user_stats
from backend.app.services.blockchain_service import get_blockchain_service
from backend.app.services.security_service import generate_csrf_token, verify_csrf_token

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin")
@role_required(["admin"])
def admin_dashboard():
    """Administrator Management Panel."""
    auth = get_auth_service()
    users = auth.get_all_users()
    logs = auth.get_audit_logs(limit=50)
    stats = get_user_stats()
    
    bc = get_blockchain_service()
    bc_status = bc.verify_chain_integrity()
    csrf_token = generate_csrf_token()
    
    return render_template(
        "admin.html",
        users=users,
        logs=logs,
        stats=stats,
        bc_status=bc_status,
        csrf_token=csrf_token
    )

@admin_bp.route("/api/admin/users/<user_id>/role", methods=["POST"])
@role_required(["admin"])
def update_role_api(user_id):
    """Allows administrators to update user roles."""
    if not verify_csrf_token():
        return jsonify({"success": False, "error": "Invalid CSRF token."}), 403

    new_role = request.form.get("role") or (request.get_json() or {}).get("role")
    auth = get_auth_service()
    success, msg = auth.update_user_role(user_id, new_role, admin_username=session.get("username", "admin"))
    return jsonify({"success": success, "message": msg}), (200 if success else 400)

@admin_bp.route("/api/admin/audit_logs", methods=["GET"])
@role_required(["admin"])
def get_audit_logs_api():
    """Retrieves audit trail as JSON."""
    auth = get_auth_service()
    logs = auth.get_audit_logs(limit=100)
    return jsonify({"success": True, "count": len(logs), "logs": logs}), 200
