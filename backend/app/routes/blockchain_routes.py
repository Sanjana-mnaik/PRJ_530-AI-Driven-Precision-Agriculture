from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for, session
from backend.app.services.blockchain_service import get_blockchain_service
from backend.app.services.auth_service import role_required
from backend.app.services.security_service import generate_csrf_token, verify_csrf_token

blockchain_bp = Blueprint("blockchain", __name__)

def _sanitize_block_payload(block_dict, is_admin=False):
    """
    Masks internal user_id from public/unauthenticated ledger views.
    Does NOT mutate database storage or affect hash integrity checks.
    """
    b = dict(block_dict)
    if isinstance(b.get("data"), dict):
        data_copy = dict(b["data"])
        if not is_admin and "user_id" in data_copy:
            raw_uid = str(data_copy["user_id"])
            if raw_uid != "anonymous":
                data_copy["user_id"] = f"{raw_uid[:3]}...{raw_uid[-3:]}" if len(raw_uid) > 6 else "u-***"
        b["data"] = data_copy
    return b

@blockchain_bp.route("/blockchain")
def blockchain_view():
    """Web UI for browsing the cryptographic audit ledger and running audits."""
    bc = get_blockchain_service()
    blocks = bc.get_all_blocks()
    verification = bc.verify_chain_integrity()
    csrf_token = generate_csrf_token()

    is_admin = session.get("role") == "admin"
    sanitized_blocks = [_sanitize_block_payload(b, is_admin=is_admin) for b in blocks]

    return render_template("blockchain.html", blocks=sanitized_blocks, verification=verification, csrf_token=csrf_token)

@blockchain_bp.route("/api/blockchain/blocks", methods=["GET"])
def get_blocks_api():
    """Returns all blocks in JSON format with sensitive identifiers masked for public view."""
    bc = get_blockchain_service()
    blocks = bc.get_all_blocks()
    is_admin = session.get("role") == "admin"
    sanitized_blocks = [_sanitize_block_payload(b, is_admin=is_admin) for b in blocks]
    return jsonify({"success": True, "count": len(sanitized_blocks), "blocks": sanitized_blocks}), 200

@blockchain_bp.route("/api/blockchain/verify", methods=["GET", "POST"])
def verify_chain_api():
    """Executes cryptographic chain verification."""
    bc = get_blockchain_service()
    result = bc.verify_chain_integrity()
    return jsonify(result), (200 if result["is_valid"] else 400)

@blockchain_bp.route("/api/blockchain/simulate_tamper", methods=["POST"])
@role_required(["admin"])
def simulate_tamper_api():
    """Protected admin action: Simulates unauthorized database tampering on block #1 for testing/demo."""
    if not verify_csrf_token():
        return jsonify({"success": False, "error": "Security error: Invalid or missing CSRF token."}), 403

    bc = get_blockchain_service()
    success, msg = bc.simulate_tampering(block_index=1)
    return jsonify({"success": success, "message": msg}), (200 if success else 400)

@blockchain_bp.route("/api/blockchain/restore", methods=["POST"])
@role_required(["admin"])
def restore_chain_api():
    """Protected admin action: Re-mines and restores chain integrity after a tamper test."""
    if not verify_csrf_token():
        return jsonify({"success": False, "error": "Security error: Invalid or missing CSRF token."}), 403

    bc = get_blockchain_service()
    success = bc.repair_chain()
    return jsonify({"success": success, "message": "Blockchain ledger re-synchronized and cryptographically restored."}), 200
