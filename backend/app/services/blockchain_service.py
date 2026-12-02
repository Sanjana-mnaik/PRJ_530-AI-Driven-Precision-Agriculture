import os
import sqlite3
import json
import hashlib
from datetime import datetime, timezone
from backend.app.config.config import Config

class BlockchainService:
    """
    Decentralized/Trusted Cryptographic Ledger Service for KrishiAI.
    Ensures immutable recording of crop health diagnostic results,
    yield impact assessments, and image integrity verification hashes.
    """
    def __init__(self, db_path=None):
        self.db_path = db_path or Config.DATABASE_PATH
        self.difficulty = 2  # Proof of Work difficulty (hash prefix '00')

    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def calculate_hash(self, index, timestamp, data_json, previous_hash, nonce):
        """Calculates deterministic SHA-256 hash of block contents."""
        block_string = f"{index}{timestamp}{data_json}{previous_hash}{nonce}"
        return hashlib.sha256(block_string.encode('utf-8')).hexdigest()

    def get_latest_block(self):
        """Returns the most recent block in the ledger."""
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM blockchain_blocks ORDER BY block_index DESC LIMIT 1;")
            row = cursor.fetchone()
            conn.close()
            return dict(row) if row else None
        except sqlite3.OperationalError:
            conn.close()
            from database.init_db import init_database
            init_database(self.db_path)
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM blockchain_blocks ORDER BY block_index DESC LIMIT 1;")
            row = cursor.fetchone()
            conn.close()
            return dict(row) if row else None

    def mine_block(self, data):
        """
        Mines a new block using Proof of Work and appends it to the blockchain ledger.
        Returns the newly created block dictionary.
        """
        latest_block = self.get_latest_block()
        if not latest_block:
            from database.init_db import init_database
            init_database(self.db_path)
            latest_block = self.get_latest_block()

        new_index = (latest_block["block_index"] + 1) if latest_block else 0
        new_timestamp = datetime.now(timezone.utc).isoformat()
        data_json = json.dumps(data, sort_keys=True)
        previous_hash = latest_block["block_hash"] if latest_block else ("0" * 64)
        
        target_prefix = "0" * self.difficulty
        nonce = 0
        block_hash = self.calculate_hash(new_index, new_timestamp, data_json, previous_hash, nonce)
        
        while not block_hash.startswith(target_prefix):
            nonce += 1
            block_hash = self.calculate_hash(new_index, new_timestamp, data_json, previous_hash, nonce)

        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO blockchain_blocks (block_index, timestamp, data_json, previous_hash, block_hash, nonce)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (new_index, new_timestamp, data_json, previous_hash, block_hash, nonce))
        conn.commit()
        conn.close()

        return {
            "block_index": new_index,
            "timestamp": new_timestamp,
            "data": data,
            "previous_hash": previous_hash,
            "block_hash": block_hash,
            "nonce": nonce
        }

    def record_analysis(self, analysis_id, crop_type, predicted_class, confidence, yield_impact_pct, image_path, user_id=None):
        """
        Computes SHA-256 hash of the uploaded crop image,
        packages the diagnostic data, and commits it to the blockchain.
        """
        # Calculate image file hash
        image_hash = "N/A"
        if os.path.exists(image_path):
            hasher = hashlib.sha256()
            with open(image_path, "rb") as f:
                while chunk := f.read(8192):
                    hasher.update(chunk)
            image_hash = hasher.hexdigest()

        data_payload = {
            "analysis_id": analysis_id,
            "crop_type": crop_type,
            "predicted_class": predicted_class,
            "confidence": float(confidence),
            "yield_impact_pct": float(yield_impact_pct),
            "image_sha256": image_hash,
            "user_id": user_id or "anonymous"
        }

        mined_block = self.mine_block(data_payload)

        # Update crop_analyses record with blockchain linkage
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE crop_analyses 
            SET blockchain_block_index = ?, blockchain_hash = ?
            WHERE id = ?
        """, (mined_block["block_index"], mined_block["block_hash"], analysis_id))
        conn.commit()
        conn.close()

        return mined_block

    def get_all_blocks(self):
        """Retrieves entire blockchain from genesis to tip."""
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM blockchain_blocks ORDER BY block_index ASC;")
            rows = cursor.fetchall()
            conn.close()
        except sqlite3.OperationalError:
            conn.close()
            from database.init_db import init_database
            init_database(self.db_path)
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM blockchain_blocks ORDER BY block_index ASC;")
            rows = cursor.fetchall()
            conn.close()

        blocks = []
        for r in rows:
            b = dict(r)
            try:
                b["data"] = json.loads(b["data_json"])
            except Exception:
                b["data"] = b["data_json"]
            blocks.append(b)
        return blocks

    def _ensure_backup_table(self, conn):
        """Ensures the secure backup table exists for simulated tampering restoration."""
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS blockchain_tamper_backups (
                block_index INTEGER PRIMARY KEY,
                original_data_json TEXT NOT NULL,
                original_hash TEXT NOT NULL,
                original_nonce INTEGER NOT NULL,
                timestamp TEXT NOT NULL,
                backed_up_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );
        """)
        conn.commit()

    def verify_chain_integrity(self):
        """
        Verifies the cryptographic integrity of the entire blockchain:
        1. Validates Genesis block (index 0, previous_hash 64 zeros, PoW difficulty).
        2. Verifies sequential block indices without gaps or duplicates.
        3. Checks previous_hash linkage across all adjacent blocks.
        4. Validates data payload integrity (non-empty, valid JSON).
        5. Recalculates SHA-256 block hash against stored hash.
        6. Verifies Proof of Work criteria for every block in the ledger.
        """
        blocks = self.get_all_blocks()
        if not blocks:
            return {
                "is_valid": False,
                "total_blocks": 0,
                "valid_blocks": 0,
                "invalid_blocks": 0,
                "tampered_block_index": None,
                "error": "Blockchain is empty.",
                "message": "Blockchain ledger contains no blocks."
            }

        total_blocks = len(blocks)
        target_prefix = "0" * self.difficulty
        valid_blocks = 0

        for i, current in enumerate(blocks):
            block_idx = current["block_index"]

            # 1. Verify sequential indices
            if block_idx != i:
                return {
                    "is_valid": False,
                    "total_blocks": total_blocks,
                    "valid_blocks": valid_blocks,
                    "invalid_blocks": total_blocks - valid_blocks,
                    "tampered_block_index": block_idx,
                    "error": f"Block index mismatch: expected {i}, got {block_idx}.",
                    "message": f"Block index discontinuity detected at position {i} (index {block_idx})."
                }

            # 2. Verify previous_hash linkage
            if i == 0:
                if current["previous_hash"] != "0" * 64:
                    return {
                        "is_valid": False,
                        "total_blocks": total_blocks,
                        "valid_blocks": valid_blocks,
                        "invalid_blocks": total_blocks - valid_blocks,
                        "tampered_block_index": 0,
                        "error": "Genesis block previous_hash must be 64 zeros.",
                        "message": "Genesis block (Block #0) previous_hash linkage is invalid."
                    }
            else:
                prev = blocks[i - 1]
                if current["previous_hash"] != prev["block_hash"]:
                    return {
                        "is_valid": False,
                        "total_blocks": total_blocks,
                        "valid_blocks": valid_blocks,
                        "invalid_blocks": total_blocks - valid_blocks,
                        "tampered_block_index": block_idx,
                        "error": f"Block #{block_idx} previous_hash does not match Block #{prev['block_index']} hash.",
                        "message": f"Hash linkage broken between Block #{prev['block_index']} and Block #{block_idx}."
                    }

            # 3. Verify data payload integrity
            raw_data = current.get("data_json")
            if not raw_data or (isinstance(raw_data, str) and not raw_data.strip()):
                return {
                    "is_valid": False,
                    "total_blocks": total_blocks,
                    "valid_blocks": valid_blocks,
                    "invalid_blocks": total_blocks - valid_blocks,
                    "tampered_block_index": block_idx,
                    "error": f"Block #{block_idx} payload is empty or missing.",
                    "message": f"Data corruption detected: Block #{block_idx} has empty data payload."
                }

            try:
                parsed_data = json.loads(raw_data) if isinstance(raw_data, str) else raw_data
                if not isinstance(parsed_data, (dict, list)):
                    raise ValueError("Payload must be a JSON object or array")
            except Exception as e:
                return {
                    "is_valid": False,
                    "total_blocks": total_blocks,
                    "valid_blocks": valid_blocks,
                    "invalid_blocks": total_blocks - valid_blocks,
                    "tampered_block_index": block_idx,
                    "error": f"Block #{block_idx} payload is malformed JSON: {str(e)}",
                    "message": f"Data corruption detected: Block #{block_idx} payload could not be parsed."
                }

            # 4. Verify recalculated hash
            data_str = json.dumps(parsed_data, sort_keys=True)
            recalculated = self.calculate_hash(
                block_idx,
                current["timestamp"],
                data_str,
                current["previous_hash"],
                current["nonce"]
            )

            if current["block_hash"] != recalculated:
                # Also test raw data string representation
                raw_recalculated = self.calculate_hash(
                    block_idx,
                    current["timestamp"],
                    raw_data if isinstance(raw_data, str) else data_str,
                    current["previous_hash"],
                    current["nonce"]
                )
                if current["block_hash"] != raw_recalculated:
                    return {
                        "is_valid": False,
                        "total_blocks": total_blocks,
                        "valid_blocks": valid_blocks,
                        "invalid_blocks": total_blocks - valid_blocks,
                        "tampered_block_index": block_idx,
                        "error": f"Block #{block_idx} hash is invalid (stored: {current['block_hash'][:16]}..., calculated: {recalculated[:16]}...).",
                        "message": f"Cryptographic checksum failure at Block #{block_idx}. Data or header has been tampered."
                    }

            # 5. Verify Proof-of-Work difficulty
            if not current["block_hash"].startswith(target_prefix):
                return {
                    "is_valid": False,
                    "total_blocks": total_blocks,
                    "valid_blocks": valid_blocks,
                    "invalid_blocks": total_blocks - valid_blocks,
                    "tampered_block_index": block_idx,
                    "error": f"Block #{block_idx} does not meet Proof of Work difficulty requirement.",
                    "message": f"Proof of Work failure: Block #{block_idx} hash does not start with '{target_prefix}'."
                }

            valid_blocks += 1

        return {
            "is_valid": True,
            "total_blocks": total_blocks,
            "valid_blocks": valid_blocks,
            "invalid_blocks": 0,
            "tampered_block_index": None,
            "error": None,
            "message": f"Blockchain integrity fully verified. All {total_blocks} blocks cryptographically valid."
        }

    def simulate_tampering(self, block_index=1):
        """
        Demonstration utility: Simulates an unauthorized database alteration
        by tampering with a block's payload to test detection.
        Safely saves original block metadata into blockchain_tamper_backups
        to allow genuine restoration without mutating user crop analyses.
        """
        conn = self._get_connection()
        self._ensure_backup_table(conn)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM blockchain_blocks WHERE block_index = ?", (block_index,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            return False, f"Block #{block_index} does not exist."

        block_data = dict(row)

        # Only backup if not already tampered and not already backed up
        cursor.execute("SELECT COUNT(*) FROM blockchain_tamper_backups WHERE block_index = ?", (block_index,))
        backup_exists = cursor.fetchone()[0] > 0

        is_already_tampered = False
        try:
            p = json.loads(block_data["data_json"])
            if isinstance(p, dict) and (p.get("tampered") or "malicious_modification" in p):
                is_already_tampered = True
        except Exception:
            pass

        if not backup_exists and not is_already_tampered:
            cursor.execute("""
                INSERT OR REPLACE INTO blockchain_tamper_backups 
                (block_index, original_data_json, original_hash, original_nonce, timestamp)
                VALUES (?, ?, ?, ?, ?)
            """, (block_index, block_data["data_json"], block_data["block_hash"], block_data["nonce"], block_data["timestamp"]))

        # Alter the data payload maliciously
        altered_data = {"malicious_modification": "Altered diagnosis to bypass alert", "tampered": True}
        data_str = json.dumps(altered_data, sort_keys=True)
        cursor.execute("""
            UPDATE blockchain_blocks 
            SET data_json = ? 
            WHERE block_index = ?
        """, (data_str, block_index))
        conn.commit()
        conn.close()
        return True, f"Block #{block_index} payload has been altered for tamper detection demonstration."

    def repair_chain(self):
        """
        Restores chain integrity after simulated tampering:
        1. Restores authentic payload from blockchain_tamper_backups or legitimate crop_analyses records.
        2. Refuses to accept unbacked/corrupted tampering (fails safely).
        3. Sequentially recalculates previous-hash links and re-mines nonces to satisfy Proof-of-Work.
        4. Re-verifies ledger integrity post-restoration.
        """
        conn = self._get_connection()
        self._ensure_backup_table(conn)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM blockchain_blocks ORDER BY block_index ASC;")
        rows = cursor.fetchall()

        if not rows:
            conn.close()
            return False

        target_prefix = "0" * self.difficulty
        prev_hash = "0" * 64
        restored_indices = []

        for r in rows:
            b = dict(r)
            idx = b["block_index"]
            ts = b["timestamp"]

            # Check if authentic backup exists in blockchain_tamper_backups
            cursor.execute("SELECT * FROM blockchain_tamper_backups WHERE block_index = ?", (idx,))
            backup_row = cursor.fetchone()

            # Check if block is marked tampered or malformed
            is_tampered_payload = False
            try:
                parsed = json.loads(b["data_json"])
                if isinstance(parsed, dict) and (parsed.get("tampered") or "malicious_modification" in parsed):
                    is_tampered_payload = True
            except Exception:
                is_tampered_payload = True

            # Determine authentic payload
            if backup_row:
                data_str = backup_row["original_data_json"]
                restored_indices.append(idx)
            elif is_tampered_payload:
                # Attempt to recover from crop_analyses
                cursor.execute("SELECT * FROM crop_analyses WHERE blockchain_block_index = ?", (idx,))
                analysis_row = cursor.fetchone()
                if analysis_row:
                    a = dict(analysis_row)
                    recovered_payload = {
                        "analysis_id": a["id"],
                        "crop_type": a["crop_type"],
                        "predicted_class": a["predicted_class"],
                        "confidence": float(a["confidence"]),
                        "yield_impact_pct": float(a["yield_impact_pct"] or 0.0),
                        "image_sha256": "N/A",
                        "user_id": a["user_id"] or "anonymous"
                    }
                    data_str = json.dumps(recovered_payload, sort_keys=True)
                else:
                    # Unbacked/corrupted tampering: fail safely without cementing bad data
                    conn.rollback()
                    conn.close()
                    return False
            else:
                try:
                    parsed = json.loads(b["data_json"])
                    data_str = json.dumps(parsed, sort_keys=True)
                except Exception:
                    data_str = b["data_json"]

            # Check if block hash or previous hash needs re-mining
            calc_hash = self.calculate_hash(idx, ts, data_str, prev_hash, b["nonce"])
            needs_mining = (
                b["previous_hash"] != prev_hash or
                b["block_hash"] != calc_hash or
                not b["block_hash"].startswith(target_prefix) or
                backup_row is not None or
                is_tampered_payload
            )

            if needs_mining:
                nonce = 0
                new_hash = self.calculate_hash(idx, ts, data_str, prev_hash, nonce)
                while not new_hash.startswith(target_prefix):
                    nonce += 1
                    new_hash = self.calculate_hash(idx, ts, data_str, prev_hash, nonce)

                cursor.execute("""
                    UPDATE blockchain_blocks 
                    SET data_json = ?, previous_hash = ?, block_hash = ?, nonce = ?
                    WHERE block_index = ?
                """, (data_str, prev_hash, new_hash, nonce, idx))

                # Update crop_analyses blockchain_hash if linked
                cursor.execute("""
                    UPDATE crop_analyses 
                    SET blockchain_hash = ? 
                    WHERE blockchain_block_index = ?
                """, (new_hash, idx))
                prev_hash = new_hash
            else:
                prev_hash = b["block_hash"]

        # Clean up restored tamper backup records
        for ridx in restored_indices:
            cursor.execute("DELETE FROM blockchain_tamper_backups WHERE block_index = ?", (ridx,))

        conn.commit()
        conn.close()

        # Final verification check post-restoration
        verification = self.verify_chain_integrity()
        return bool(verification["is_valid"])

