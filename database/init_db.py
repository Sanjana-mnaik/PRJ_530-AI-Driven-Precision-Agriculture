import sqlite3
import os
import sys
import uuid
import json
import hashlib
from datetime import datetime, timezone
from werkzeug.security import generate_password_hash

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DEFAULT_DB_PATH = os.environ.get("DATABASE_PATH", os.path.join(PROJECT_ROOT, "database", "krishiai.db"))

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'farmer', -- 'farmer', 'agronomist', 'admin'
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS crop_analyses (
    id TEXT PRIMARY KEY,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id TEXT,
    crop_type TEXT NOT NULL,
    growth_stage TEXT,
    soil_type TEXT,
    temperature REAL,
    rainfall REAL,
    irrigation TEXT,
    fertilizer TEXT,
    image_filename TEXT NOT NULL,
    original_filename TEXT NOT NULL,
    predicted_class TEXT NOT NULL,
    confidence REAL NOT NULL,
    disease_status TEXT NOT NULL,
    health_category TEXT NOT NULL,
    top_predictions JSON,
    yield_impact_pct REAL,
    yield_risk_level TEXT,
    estimated_yield_loss_range TEXT,
    decision_support JSON,
    model_version TEXT NOT NULL,
    blockchain_block_index INTEGER,
    blockchain_hash TEXT,
    expert_notes TEXT,
    expert_reviewed_by TEXT,
    reviewed_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS blockchain_blocks (
    block_index INTEGER PRIMARY KEY,
    timestamp TEXT NOT NULL,
    data_json TEXT NOT NULL,
    previous_hash TEXT NOT NULL,
    block_hash TEXT NOT NULL,
    nonce INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id TEXT,
    username TEXT,
    ip_address TEXT,
    event_type TEXT NOT NULL,
    details TEXT
);
"""

INDEXES_SQL = """
CREATE INDEX IF NOT EXISTS idx_crop_analyses_timestamp ON crop_analyses(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_crop_analyses_crop_type ON crop_analyses(crop_type);
CREATE INDEX IF NOT EXISTS idx_crop_analyses_user_id ON crop_analyses(user_id);
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_audit_logs_timestamp ON audit_logs(timestamp DESC);
"""

def _apply_migrations_if_needed(cursor):
    """Safely add new columns to existing crop_analyses table if missing."""
    cursor.execute("PRAGMA table_info(crop_analyses);")
    existing_cols = [row[1] for row in cursor.fetchall()]
    
    new_cols = [
        ("user_id", "TEXT"),
        ("blockchain_block_index", "INTEGER"),
        ("blockchain_hash", "TEXT"),
        ("expert_notes", "TEXT"),
        ("expert_reviewed_by", "TEXT"),
        ("reviewed_at", "DATETIME")
    ]
    for col_name, col_type in new_cols:
        if col_name not in existing_cols:
            cursor.execute(f"ALTER TABLE crop_analyses ADD COLUMN {col_name} {col_type};")

def _seed_genesis_block_if_needed(conn):
    """Seed Genesis Block into blockchain_blocks if empty, with full Proof-of-Work mining."""
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM blockchain_blocks;")
    count = cursor.fetchone()[0]
    if count == 0:
        now_iso = datetime.now(timezone.utc).isoformat()
        genesis_data = {
            "message": "KrishiAI Genesis Block — Precision Agriculture Trusted Ledger",
            "system_version": "1.0",
            "genesis_timestamp": now_iso
        }
        data_str = json.dumps(genesis_data, sort_keys=True)
        prev_hash = "0" * 64
        difficulty = 2
        target_prefix = "0" * difficulty
        nonce = 0
        
        while True:
            block_content = f"0{now_iso}{data_str}{prev_hash}{nonce}"
            block_hash = hashlib.sha256(block_content.encode("utf-8")).hexdigest()
            if block_hash.startswith(target_prefix):
                break
            nonce += 1
        
        cursor.execute("""
            INSERT INTO blockchain_blocks (block_index, timestamp, data_json, previous_hash, block_hash, nonce)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (0, now_iso, data_str, prev_hash, block_hash, nonce))
        conn.commit()

def _seed_default_users_if_needed(conn):
    """Seed default users: admin, agronomist, farmer with secure password hashes."""
    cursor = conn.cursor()
    default_users = [
        {
            "id": str(uuid.uuid4()),
            "username": "admin",
            "email": "admin@krishiai.local",
            "password": "Admin@123",
            "full_name": "System Administrator",
            "role": "admin"
        },
        {
            "id": str(uuid.uuid4()),
            "username": "agronomist",
            "email": "expert@krishiai.local",
            "password": "Expert@123",
            "full_name": "Dr. Ramesh (Chief Agronomist)",
            "role": "agronomist"
        },
        {
            "id": str(uuid.uuid4()),
            "username": "farmer",
            "email": "farmer@krishiai.local",
            "password": "Farmer@123",
            "full_name": "Suresh Patel (Farmer)",
            "role": "farmer"
        }
    ]
    
    for u in default_users:
        cursor.execute("SELECT id FROM users WHERE username = ?", (u["username"],))
        if not cursor.fetchone():
            pw_hash = generate_password_hash(u["password"])
            cursor.execute("""
                INSERT INTO users (id, username, email, password_hash, full_name, role)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (u["id"], u["username"], u["email"], pw_hash, u["full_name"], u["role"]))
    conn.commit()

def init_database(db_path=None):
    """Idempotently initialize SQLite database, tables, migrations, and seeds."""
    if db_path is None:
        db_path = DEFAULT_DB_PATH
        
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.executescript(SCHEMA_SQL)
        _apply_migrations_if_needed(cursor)
        cursor.executescript(INDEXES_SQL)
        conn.commit()
        
        _seed_genesis_block_if_needed(conn)
        _seed_default_users_if_needed(conn)
        
        # Verify schema table creation
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='crop_analyses';")
        if not cursor.fetchone():
            raise RuntimeError("Database table 'crop_analyses' failed to create.")
            
        return True
    finally:
        conn.close()

def check_db_health(db_path=None):
    """Check connection, tables, and readability of SQLite database."""
    if db_path is None:
        db_path = DEFAULT_DB_PATH
        
    if not os.path.exists(db_path):
        return False, "Database file does not exist."
        
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM crop_analyses;")
        analyses_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM users;")
        users_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM blockchain_blocks;")
        blocks_count = cursor.fetchone()[0]
        conn.close()
        return True, f"Database healthy. Records: analyses={analyses_count}, users={users_count}, blocks={blocks_count}"
    except Exception as e:
        return False, f"Database check failed: {str(e)}"

if __name__ == "__main__":
    init_database()
    healthy, msg = check_db_health()
    print(f"[Database Health] {msg}")
