"""Explainable deterministic priority engine (PRD weights).
Evidence quality is reported separately and never lowers priority."""
WEIGHTS = {"severity": 0.35, "environmental": 0.25, "heritage": 0.20,
           "exposure": 0.10, "recurrence": 0.10}

ENV_IMPACT = {  # 0-100 prototype assumptions, not scientifically validated
    "suspected_sewage_discharge": 95, "floating_plastic_waste": 80,
    "garbage_dumping": 75, "water_discoloration": 70, "potential_algae_growth": 65,
    "heritage_vandalism": 55, "graffiti": 45, "visible_surface_cracks": 60,
    "surface_deterioration": 55, "vegetation_on_structure": 40,
    "unknown_insufficient_evidence": 50,
}

def label_for(score: float) -> str:
    return "high" if score >= 70 else "medium" if score >= 40 else "low"

def compute_priority(severity_0_10, category, heritage_significance_0_10=5.0,
                     exposure_0_100=50.0, recurrence_0_100=20.0):
    factors = {
        "severity": round(max(0.0, min(10.0, float(severity_0_10))) * 10, 1),
        "environmental": float(ENV_IMPACT.get(category, 50)),
        "heritage": round(max(0.0, min(10.0, float(heritage_significance_0_10))) * 10, 1),
        "exposure": round(max(0.0, min(100.0, float(exposure_0_100))), 1),
        "recurrence": round(max(0.0, min(100.0, float(recurrence_0_100))), 1),
    }
    score = round(sum(factors[k] * WEIGHTS[k] for k in WEIGHTS), 1)
    explanation = [
        f"Visible severity {factors['severity']:.0f}/100 x 35% weight",
        f"Environmental impact for {category} {factors['environmental']:.0f}/100 x 25% weight",
        f"Heritage significance {factors['heritage']:.0f}/100 x 20% weight",
        f"Public exposure {factors['exposure']:.0f}/100 x 10% weight",
        f"Recurrence {factors['recurrence']:.0f}/100 x 10% weight",
        "Weights are prototype assumptions, not scientifically validated.",
        "Evidence quality is assessed separately and does not lower this score.",
    ]
    return {"score": score, "label": label_for(score), "factors": factors,
            "explanation": explanation}