_blockchain_instance = None

def get_blockchain_service(db_path=None):
    global _blockchain_instance
    if db_path:
        return BlockchainService(db_path=db_path)

    # 1. Check Flask current_app
    try:
        from flask import current_app
        if current_app and current_app.config.get("DATABASE_PATH"):
            app_db = current_app.config["DATABASE_PATH"]
            if _blockchain_instance is None or _blockchain_instance.db_path != app_db:
                _blockchain_instance = BlockchainService(db_path=app_db)
            return _blockchain_instance
    except Exception:
        pass

    # 2. Check os.environ
    env_db = os.environ.get("DATABASE_PATH")
    if env_db and os.path.exists(os.path.dirname(os.path.abspath(env_db))):
        if _blockchain_instance is None or _blockchain_instance.db_path != env_db:
            _blockchain_instance = BlockchainService(db_path=env_db)
        return _blockchain_instance

    # 3. Default to Config.DATABASE_PATH
    default_db = Config.DATABASE_PATH
    if (
        _blockchain_instance is None or 
        _blockchain_instance.db_path != default_db or 
        not os.path.exists(os.path.dirname(os.path.abspath(_blockchain_instance.db_path)))
    ):
        _blockchain_instance = BlockchainService(db_path=default_db)
    return _blockchain_instance
