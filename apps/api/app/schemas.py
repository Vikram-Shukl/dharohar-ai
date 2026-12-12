from pydantic import BaseModel, Field, field_validator

CATEGORIES = [
    "floating_plastic_waste", "garbage_dumping", "suspected_sewage_discharge",
    "water_discoloration", "potential_algae_growth", "graffiti",
    "heritage_vandalism", "visible_surface_cracks", "surface_deterioration",
    "vegetation_on_structure", "unknown_insufficient_evidence",
]

DEPARTMENTS = {
    "floating_plastic_waste": "Udaipur Municipal Corporation - Lake Conservation Cell",
    "garbage_dumping": "Udaipur Municipal Corporation - Sanitation Department",
    "suspected_sewage_discharge": "Rajasthan State Pollution Control Board / Udaipur Municipal Corporation",
    "water_discoloration": "Rajasthan State Pollution Control Board",
    "potential_algae_growth": "Udaipur Municipal Corporation - Lake Conservation Cell",
    "graffiti": "Udaipur Municipal Corporation / Archaeology & Museums Department, Rajasthan",
    "heritage_vandalism": "Archaeology & Museums Department, Rajasthan",
    "visible_surface_cracks": "Archaeology & Museums Department, Rajasthan",
    "surface_deterioration": "Archaeology & Museums Department, Rajasthan",
    "vegetation_on_structure": "Archaeology & Museums Department, Rajasthan",
    "unknown_insufficient_evidence": "Udaipur Municipal Corporation - Grievance Cell (triage)",
}

class Analysis(BaseModel):
    category: str
    observations: list[str] = Field(default_factory=list)
    severity: float = Field(ge=0, le=10)
    evidence_limitations: list[str] = Field(default_factory=list)
    suggested_action: str = ""
    recommended_department: str = ""
    human_review_required: bool = True
    description_en: str = ""
    description_hi: str = ""
    mode: str = "offline_heuristic"
    evidence_quality: float = Field(default=0.5, ge=0, le=1)
    # Model self-estimate only (uncalibrated); None in offline mode.
    confidence: float | None = Field(default=None, ge=0, le=1)

    @field_validator("category")
    @classmethod
    def _cat(cls, v):
        return v if v in CATEGORIES else "unknown_insufficient_evidence"

class StatusUpdate(BaseModel):
    status: str
    note: str = ""

class GrievanceRequest(BaseModel):
    incident_id: int
