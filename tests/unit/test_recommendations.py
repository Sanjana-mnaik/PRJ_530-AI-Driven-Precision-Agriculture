import pytest
from backend.app.services.decision_service import generate_decision_support

def test_structured_disease_recommendations():
    prediction = {
        "predicted_class": "Tomato___Early_blight",
        "disease_status": "Early Blight",
        "confidence": 92.5,
        "is_healthy": False,
        "is_uncertain": False,
        "crop_conflict": False
    }
    yield_analysis = {
        "yield_impact_pct": 28.0,
        "yield_risk_level": "High Vulnerability",
        "estimated_yield_loss_range": "20% - 38%"
    }
    inputs = {
        "crop_type": "Tomato",
        "growth_stage": "Flowering Stage",
        "temperature": 27.0,
        "rainfall": 150.0
    }

    result = generate_decision_support(prediction, yield_analysis, inputs)

    # Core keys
    assert "summary" in result
    assert "immediate_actions" in result
    assert "cultural_practices" in result
    assert "nutrient_guidance" in result
    assert "chemical_guidance" in result
    assert "extension_escalation" in result
    assert "authoritative_references" in result
    assert "notice" in result
    assert "image_quality" in result
    assert "environmental_and_irrigation" in result
    assert "growth_stage_advice" in result
    assert "follow_up_monitoring" in result

    # Structured details
    assert result["crop"] == "Tomato"
    assert "Alternaria" in result["causal_agent"]
    assert len(result["typical_symptoms"]) > 0
    assert len(result["cultural_practices"]) > 0
    assert len(result["biological_options"]) > 0
    assert len(result["environmental_and_irrigation"]) > 0
    assert len(result["growth_stage_advice"]) > 0
    assert len(result["follow_up_monitoring"]) > 0
    assert isinstance(result["image_quality"], dict)

    # PPE & chemical safety
    chem = result["chemical_guidance"]
    assert "safety_and_ppe" in chem
    assert "gloves" in chem["safety_and_ppe"].lower()
    assert "label_compliance" in chem

    # Extension escalation triggers
    assert len(result["extension_escalation"]) > 0

def test_uncertain_prediction_safeguard():
    """Uncertain predictions must never recommend unverified chemical spraying."""
    prediction = {
        "predicted_class": "Unknown___pathology",
        "disease_status": "Uncertain",
        "confidence": 38.0,
        "is_healthy": False,
        "is_uncertain": True,
        "crop_conflict": False
    }
    yield_analysis = {
        "yield_impact_pct": 15.0,
        "yield_risk_level": "Moderate",
        "estimated_yield_loss_range": "Uncertain"
    }
    inputs = {"crop_type": "Tomato", "growth_stage": "Vegetative"}

    result = generate_decision_support(prediction, yield_analysis, inputs)

    # Immediate actions must advise caution
    actions_text = " ".join(result["immediate_actions"]).lower()
    assert "avoid premature chemical" in actions_text or "do not apply" in actions_text
    assert "extension officer" in actions_text or "kvk" in actions_text

def test_crop_conflict_warning_in_advisory():
    """When crop conflict is present, advisory summary must highlight the mismatch."""
    prediction = {
        "predicted_class": "Tomato___healthy",
        "disease_status": "Healthy Foliage",
        "confidence": 95.0,
        "is_healthy": True,
        "is_uncertain": False,
        "crop_conflict": True,
        "conflict_warning": "Crop Selection Notice: You selected 'Corn', but AI detected 'Tomato'."
    }
    yield_analysis = {"yield_impact_pct": 0.0, "yield_risk_level": "Minimal"}
    inputs = {"crop_type": "Corn", "growth_stage": "Vegetative"}

    result = generate_decision_support(prediction, yield_analysis, inputs)
    assert result["crop_conflict_warning"] is not None
    assert "Corn" in result["summary"]
    assert "Tomato" in result["summary"]

def test_crop_conflict_chemical_suppression_and_candidate_display():
    """
    REGRESSION TEST:
    When a crop conflict occurs (e.g. Potato selected, but Grape - Black rot detected),
    disease-specific chemical prescriptions for the foreign crop MUST be suppressed,
    safety hold must be asserted, and candidate diagnosis within the selected crop
    must be presented as a candidate only.
    """
    prediction = {
        "predicted_class": "Grape___Black_rot",
        "disease_status": "Grape - Black rot",
        "confidence": 98.2,
        "is_healthy": False,
        "is_uncertain": False,
        "crop_conflict": True,
        "conflict_warning": "Crop Selection Notice: You selected 'Potato', but AI detected 'Grape'.",
        "selected_crop_candidate": {
            "crop": "Potato",
            "class": "Potato___Early_blight",
            "raw_confidence": 0.02,
            "note": "Best candidate if the plant is indeed Potato"
        }
    }
    yield_analysis = {
        "yield_impact_pct": 32.0,
        "yield_risk_level": "High Vulnerability",
        "estimated_yield_loss_range": "20% - 38%"
    }
    inputs = {
        "crop_type": "Potato",
        "growth_stage": "Tubers Bulking",
        "temperature": 24.0,
        "rainfall": 110.0
    }

    result = generate_decision_support(prediction, yield_analysis, inputs)

    # 1. Chemical guidance MUST be suppressed
    chem = result["chemical_guidance"]
    assert "SUPPRESSED" in chem["advisory_threshold"]
    assert "Withheld" in chem["active_ingredients_reference"]
    assert "strictly prohibited" in chem["label_compliance"]

    # 2. Biological guidance MUST be suppressed
    assert "withheld" in result["biological_options"][0].lower()

    # 3. Immediate actions MUST contain safety hold
    actions_text = " ".join(result["immediate_actions"])
    assert "CROP MISMATCH SAFETY HOLD" in actions_text
    assert "MUST NOT be applied" in actions_text
    assert "Do NOT apply synthetic pesticides" in actions_text

    # 4. Candidate diagnosis must be displayed as unconfirmed candidate
    assert "Candidate diagnosis within selected crop 'Potato'" in actions_text
    assert "Potato - Early blight" in actions_text
    assert "unconfirmed candidate evaluation" in actions_text

    # 5. Selected crop candidate preserved in returned dictionary
    assert result["selected_crop_candidate"] is not None
    assert result["selected_crop_candidate"]["class"] == "Potato___Early_blight"

