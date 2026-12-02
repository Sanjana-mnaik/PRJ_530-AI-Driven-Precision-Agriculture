from flask import Blueprint, request, jsonify, session
from backend.app.services.image_service import validate_image_file, save_uploaded_image
from backend.app.services.yield_service import calculate_yield_analysis
from backend.app.services.decision_service import generate_decision_support
from backend.app.services.db_service import save_analysis_record, get_all_analyses, get_analysis_by_id, delete_analysis_record, add_expert_review
from backend.app.services.blockchain_service import get_blockchain_service
from backend.app.services.auth_service import get_auth_service, role_required
from backend.app.services.security_service import verify_csrf_token
from database.init_db import check_db_health
from ai.inference.predictor import get_predictor

api_bp = Blueprint("api", __name__, url_prefix="/api")

@api_bp.route("/analyze", methods=["POST"])
def analyze_crop():
    """
    Core End-to-End Analysis Pipeline Endpoint:
    Requires authenticated farmer session.
    Accepts multipart image upload + agricultural JSON/Form fields.
    Invokes: Image validation -> Preprocessing -> PyTorch AI -> Yield Analysis -> Decision Support -> Database -> Cryptographic Audit Ledger -> Response
    """
    # 0. Enforce authentication
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({
            "success": False,
            "error": "Authentication required. Please sign in to your farmer account before submitting an analysis."
        }), 401

    # 0b. Enforce CSRF protection
    if not verify_csrf_token():
        return jsonify({
            "success": False,
            "error": "Security error: Invalid or missing CSRF token."
        }), 403

    # 1. Check file upload
    if "image" not in request.files:
        return jsonify({"success": False, "error": "No image file provided in request field 'image'."}), 400

    file_storage = request.files["image"]
    is_valid, error_msg = validate_image_file(file_storage)
    if not is_valid:
        return jsonify({"success": False, "error": error_msg}), 400

    # 2. Extract agricultural inputs
    agricultural_inputs = {
        "crop_type": request.form.get("crop_type", "Tomato").strip(),
        "growth_stage": request.form.get("growth_stage", "Vegetative").strip(),
        "soil_type": request.form.get("soil_type", "Loam").strip(),
        "temperature": request.form.get("temperature", "25"),
        "rainfall": request.form.get("rainfall", "100"),
        "irrigation": request.form.get("irrigation", "Drip").strip(),
        "fertilizer": request.form.get("fertilizer", "NPK Balanced").strip()
    }

    # 3. Save uploaded image safely
    try:
        saved_filename, full_image_path = save_uploaded_image(file_storage)
    except Exception as e:
        return jsonify({"success": False, "error": f"Failed to save uploaded image: {str(e)}"}), 500

    # 4. Invoke AI Inference Engine (Conditioned by crop type)
    try:
        predictor = get_predictor()
        ai_prediction = predictor.predict(full_image_path, crop_type=agricultural_inputs["crop_type"])
    except Exception as e:
        return jsonify({"success": False, "error": f"AI Inference Pipeline Error: {str(e)}"}), 500

    # 5. Perform Defensible Yield Analysis
    try:
        yield_analysis = calculate_yield_analysis(ai_prediction, agricultural_inputs)
    except Exception as e:
        return jsonify({"success": False, "error": f"Yield Analysis Error: {str(e)}"}), 500

    # 6. Generate Decision Support Guidance
    try:
        decision_support = generate_decision_support(ai_prediction, yield_analysis, agricultural_inputs)
    except Exception as e:
        return jsonify({"success": False, "error": f"Decision Support Error: {str(e)}"}), 500

    # 7. Persist to SQLite Database linked to authenticated user
    record_payload = {
        **agricultural_inputs,
        "user_id": user_id,
        "image_filename": saved_filename,
        "original_filename": file_storage.filename,
        "predicted_class": ai_prediction["predicted_class"],
        "confidence": ai_prediction["confidence"],
        "disease_status": ai_prediction["disease_status"],
        "health_category": ai_prediction["health_category"],
        "top_predictions": ai_prediction["top_predictions"],
        "yield_impact_pct": yield_analysis["yield_impact_pct"],
        "yield_risk_level": yield_analysis["yield_risk_level"],
        "estimated_yield_loss_range": yield_analysis["estimated_yield_loss_range"],
        "decision_support": decision_support,
        "model_version": ai_prediction["model_version"]
    }

    try:
        analysis_id = save_analysis_record(record_payload)
    except Exception as e:
        return jsonify({"success": False, "error": f"Database Persistence Error: {str(e)}"}), 500

    # 8. Commit diagnostic record and image SHA-256 to Cryptographic Audit Ledger
    blockchain_block = None
    try:
        bc = get_blockchain_service()
        blockchain_block = bc.record_analysis(
            analysis_id=analysis_id,
            crop_type=agricultural_inputs["crop_type"],
            predicted_class=ai_prediction["predicted_class"],
            confidence=ai_prediction["confidence"],
            yield_impact_pct=yield_analysis["yield_impact_pct"],
            image_path=full_image_path,
            user_id=user_id
        )
    except Exception:
        pass

    # 9. Return Integrated Response
    return jsonify({
        "success": True,
        "analysis_id": analysis_id,
        "data": {
            "id": analysis_id,
            "inputs": agricultural_inputs,
            "prediction": ai_prediction,
            "yield_analysis": yield_analysis,
            "decision_support": decision_support,
            "image_url": f"/uploads/{saved_filename}",
            "blockchain": {
                "block_index": blockchain_block["block_index"] if blockchain_block else None,
                "block_hash": blockchain_block["block_hash"] if blockchain_block else None
            }
        }
    }), 200

