"""
KrishiAI — Agronomic Decision Support Service
Provides evidence-based agronomic guidance, cultural sanitation practices,
biological solutions, chemical safety advisories with mandatory PPE, and
agricultural extension officer escalation criteria from a structured knowledge base.
"""

import os
import json
from backend.app.config.config import Config

_ADVISORIES_CACHE = None

def _load_advisories():
    """Loads and caches structured crop advisories from JSON repository."""
    global _ADVISORIES_CACHE
    if _ADVISORIES_CACHE is None:
        json_path = os.path.join(Config.PROJECT_ROOT, "ai", "recommendations", "crop_advisories.json")
        if os.path.exists(json_path):
            with open(json_path, "r", encoding="utf-8") as f:
                _ADVISORIES_CACHE = json.load(f)
        else:
            _ADVISORIES_CACHE = {}
    return _ADVISORIES_CACHE


def generate_decision_support(prediction, yield_analysis, agricultural_inputs):
    """
    Generate actionable agronomic decision-support advice based on AI findings,
    structured advisory repository, and field microclimate parameters.
    
    Args:
        prediction: dict containing predicted_class, confidence, is_healthy, is_uncertain, crop_conflict
        yield_analysis: dict containing yield_impact_pct, yield_risk_level, estimated_yield_loss_range
        agricultural_inputs: dict containing crop_type, growth_stage, soil_type, temperature, rainfall, irrigation, fertilizer
    Returns:
        Structured dictionary compatible with existing web views and detailed research reports.
    """
    advisories = _load_advisories()
    predicted_class = prediction.get("predicted_class", "")
    is_healthy = prediction.get("is_healthy", False)
    is_uncertain = prediction.get("is_uncertain", False)
    crop_conflict = prediction.get("crop_conflict", False)
    user_crop = agricultural_inputs.get("crop_type", "Crop")

    # Select advisory entry
    if is_uncertain and "general_uncertain" in advisories:
        advisory_entry = advisories.get("general_uncertain")
    elif predicted_class in advisories:
        advisory_entry = advisories.get(predicted_class)
    else:
        advisory_entry = advisories.get("general_uncertain", {})

    # Extract structured fields
    crop_display = advisory_entry.get("crop", user_crop)
    disease_name = advisory_entry.get("disease_name", prediction.get("disease_status", "Diagnostic Evaluation"))
    causal_agent = advisory_entry.get("causal_agent", "N/A")
    typical_symptoms = advisory_entry.get("typical_symptoms", [])
    diagnostic_limitations = advisory_entry.get("diagnostic_limitations", "")
    cultural_practices = list(advisory_entry.get("cultural_and_sanitation", []))
    biological_options = list(advisory_entry.get("biological_options", []))
    chem = advisory_entry.get("chemical_guidance", {})
    extension_escalation = list(advisory_entry.get("extension_escalation", []))
    references = list(advisory_entry.get("authoritative_references", []))

    # Check if crop conflict exists
    selected_candidate = prediction.get("selected_crop_candidate")

    # Formulate immediate actions
    immediate_actions = []
    if crop_conflict:
        immediate_actions.append(
            f"⚠️ CROP MISMATCH SAFETY HOLD: You selected '{user_crop}', but visual AI detected '{crop_display}'. "
            f"Chemical sprays formulated for '{crop_display}' MUST NOT be applied to '{user_crop}' due to phytotoxicity and regulatory label violations."
        )
        if selected_candidate:
            cand_label = selected_candidate.get('class', '').replace('___', ' - ').replace('_', ' ')
            cand_conf = selected_candidate.get('raw_confidence', 0.0)
            cand_display_conf = f">{99.9:.1f}%" if cand_conf > 99.9 else f"{cand_conf:.2f}%"
            immediate_actions.append(
                f"Candidate diagnosis within selected crop '{user_crop}': {cand_label} (Candidate probability: {cand_display_conf}). Note: This is an unconfirmed candidate evaluation, not a definitive diagnosis."
            )
        immediate_actions.append(
            "Do NOT apply synthetic pesticides until plant species and foliar symptoms are verified in-person by an agricultural extension specialist (KVK)."
        )
        # Suppress disease-specific chemical guidance for mismatched crop
        chem = {
            "advisory_threshold": "CHEMICAL PRESCRIPTION SUPPRESSED DUE TO CROP MISMATCH.",
            "active_ingredients_reference": "Withheld for farmer safety. Consult agricultural extension officer for crop-specific registered inputs.",
            "safety_and_ppe": "Do not mix or apply agrochemicals without confirming crop compatibility and verified target pathogen.",
            "label_compliance": "CIBRC/EPA statutory compliance: Applying pesticides to non-labeled crops is strictly prohibited."
        }
        # Suppress biological options targeting conflicting pathogen
        biological_options = [
            f"Foliar biocides withheld until plant identity ({user_crop} vs {crop_display}) is confirmed."
        ]
    elif is_uncertain:
        immediate_actions.append("Prediction confidence is low. Avoid premature chemical applications.")
        immediate_actions.append("Capture a clear, well-framed photograph of the leaf in daylight and resubmit.")
        immediate_actions.append("Consult an agricultural extension officer (KVK) for in-person foliar verification.")
    elif is_healthy:
        immediate_actions.append("No active foliar pathogen detected. Continue standard crop surveillance.")
        immediate_actions.append("Maintain routine scouting twice weekly during vegetative to reproductive transition.")
    else:
        if chem.get("advisory_threshold"):
            immediate_actions.append(f"Foliar Action Threshold: {chem.get('advisory_threshold')}")
        if biological_options:
            immediate_actions.append(f"Biological Option: {biological_options[0]}")
        if chem.get("active_ingredients_reference"):
            immediate_actions.append(f"Chemical Advisory: {chem.get('active_ingredients_reference')}")

    # Microclimate-specific agronomic adjustments
    try:
        rainfall = float(agricultural_inputs.get("rainfall", 100))
        if rainfall > 200:
            cultural_practices.append("High rainfall / humidity detected: Ensure field drainage channels are clear to prevent waterlogging and reduce foliar wetness duration.")
        elif rainfall < 40:
            cultural_practices.append("Dry / drought conditions: Monitor for moisture stress and avoid stress-inducing foliar treatments during peak heat.")
    except (ValueError, TypeError):
        pass

    try:
        temp = float(agricultural_inputs.get("temperature", 25))
        if temp > 33:
            cultural_practices.append("High ambient temperatures (> 33°C): Apply any approved protective sprays during early morning or late evening to prevent phytotoxicity.")
    except (ValueError, TypeError):
        pass

    # Formulate nutrient guidance based on crop health and growth stage
    growth_stage = str(agricultural_inputs.get("growth_stage", "")).lower()
    nutrient_guidance = []
    if crop_conflict:
        nutrient_guidance.append(f"Maintain balanced nutrition tailored for {user_crop} based on current soil test recommendations.")
        nutrient_guidance.append("Avoid sudden high-nitrogen top-dressing while crop health status is under verification.")
    elif is_healthy:
        nutrient_guidance.append(f"Continue scheduled fertilization appropriate for the {growth_stage or 'current'} stage.")
        nutrient_guidance.append("Ensure balanced NPK ratio and maintain adequate organic matter in soil.")
    elif "blight" in predicted_class.lower():
        nutrient_guidance.append("Avoid excessive nitrogen fertilization which creates dense, succulent canopies that favor fungal progression.")
        nutrient_guidance.append("Ensure adequate potassium and silica nutrition to reinforce leaf epidermal cell wall strength.")
    elif "rust" in predicted_class.lower():
        nutrient_guidance.append("Maintain optimal soil moisture and balanced micronutrient levels (Zinc and Magnesium).")
        nutrient_guidance.append("Avoid severe nitrogen deficiency, which can exacerbate rust susceptibility.")
    else:
        nutrient_guidance.append("Apply balanced compost and adjust fertilization based on recent soil test results.")

    # Formulate summary string
    if crop_conflict:
        summary = (
            f"Advisory for {user_crop}: Model detected foliar patterns resembling '{crop_display}' ({disease_name}). "
            f"Chemical recommendations are suppressed for safety. Review crop confirmation and candidate diagnosis below."
        )
    elif is_uncertain:
        summary = f"Health assessment for {user_crop}: Uncertain diagnostic outcome ({prediction.get('confidence', 0)}% confidence). Educational advisory provided."
    else:
        summary = f"Health assessment for {crop_display}: {disease_name} ({prediction.get('confidence', 0)}% confidence)."

    # 1. Comprehensive Crop Health Assessment
    if crop_conflict:
        crop_health_assessment = (
            f"Species Mismatch Hold: Farmer selected '{user_crop}', but visual pattern matching identifies '{crop_display}'. "
            "Definitive disease classification is held to prevent misapplication of non-target chemical treatments."
        )
    elif is_uncertain:
        crop_health_assessment = (
            f"Uncertain Diagnostic State: Statistical confidence is {prediction.get('confidence', 0):.1f}% with high entropy. "
            "Foliar patterns are ambiguous. Crop should be visually inspected by an agronomist before interventions."
        )
    elif is_healthy:
        crop_health_assessment = (
            f"Asymptomatic Canopy: {crop_display} foliage exhibits healthy coloration and intact photosynthetic tissue "
            f"({prediction.get('confidence', 0):.1f}% confidence). No active fungal or bacterial lesions detected."
        )
    else:
        crop_health_assessment = (
            f"Active Infection: Confirmed foliar pathology matching {disease_name} on {crop_display} "
            f"({prediction.get('confidence', 0):.1f}% confidence). Pathogen: {causal_agent}."
        )

    # 2. Relative Vulnerability & Yield Risk Explanation
    avi_val = yield_analysis.get("yield_impact_pct", 0.0)
    risk_lvl = yield_analysis.get("yield_risk_level", "Standard")
    vulnerability_explanation = (
        f"Agronomic Vulnerability Index (AVI): {avi_val}/100 [{risk_lvl}]. "
        f"Evaluation: {yield_analysis.get('estimated_yield_loss_range', '')} "
        "Notice: AVI is a decision-support relative foliar risk index combining pathogen potential, phenology, and microclimate. It is not an empirical harvest scale weight."
    )

    # 5. Environmental & Irrigation Recommendations
    environmental_and_irrigation = []
    try:
        temp_num = float(agricultural_inputs.get("temperature", 25))
        if temp_num > 33:
            environmental_and_irrigation.append(f"High thermal stress ({temp_num:.1f}°C): Avoid midday foliar applications to prevent phytotoxicity. Irrigate during early morning.")
        elif temp_num < 14:
            environmental_and_irrigation.append(f"Cool ambient temperature ({temp_num:.1f}°C): Prolonged dew retention favors fungal spore germination. Reduce overhead watering.")
        else:
            environmental_and_irrigation.append(f"Moderate temperature ({temp_num:.1f}°C): Favorable for crop metabolic activity and standard irrigation scheduling.")
    except (ValueError, TypeError):
        pass

    try:
        rain_num = float(agricultural_inputs.get("rainfall", 100))
        if rain_num > 200:
            environmental_and_irrigation.append(f"High precipitation ({rain_num:.0f} mm): Clear drainage ditches immediately to prevent saturated root zones and soil-borne zoospore spread.")
        elif rain_num < 40:
            environmental_and_irrigation.append(f"Moisture deficit ({rain_num:.0f} mm): Schedule supplemental irrigation to alleviate plant drought stress and maintain vascular turgor.")
        else:
            environmental_and_irrigation.append(f"Adequate moisture ({rain_num:.0f} mm): Maintain standard field moisture monitoring.")
    except (ValueError, TypeError):
        pass

    irrig_type = str(agricultural_inputs.get("irrigation", "")).lower()
    if "sprinkler" in irrig_type:
        environmental_and_irrigation.append("Irrigation Advisory: Overhead sprinklers wet the canopy and accelerate spore dispersal. Switch to drip or furrow irrigation where feasible.")
    elif "drip" in irrig_type:
        environmental_and_irrigation.append("Irrigation Practice: Drip irrigation minimizes canopy wetness duration, which substantially suppresses foliar pathogen incubation.")

    soil_type = str(agricultural_inputs.get("soil_type", "")).lower()
    if "clay" in soil_type:
        environmental_and_irrigation.append("Soil Guidance: Clay soil retains high moisture; monitor for surface standing water to prevent root asphyxiation.")
    elif "sandy" in soil_type:
        environmental_and_irrigation.append("Soil Guidance: Sandy soil drains rapidly; split nutrient doses to prevent nitrogen leaching.")

    # 6. Growth-Stage-Specific Advice
    growth_stage_advice = []
    if "flowering" in growth_stage or "reproductive" in growth_stage or "silking" in growth_stage:
        growth_stage_advice.append("Flowering Stage Priority: Critical phenological sink window. Foliar leaf area directly drives fruit/grain set. Protect upper flag/canopy leaves.")
        growth_stage_advice.append("Pollinator Safeguard: If chemical treatments become necessary, apply strictly in late evening when bees and beneficial insects are inactive.")
    elif "vegetative" in growth_stage or "seedling" in growth_stage:
        growth_stage_advice.append("Vegetative Stage Priority: Focus on robust canopy architecture and root establishment. Rogue out heavily infected individual seedlings early.")
    elif "maturation" in growth_stage or "ripening" in growth_stage or "fruiting" in growth_stage:
        growth_stage_advice.append("Maturation Stage Priority: Strictly observe Pre-Harvest Intervals (PHI) on any applied crop protection inputs. Avoid chemical spraying close to harvest.")
    else:
        growth_stage_advice.append(f"Phenological Stage Advice: Maintain regular scouting aligned with {growth_stage or 'current growth stage'} requirements.")

    # 7. Follow-Up Monitoring Guidance
    follow_up_monitoring = [
        "Re-scout tagged index plants after 72 to 96 hours (3-4 days) to evaluate whether lesions are expanding or chlorotic halos are halting.",
        "Document follow-up leaf photographs in the KrishiAI portal to track disease progression or recovery longitudinally.",
        "Check adjacent plants within a 5-meter radius to determine whether the pathogen is localized or spreading across field rows."
    ]

    notice = (
        "KrishiAI is an automated decision-support tool providing advisory guidelines. "
        "Strictly adhere to national pesticide regulatory labels (CIBRC/EPA) and consult local agricultural extension officers for regulated chemical treatments."
    )

    # Extract Image Quality & Pre-Inference Suitability Diagnostics
    quality_diag = prediction.get("quality_diagnostics") or {}
    suitability_warning = prediction.get("suitability_warning")
    image_quality = {
        "blur_variance": quality_diag.get("blur_variance"),
        "is_blurry": quality_diag.get("is_blurry", False),
        "foliar_ratio": quality_diag.get("foliar_ratio"),
        "is_non_foliar": quality_diag.get("is_non_foliar", False),
        "chlorophyll_ratio": quality_diag.get("chlorophyll_ratio"),
        "necrotic_ratio": quality_diag.get("necrotic_ratio"),
        "suitability_warning": suitability_warning,
        "is_suitable": not (quality_diag.get("is_blurry", False) or quality_diag.get("is_non_foliar", False))
    }

    return {
        "summary": summary,
        "crop": crop_display,
        "disease_name": disease_name,
        "causal_agent": causal_agent,
        "typical_symptoms": typical_symptoms,
        "diagnostic_limitations": diagnostic_limitations,
        "immediate_actions": immediate_actions,
        "cultural_practices": cultural_practices,
        "nutrient_guidance": nutrient_guidance,
        "biological_options": biological_options,
        "chemical_guidance": chem,
        "extension_escalation": extension_escalation,
        "authoritative_references": references,
        "notice": notice,
        "crop_conflict": crop_conflict,
        "crop_conflict_warning": prediction.get("conflict_warning"),
        "selected_crop_candidate": selected_candidate,
        "blight_differential_notice": prediction.get("blight_differential_notice"),
        "foliar_discrepancy": prediction.get("foliar_discrepancy", False),
        "image_quality": image_quality,
        "quality_diagnostics": quality_diag,
        "suitability_warning": suitability_warning,
        "crop_health_assessment": crop_health_assessment,
        "vulnerability_explanation": vulnerability_explanation,
        "environmental_and_irrigation": environmental_and_irrigation,
        "growth_stage_advice": growth_stage_advice,
        "follow_up_monitoring": follow_up_monitoring
    }

