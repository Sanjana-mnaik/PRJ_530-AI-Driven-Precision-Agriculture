import pytest
import os
import json
from database.init_db import init_database
from backend.app.services.blockchain_service import BlockchainService

@pytest.fixture
def bc_service(tmp_path):
    db_file = os.path.join(tmp_path, "bc_test.db")
    init_database(db_file)
    return BlockchainService(db_path=db_file)

def test_genesis_block_initialization(bc_service):
    blocks = bc_service.get_all_blocks()
    assert len(blocks) >= 1
    genesis = blocks[0]
    assert genesis["block_index"] == 0
    assert genesis["previous_hash"] == "0" * 64
    assert len(genesis["block_hash"]) == 64

def test_mine_block_and_chain_linkage(bc_service):
    data = {
        "analysis_id": "test-uuid-1234",
        "crop_type": "Tomato",
        "predicted_class": "Tomato___healthy",
        "confidence": 98.5
    }
    mined = bc_service.mine_block(data)
    assert mined["block_index"] == 1
    assert mined["previous_hash"] == bc_service.get_all_blocks()[0]["block_hash"]
    assert mined["block_hash"].startswith("00")  # Proof of Work difficulty 2

    # Verification should pass
    verification = bc_service.verify_chain_integrity()
    assert verification["is_valid"] is True
    assert verification["total_blocks"] == 2

def test_tamper_detection_and_repair(bc_service):
    # Mine block 1
    bc_service.mine_block({"message": "Diagnostic Record 1"})
    
    # Tamper with block 1
    tampered, msg = bc_service.simulate_tampering(block_index=1)
    assert tampered is True

    # Verification must catch the tamper
    verification = bc_service.verify_chain_integrity()
    assert verification["is_valid"] is False
    assert "tampered_block_index" in verification
    assert verification["tampered_block_index"] == 1

    # Repair chain
    repaired = bc_service.repair_chain()
    assert repaired is True

    # Re-verify after repair
    after_repair = bc_service.verify_chain_integrity()
    assert after_repair["is_valid"] is True