@api_bp.route("/history", methods=["GET"])
def history():
    """Retrieve list of previous analysis records with strict ownership scoping."""
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required. Please log in to view analysis history."}), 401

    try:
        user_role = session.get("role", "farmer")
        filter_user_id = user_id if user_role not in ("admin", "agronomist") else None
        analyses = get_all_analyses(limit=50, user_id=filter_user_id)
        return jsonify({"success": True, "count": len(analyses), "records": analyses}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@api_bp.route("/analysis/<analysis_id>", methods=["GET"])
def get_analysis(analysis_id):
    """Retrieve detail of specific analysis record by ID with access control."""
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    try:
        record = get_analysis_by_id(analysis_id)
        if not record:
            return jsonify({"success": False, "error": f"Analysis record '{analysis_id}' not found."}), 404

        user_role = session.get("role", "farmer")
        if user_role not in ("admin", "agronomist"):
            if record.get("user_id") and record.get("user_id") != user_id:
                return jsonify({
                    "success": False,
                    "error": "Access Denied: You do not have permission to view another farmer's analysis record."
                }), 403

        return jsonify({"success": True, "record": record}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@api_bp.route("/analysis/<analysis_id>", methods=["DELETE"])
@api_bp.route("/analysis/<analysis_id>/delete", methods=["POST"])
def delete_analysis(analysis_id):
    """
    Deletes a crop analysis record with strict ownership verification.
    Only the owning farmer or an administrator can delete a record.
    Preserves audit evidence by recording deletion events into audit_logs.
    """
    user_id = session.get("user_id")
    username = session.get("username", "anonymous")
    user_role = session.get("role", "farmer")

    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    if not verify_csrf_token():
        return jsonify({"success": False, "error": "Security error: Invalid or missing CSRF token."}), 403

    record = get_analysis_by_id(analysis_id)
    if not record:
        return jsonify({"success": False, "error": f"Analysis record '{analysis_id}' not found."}), 404

    # Enforce ownership: only the owner or an administrator can delete
    if user_role != "admin" and record.get("user_id") != user_id:
        get_auth_service().log_security_event(
            user_id,
            username,
            "UNAUTHORIZED_DELETE_ATTEMPT",
            f"User {username} attempted to delete analysis {analysis_id} owned by {record.get('user_id')}",
            request.remote_addr
        )
        return jsonify({
            "success": False,
            "error": "Access Denied: You can only delete your own crop analysis records."
        }), 403

    # Proceed with deletion
    success = delete_analysis_record(analysis_id)
    if success:
        # Record audit log event preserving evidence of deletion
        get_auth_service().log_security_event(
            user_id,
            username,
            "RECORD_DELETE",
            f"Deleted analysis record {analysis_id} (Crop: {record.get('crop_type')}, Diagnosis: {record.get('disease_status')})",
            request.remote_addr
        )
        return jsonify({"success": True, "message": f"Analysis record '{analysis_id}' successfully deleted."}), 200
    else:
        return jsonify({"success": False, "error": "Failed to delete analysis record from database."}), 500

@api_bp.route("/analysis/<analysis_id>/review", methods=["POST"])
@api_bp.route("/analysis/<analysis_id>/expert_review", methods=["POST"])
@role_required(["agronomist"])
def submit_expert_review(analysis_id):
    """
    Submits or updates an agronomist expert review for a crop analysis record.
    Security:
    - Enforces 'agronomist' role via @role_required decorator (returns 401 unauthenticated, 403 farmer/other role).
    - Enforces CSRF token validation (returns 403 if invalid or missing).
    - Validates analysis ID existence (returns 404 if not found).
    - Validates expert notes: rejects empty notes (400) and excessively long notes (>5000 chars, 400).
    - Binds reviewer identity from authenticated session (never trusts client-supplied username).
    - Records UTC review timestamp.
    """
    # 1. CSRF token validation
    if not verify_csrf_token():
        return jsonify({
            "success": False,
            "error": "Security error: Invalid or missing CSRF token."
        }), 403

    # 2. Extract and validate expert review notes
    req_data = request.get_json(silent=True) or request.form
    expert_notes = (req_data.get("expert_notes") or req_data.get("notes") or "").strip()

    if not expert_notes:
        return jsonify({
            "success": False,
            "error": "Validation error: Expert review notes cannot be empty."
        }), 400

    if len(expert_notes) > 5000:
        return jsonify({
            "success": False,
            "error": "Validation error: Expert review notes exceed maximum allowed length of 5000 characters."
        }), 400

    # 3. Retrieve analysis record before saving
    record = get_analysis_by_id(analysis_id)
    if not record:
        return jsonify({
            "success": False,
            "error": f"Analysis record '{analysis_id}' not found."
        }), 404

    # 4. Extract reviewer identity from authenticated session
    reviewer_username = session.get("username", "agronomist")
    user_id = session.get("user_id")

    # 5. Persist expert review to SQLite
    success = add_expert_review(analysis_id, expert_notes, reviewer_username)
    if not success:
        return jsonify({
            "success": False,
            "error": "Database error: Failed to record expert review."
        }), 500

    # 6. Log security audit event
    get_auth_service().log_security_event(
        user_id,
        reviewer_username,
        "EXPERT_REVIEW_SUBMITTED",
        f"Agronomist {reviewer_username} submitted review for analysis {analysis_id}",
        request.remote_addr
    )

    # 7. Retrieve updated record to return fresh review metadata
    updated_record = get_analysis_by_id(analysis_id)
    return jsonify({
        "success": True,
        "message": "Agronomist expert review successfully recorded.",
        "review": {
            "analysis_id": analysis_id,
            "expert_notes": expert_notes,
            "expert_reviewed_by": reviewer_username,
            "reviewed_at": updated_record.get("reviewed_at") if updated_record else None
        }
    }), 200
