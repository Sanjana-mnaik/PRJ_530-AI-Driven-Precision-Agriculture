import pytest
import os
import json
import sqlite3
from database.init_db import init_database
from backend.app.services.blockchain_service import BlockchainService
from backend.app import create_app

@pytest.fixture
def bc_env(tmp_path):
    """Provides isolated BlockchainService with fresh database and seeded Genesis block."""
    db_file = os.path.join(tmp_path, "bc_test.db")
    init_database(db_file)
    service = BlockchainService(db_path=db_file)
    return service, db_file

# Scenario 1: Valid blockchain passes verification
def test_valid_blockchain_passes_verification(bc_env):
    service, _ = bc_env
    # Genesis block exists and is valid
    res_gen = service.verify_chain_integrity()
    assert res_gen["is_valid"] is True
    assert res_gen["total_blocks"] == 1
    assert res_gen["valid_blocks"] == 1
    assert res_gen["invalid_blocks"] == 0

    # Mine block 1 and block 2
    b1 = service.mine_block({"crop": "Tomato", "disease": "healthy", "val": 100})
    b2 = service.mine_block({"crop": "Corn", "disease": "Common_rust", "val": 85})

    res = service.verify_chain_integrity()
    assert res["is_valid"] is True
    assert res["total_blocks"] == 3
    assert res["valid_blocks"] == 3
    assert res["invalid_blocks"] == 0
    assert res["tampered_block_index"] is None
    assert "cryptographically valid" in res["message"]

# Scenario 2: Modified block payload is detected
def test_modified_block_payload_detected(bc_env):
    service, db_file = bc_env
    service.mine_block({"crop": "Tomato", "val": 10})

    # Tamper block 1 payload directly
    conn = sqlite3.connect(db_file)
    conn.execute("UPDATE blockchain_blocks SET data_json = '{\"crop\":\"Tampered\"}' WHERE block_index = 1")
    conn.commit()
    conn.close()

    res = service.verify_chain_integrity()
    assert res["is_valid"] is False
    assert res["tampered_block_index"] == 1
    assert res["valid_blocks"] == 1
    assert res["invalid_blocks"] == 1
    assert "hash is invalid" in res["error"]

# Scenario 3: Modified stored hash is detected
def test_modified_stored_hash_detected(bc_env):
    service, db_file = bc_env
    service.mine_block({"crop": "Tomato", "val": 20})

    # Alter stored block_hash to an invalid hash
    fake_hash = "00deadbeef" + "0" * 54
    conn = sqlite3.connect(db_file)
    conn.execute("UPDATE blockchain_blocks SET block_hash = ? WHERE block_index = 1", (fake_hash,))
    conn.commit()
    conn.close()

    res = service.verify_chain_integrity()
    assert res["is_valid"] is False
    assert res["tampered_block_index"] == 1
    assert "hash is invalid" in res["error"]

# Scenario 4: Broken previous-hash linkage is detected
def test_broken_previous_hash_linkage_detected(bc_env):
    service, db_file = bc_env
    service.mine_block({"block": 1})
    service.mine_block({"block": 2})

    # Break previous_hash of block 2
    broken_prev = "00ffffffff" + "0" * 54
    conn = sqlite3.connect(db_file)
    conn.execute("UPDATE blockchain_blocks SET previous_hash = ? WHERE block_index = 2", (broken_prev,))
    conn.commit()
    conn.close()

    res = service.verify_chain_integrity()
    assert res["is_valid"] is False
    assert res["tampered_block_index"] == 2
    assert "previous_hash does not match" in res["error"]

# Scenario 5: Invalid block index is detected
def test_invalid_block_index_detected(bc_env):
    service, db_file = bc_env
    service.mine_block({"block": 1})

    # Change block_index 1 to 3 (creating a gap)
    conn = sqlite3.connect(db_file)
    conn.execute("UPDATE blockchain_blocks SET block_index = 3 WHERE block_index = 1")
    conn.commit()
    conn.close()

    res = service.verify_chain_integrity()
    assert res["is_valid"] is False
    assert "Block index mismatch" in res["error"]

