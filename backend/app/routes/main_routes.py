import os
from flask import Blueprint, render_template, send_from_directory, jsonify, session, abort, flash, redirect, url_for
from backend.app.config.config import Config
from backend.app.services.db_service import get_analysis_by_id, get_all_analyses
from backend.app.services.auth_service import login_required
from backend.app.services.security_service import generate_csrf_token
from database.init_db import check_db_health

main_bp = Blueprint("main", __name__)

@main_bp.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint required by system spec."""
    db_healthy, db_msg = check_db_health()
    model_exists = os.path.exists(Config.MODEL_PATH)
    class_map_exists = os.path.exists(Config.CLASS_MAP_PATH)
    
    status = "OK" if (db_healthy and model_exists and class_map_exists) else "DEGRADED"
    
    return jsonify({
        "status": status,
        "service": "KrishiAI Precision Agriculture Backend",
        "version": Config.MODEL_VERSION,
        "database": {"healthy": db_healthy, "detail": db_msg},
        "ai_model": {"weights_present": model_exists, "class_map_present": class_map_exists}
    }), (200 if status == "OK" else 503)

@main_bp.route("/")
def index():
    """Home view (publicly accessible)."""
    return render_template("index.html")

@main_bp.route("/analysis")
@login_required
def analysis_page():
    """Crop analysis form view (requires authentication)."""
    return render_template("analysis.html", csrf_token=generate_csrf_token())

@main_bp.route("/history")
@login_required
def history_page():
    """History and dashboard view (requires authentication)."""
    user_id = session.get("user_id") if session.get("role") not in ("admin", "agronomist") else None
    records = get_all_analyses(limit=50, user_id=user_id)
    return render_template("history.html", records=records, csrf_token=generate_csrf_token())

@main_bp.route("/results/<analysis_id>")
@login_required
def results_page(analysis_id):
    """Specific result detail view with strict user ownership protection."""
    record = get_analysis_by_id(analysis_id)
    if not record:
        return render_template("results.html", record=None, analysis_id=analysis_id), 404

    # Enforce ownership: Farmers can only view their own records
    user_id = session.get("user_id")
    user_role = session.get("role", "farmer")

    if user_role not in ("admin", "agronomist"):
        # If record has a user_id and it belongs to another user
        if record.get("user_id") and record.get("user_id") != user_id:
            abort(403, description="Access Denied: You do not have permission to view another farmer's analysis record.")

    return render_template("results.html", record=record, analysis_id=analysis_id, csrf_token=generate_csrf_token())

@main_bp.route("/uploads/<path:filename>")
@login_required
def serve_upload(filename):
    """
    Safely serve user uploaded crop images with strict ownership verification.
    Only the owning farmer, an agronomist, or an administrator can access the image.
    """
    user_id = session.get("user_id")
    user_role = session.get("role", "farmer")

    if user_role not in ("admin", "agronomist"):
        import sqlite3
        conn = sqlite3.connect(Config.DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT user_id FROM crop_analyses WHERE image_filename = ?", (filename,))
        row = cursor.fetchone()
        conn.close()

        if row and row[0] and row[0] != user_id:
            abort(403, description="Access Denied: You do not have permission to view another farmer's uploaded image.")

    return send_from_directory(Config.UPLOAD_FOLDER, filename)
