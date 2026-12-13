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

class SendToSamparkRequest(BaseModel):
    """Citizen-consented automated email filing to Rajasthan Sampark."""
    incident_id: int | None = None
    report_id: int | None = None
    citizen_name: str = Field(min_length=2, max_length=80)
    citizen_mobile: str
    citizen_email: str | None = None
    consent: bool = False
    language: str = "en"

    @field_validator("citizen_name")
    @classmethod
    def _name(cls, v):
        v = " ".join(str(v).split())
        if len(v) < 2:
            raise ValueError("Please enter your name.")
        return v

    @field_validator("citizen_mobile")
    @classmethod
    def _mobile(cls, v):
        import re
        digits = re.sub(r"\D", "", str(v))
        if digits.startswith("91") and len(digits) == 12:
            digits = digits[2:]
        if not re.fullmatch(r"[6-9]\d{9}", digits):
            raise ValueError("Enter a valid 10-digit Indian mobile number.")
        return digits

    @field_validator("citizen_email")
    @classmethod
    def _email(cls, v):
        if v is None or str(v).strip() == "":
            return None
        import re
        v = str(v).strip()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", v):
            raise ValueError("Enter a valid email address, or leave it blank.")
        return v

    @field_validator("consent")
    @classmethod
    def _consent(cls, v):
        if v is not True:
            raise ValueError("Consent is required to send the complaint on your behalf.")
        return v

    @field_validator("language")
    @classmethod
    def _lang(cls, v):
        return v if v in ("en", "hi") else "en"