# Scenario 6: Invalid Proof-of-Work is detected
def test_invalid_proof_of_work_detected(bc_env):
    service, db_file = bc_env
    service.mine_block({"block": 1})

    # Compute a valid SHA-256 that does NOT start with target_prefix "00"
    conn = sqlite3.connect(db_file)
    r = conn.execute("SELECT * FROM blockchain_blocks WHERE block_index = 1").fetchone()
    # Find a nonce that produces non-00 hash
    nonce = 0
    while True:
        h = service.calculate_hash(r[0], r[1], r[2], r[3], nonce)
        if not h.startswith("00"):
            break
        nonce += 1
    conn.execute("UPDATE blockchain_blocks SET nonce = ?, block_hash = ? WHERE block_index = 1", (nonce, h))
    conn.commit()
    conn.close()

    res = service.verify_chain_integrity()
    assert res["is_valid"] is False
    assert res["tampered_block_index"] == 1
    assert "Proof of Work difficulty" in res["error"]

# Scenario 7: Genesis block tampering is detected
def test_genesis_block_tampering_detected(bc_env):
    service, db_file = bc_env

    # 1. Tamper genesis data
    conn = sqlite3.connect(db_file)
    conn.execute("UPDATE blockchain_blocks SET data_json = '{\"tampered\": true}' WHERE block_index = 0")
    conn.commit()
    conn.close()

    res = service.verify_chain_integrity()
    assert res["is_valid"] is False
    assert res["tampered_block_index"] == 0

    # 2. Tamper genesis previous_hash (must be 64 zeros)
    conn = sqlite3.connect(db_file)
    conn.execute("UPDATE blockchain_blocks SET previous_hash = '1' || substr(previous_hash, 2) WHERE block_index = 0")
    conn.commit()
    conn.close()

    res2 = service.verify_chain_integrity()
    assert res2["is_valid"] is False
    assert res2["tampered_block_index"] == 0
    assert "Genesis block previous_hash must be 64 zeros" in res2["error"]

# Scenario 8: Original payload is restored correctly from authentic backup
def test_original_payload_restored_from_backup(bc_env):
    service, db_file = bc_env
    original_data = {"record": "Soil Test #42", "ph": 6.5, "status": "optimal"}
    service.mine_block(original_data)

    # Use simulate_tampering
    ok, msg = service.simulate_tampering(block_index=1)
    assert ok is True

    # Tampered block must now have altered payload
    b1_tampered = service.get_all_blocks()[1]
    assert b1_tampered["data"].get("tampered") is True
    assert "Altered diagnosis" in b1_tampered["data"]["malicious_modification"]

    # Integrity verification must fail
    res_tampered = service.verify_chain_integrity()
    assert res_tampered["is_valid"] is False
    assert res_tampered["tampered_block_index"] == 1

    # Perform genuine restoration
    repaired = service.repair_chain()
    assert repaired is True

    # Block 1 must now have its EXACT ORIGINAL payload restored
    b1_restored = service.get_all_blocks()[1]
    assert b1_restored["data"] == original_data
    assert "tampered" not in b1_restored["data"]

# Scenario 9: Restored chain passes complete verification
def test_restored_chain_passes_complete_verification(bc_env):
    service, _ = bc_env
    service.mine_block({"id": 1, "note": "alpha"})
    service.mine_block({"id": 2, "note": "beta"})

    service.simulate_tampering(block_index=1)
    assert service.verify_chain_integrity()["is_valid"] is False

    repaired = service.repair_chain()
    assert repaired is True

    res = service.verify_chain_integrity()
    assert res["is_valid"] is True
    assert res["total_blocks"] == 3
    assert res["valid_blocks"] == 3
    assert res["invalid_blocks"] == 0
    assert res["tampered_block_index"] is None

