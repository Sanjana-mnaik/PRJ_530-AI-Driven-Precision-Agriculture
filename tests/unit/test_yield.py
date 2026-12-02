import pytest
from backend.app.services.yield_service import calculate_yield_analysis

def test_healthy_crop_yield_impact():
    prediction = {"is_healthy": True, "predicted_class": "Tomato___healthy", "confidence": 95.0}
    inputs = {"crop_type": "Tomato", "growth_stage": "Vegetative", "temperature": 24, "rainfall": 100}
    result = calculate_yield_analysis(prediction, inputs)
    
    assert result["yield_impact_pct"] < 5.0
    assert "Minimal" in result["yield_risk_level"] or "Low" in result["yield_risk_level"]

def test_diseased_crop_yield_impact():
    prediction = {"is_healthy": False, "predicted_class": "Tomato___Late_blight", "confidence": 90.0}
    inputs = {"crop_type": "Tomato", "growth_stage": "Flowering Stage", "temperature": 35.0, "rainfall": 280.0}
    result = calculate_yield_analysis(prediction, inputs)
    
    assert result["yield_impact_pct"] > 20.0
    assert "High" in result["yield_risk_level"] or "Severe" in result["yield_risk_level"]
    assert "estimated_yield_loss_range" in result

def test_avi_boundary_thresholds_and_breakdown():
    """Verify exact AVI mathematical risk boundaries and component structure on 0-100 scale."""
    # 1. Minimal Vulnerability (< 12.0)
    pred_healthy = {"is_healthy": True, "predicted_class": "Tomato___healthy", "confidence": 98.0}
    inputs_benign = {"crop_type": "Tomato", "growth_stage": "Vegetative", "temperature": 25.0, "rainfall": 100.0, "irrigation": "Drip"}
    res_minimal = calculate_yield_analysis(pred_healthy, inputs_benign)
    assert res_minimal["vulnerability_index"] < 12.0
    assert "Minimal Vulnerability (Low Risk)" == res_minimal["yield_risk_level"]
    assert "Minimal foliar vulnerability" in res_minimal["estimated_yield_loss_range"]

    # Check breakdown dictionary
    breakdown = res_minimal["component_breakdown"]
    assert "pathogen_severity_potential" in breakdown
    assert "stage_multiplier" in breakdown
    assert "microclimate_stress" in breakdown
    assert "lesion_severity_stress" in breakdown
    assert "management_mitigation" in breakdown

    # 2. Moderate Vulnerability (12.0 <= AVI < 25.0)
    pred_moderate = {"is_healthy": False, "predicted_class": "Tomato___Early_blight", "confidence": 70.0}
    inputs_moderate = {"crop_type": "Tomato", "growth_stage": "Maturation", "temperature": 24.0, "rainfall": 100.0, "irrigation": "Drip"}
    res_mod = calculate_yield_analysis(pred_moderate, inputs_moderate)
    assert 12.0 <= res_mod["vulnerability_index"] < 25.0
    assert "Moderate Vulnerability (Active Monitoring Advised)" == res_mod["yield_risk_level"]
    assert "Moderate foliar vulnerability" in res_mod["estimated_yield_loss_range"]

    # 3. High Vulnerability (25.0 <= AVI < 45.0)
    pred_high = {"is_healthy": False, "predicted_class": "Tomato___Late_blight", "confidence": 62.35}
    inputs_high = {"crop_type": "Tomato", "growth_stage": "Vegetative", "temperature": 25.0, "rainfall": 100.0}
    res_high = calculate_yield_analysis(pred_high, inputs_high)
    assert 25.0 <= res_high["vulnerability_index"] < 45.0
    assert "High Vulnerability (Targeted Intervention Warranted)" == res_high["yield_risk_level"]
    assert "High foliar vulnerability" in res_high["estimated_yield_loss_range"]

    # 4. Severe Vulnerability (>= 45.0)
    pred_severe = {"is_healthy": False, "predicted_class": "Tomato___Late_blight", "confidence": 99.0}
    inputs_severe = {"crop_type": "Tomato", "growth_stage": "Flowering Stage", "temperature": 36.0, "rainfall": 280.0, "irrigation": "Sprinkler"}
    res_severe = calculate_yield_analysis(pred_severe, inputs_severe)
    assert res_severe["vulnerability_index"] >= 45.0
    assert "Severe Vulnerability (Urgent Crop Protection Required)" == res_severe["yield_risk_level"]
    assert "Severe foliar vulnerability" in res_severe["estimated_yield_loss_range"]

def test_avi_extreme_and_boundary_scenarios():
    """Verify boundary clamping, uncertainty bounds, and environmental double-counting protection."""
    # Maximum stress scenario (clipped to <= 100.0)
    pred_worst = {
        "is_healthy": False,
        "predicted_class": "Tomato___Late_blight",
        "confidence": 100.0,
        "quality_diagnostics": {"necrotic_ratio": 0.35}
    }
    inputs_worst = {
        "crop_type": "Tomato",
        "growth_stage": "Flowering Stage",
        "temperature": 40.0,
        "rainfall": 300.0,
        "humidity": 95.0,
        "soil_type": "Clay",
        "irrigation": "Sprinkler"
    }
    res_worst = calculate_yield_analysis(pred_worst, inputs_worst)
    assert res_worst["vulnerability_index"] <= 100.0
    assert res_worst["vulnerability_index"] >= 65.0
    assert res_worst["yield_risk_level"] == "Severe Vulnerability (Urgent Crop Protection Required)"

    # Uncertain prediction scenario (capped at 15-35 moderate exploratory band)
    pred_uncertain = {
        "is_healthy": False,
        "is_uncertain": True,
        "predicted_class": "Tomato___Late_blight",
        "confidence": 35.0
    }
    inputs_stress = {"temperature": 35.0, "rainfall": 250.0}
    res_unc = calculate_yield_analysis(pred_uncertain, inputs_stress)
    assert 15.0 <= res_unc["vulnerability_index"] <= 35.0
