import sqlite3
import json
import uuid
import os
from datetime import datetime, timezone
from backend.app.config.config import Config

def _resolve_db_path(db_path=None):
    """Dynamically resolves SQLite database path respecting active Flask context and testing overrides."""
    if db_path is not None:
        resolved = db_path
    else:
        resolved = None
        try:
            from flask import current_app
            if current_app and current_app.config.get("DATABASE_PATH"):
                resolved = current_app.config["DATABASE_PATH"]
        except Exception:
            pass
        if not resolved:
            env_db = os.environ.get("DATABASE_PATH")
            if env_db and os.path.exists(os.path.dirname(os.path.abspath(env_db))):
                resolved = env_db
            else:
                resolved = Config.DATABASE_PATH

    # Ensure target database is initialized with required tables idempotently
    try:
        from database.init_db import init_database
        if not os.path.exists(resolved):
            init_database(resolved)
        else:
            conn = sqlite3.connect(resolved)
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='crop_analyses';")
            exists = cur.fetchone()
            conn.close()
            if not exists:
                init_database(resolved)
    except Exception:
        pass

    return resolved

def save_analysis_record(record_data, db_path=None):
    """
    Save complete crop analysis record to SQLite database,
    including user ownership, blockchain metadata, and agronomic inputs.
    Returns analysis ID string.
    """
    db_path = _resolve_db_path(db_path)
        
    analysis_id = str(uuid.uuid4())
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO crop_analyses (
            id, user_id, crop_type, growth_stage, soil_type, temperature, rainfall,
            irrigation, fertilizer, image_filename, original_filename,
            predicted_class, confidence, disease_status, health_category,
            top_predictions, yield_impact_pct, yield_risk_level,
            estimated_yield_loss_range, decision_support, model_version,
            blockchain_block_index, blockchain_hash
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        analysis_id,
        record_data.get("user_id"),
        record_data.get("crop_type"),
        record_data.get("growth_stage"),
        record_data.get("soil_type"),
        record_data.get("temperature"),
        record_data.get("rainfall"),
        record_data.get("irrigation"),
        record_data.get("fertilizer"),
        record_data.get("image_filename"),
        record_data.get("original_filename"),
        record_data.get("predicted_class"),
        record_data.get("confidence"),
        record_data.get("disease_status"),
        record_data.get("health_category"),
        json.dumps(record_data.get("top_predictions", [])),
        record_data.get("yield_impact_pct"),
        record_data.get("yield_risk_level"),
        record_data.get("estimated_yield_loss_range"),
        json.dumps(record_data.get("decision_support", {})),
        record_data.get("model_version"),
        record_data.get("blockchain_block_index"),
        record_data.get("blockchain_hash")
    ))
    
    conn.commit()
    conn.close()
    return analysis_id

def get_analysis_by_id(analysis_id, db_path=None):
    """Retrieve individual analysis record by UUID."""
    db_path = _resolve_db_path(db_path)
        
    if not os.path.exists(db_path):
        return None
        
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM crop_analyses WHERE id = ?", (analysis_id,))
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        return None
        
    d = dict(row)
    d["top_predictions"] = json.loads(d["top_predictions"]) if d.get("top_predictions") else []
    d["decision_support"] = json.loads(d["decision_support"]) if d.get("decision_support") else {}
    return d

def get_all_analyses(limit=50, user_id=None, db_path=None):
    """
    Retrieve history list of analyses.
    If user_id is provided, filters for that specific user (Farmer mode).
    Otherwise returns system-wide records (Admin / Agronomist mode).
    """
    db_path = _resolve_db_path(db_path)
        
    if not os.path.exists(db_path):
        return []
        
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    if user_id:
        cursor.execute("SELECT * FROM crop_analyses WHERE user_id = ? ORDER BY timestamp DESC LIMIT ?", (user_id, limit))
    else:
        cursor.execute("SELECT * FROM crop_analyses ORDER BY timestamp DESC LIMIT ?", (limit,))
        
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for row in rows:
        d = dict(row)
        d["top_predictions"] = json.loads(d["top_predictions"]) if d.get("top_predictions") else []
        d["decision_support"] = json.loads(d["decision_support"]) if d.get("decision_support") else {}
        results.append(d)
        
    return results

def add_expert_review(analysis_id, expert_notes, expert_username, db_path=None):
    """
    Allows authorized agronomists/experts to append verified field notes to an assessment.
    """
    db_path = _resolve_db_path(db_path)
    if not os.path.exists(db_path):
        return False
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        UPDATE crop_analyses
        SET expert_notes = ?, expert_reviewed_by = ?, reviewed_at = ?
        WHERE id = ?
    """, (expert_notes, expert_username, now_str, analysis_id))
    rows_affected = cursor.rowcount
    conn.commit()
    conn.close()
    return rows_affected > 0

def get_user_stats(user_id=None, db_path=None):
    """Calculates summary telemetry statistics for user profile or admin dashboard."""
    db_path = _resolve_db_path(db_path)
    if not os.path.exists(db_path):
        return {"total_analyses": 0, "healthy_count": 0, "diseased_count": 0, "healthy_pct": 0.0}
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    if user_id:
        cursor.execute("SELECT COUNT(*) FROM crop_analyses WHERE user_id = ?", (user_id,))
        total = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM crop_analyses WHERE user_id = ? AND disease_status = 'Healthy'", (user_id,))
        healthy = cursor.fetchone()[0]
    else:
        cursor.execute("SELECT COUNT(*) FROM crop_analyses")
        total = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM crop_analyses WHERE disease_status = 'Healthy'")
        healthy = cursor.fetchone()[0]
        
    conn.close()
    diseased = total - healthy
    healthy_pct = round((healthy / total * 100.0), 1) if total > 0 else 0.0
    
    return {
        "total_analyses": total,
        "healthy_count": healthy,
        "diseased_count": diseased,
        "healthy_pct": healthy_pct
    }

def delete_analysis_record(analysis_id, db_path=None):
    """
    Safely deletes a crop analysis record from SQLite database.
    Returns True if record was found and deleted, False otherwise.
    """
    db_path = _resolve_db_path(db_path)
    if not os.path.exists(db_path):
        return False
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM crop_analyses WHERE id = ?", (analysis_id,))
    rows_affected = cursor.rowcount
    conn.commit()
    conn.close()
    return rows_affected > 0