# Scenario 10: API verification endpoint returns appropriate HTTP status and JSON
def test_api_verification_endpoint_status_and_json(tmp_path):
    db_file = os.path.join(tmp_path, "api_test.db")
    init_database(db_file)
    old_env = os.environ.get("DATABASE_PATH")
    try:
        os.environ["DATABASE_PATH"] = db_file
        
        app = create_app()
        app.config["TESTING"] = True
        app.config["DATABASE_PATH"] = db_file

        with app.test_client() as client:
            # Initial chain is valid -> 200 OK
            resp = client.get("/api/blockchain/verify")
            assert resp.status_code == 200
            data = resp.get_json()
            assert data["is_valid"] is True
            assert data["total_blocks"] >= 1
            assert "valid_blocks" in data
            assert "invalid_blocks" in data

            # Tamper chain via service
            bc = BlockchainService(db_path=db_file)
            bc.mine_block({"test": "data"})
            bc.simulate_tampering(block_index=1)

            # Verification endpoint must now return 400 Bad Request
            resp_tampered = client.get("/api/blockchain/verify")
            assert resp_tampered.status_code == 400
            data_tampered = resp_tampered.get_json()
            assert data_tampered["is_valid"] is False
            assert data_tampered["tampered_block_index"] == 1
            assert "error" in data_tampered
    finally:
        import backend.app.services.blockchain_service as bcs
        bcs._blockchain_instance = None
        if old_env is not None:
            os.environ["DATABASE_PATH"] = old_env
        else:
            os.environ.pop("DATABASE_PATH", None)

# Scenario 11: Corrupted/unbacked tampering fails safely without accepting bad data
def test_unbacked_tampering_fails_safely(bc_env):
    service, db_file = bc_env
    service.mine_block({"legit": "data"})

    # Malicious injection without using simulate_tampering and no crop_analyses record
    conn = sqlite3.connect(db_file)
    conn.execute("UPDATE blockchain_blocks SET data_json = '{\"tampered\": true, \"unauthorized\": 999}' WHERE block_index = 1")
    conn.commit()
    conn.close()

    # Chain must be invalid
    assert service.verify_chain_integrity()["is_valid"] is False

    # repair_chain must refuse to cement unbacked altered payload
    repaired = service.repair_chain()
    assert repaired is False

    # Chain remains recognized as invalid
    after = service.verify_chain_integrity()
    assert after["is_valid"] is False

# Scenario 12: User crop-analyses records remain untouched
def test_user_crop_analyses_records_remain_untouched(bc_env):
    service, db_file = bc_env

    # Insert a user crop analysis record
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO crop_analyses (
            id, crop_type, predicted_class, confidence, yield_impact_pct,
            image_filename, original_filename, disease_status, health_category, model_version
        ) VALUES (
            'test-analysis-101', 'Tomato', 'Tomato___healthy', 99.4, 0.0,
            'leaf101.jpg', 'leaf.jpg', 'healthy', 'Healthy', 'v2'
        )
    """)
    conn.commit()
    conn.close()

    # Record analysis on blockchain
    mined = service.record_analysis(
        analysis_id='test-analysis-101',
        crop_type='Tomato',
        predicted_class='Tomato___healthy',
        confidence=99.4,
        yield_impact_pct=0.0,
        image_path='nonexistent_dummy.jpg',
        user_id='farmer-bob'
    )
    b_idx = mined["block_index"]

    # Read original analysis record before tampering
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    orig_analysis = dict(conn.execute("SELECT * FROM crop_analyses WHERE id = 'test-analysis-101'").fetchone())
    conn.close()

    # Simulate tampering on block
    service.simulate_tampering(block_index=b_idx)

    # User analysis in crop_analyses MUST NOT be mutated by simulate_tampering
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    during_analysis = dict(conn.execute("SELECT * FROM crop_analyses WHERE id = 'test-analysis-101'").fetchone())
    conn.close()

    assert orig_analysis["predicted_class"] == during_analysis["predicted_class"]
    assert orig_analysis["confidence"] == during_analysis["confidence"]
    assert orig_analysis["yield_impact_pct"] == during_analysis["yield_impact_pct"]
    assert orig_analysis["crop_type"] == during_analysis["crop_type"]

    # Restore chain
    assert service.repair_chain() is True

    # After restoration, crop_analyses diagnosis must still remain intact
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    after_analysis = dict(conn.execute("SELECT * FROM crop_analyses WHERE id = 'test-analysis-101'").fetchone())
    conn.close()

    assert after_analysis["predicted_class"] == orig_analysis["predicted_class"]
    assert after_analysis["confidence"] == orig_analysis["confidence"]
    assert after_analysis["id"] == orig_analysis["id"]
