"""Google ADK-style bounded agent workflow.

Deterministic backend tools do all measurement/state changes; agents only
interpret tool outputs. When google-adk is installed, adk_adapter.py exposes
these as ADK agents; the workflow itself never needs unrestricted tools,
shell access, or admin DB access. Human approval gates consequential changes.
"""
from ..services import analysis as analysis_svc
from ..services import cv as cv_svc
from ..services.priority import compute_priority

class MultimodalAnalysisAgent:
    name = "multimodal_analysis"
    def run(self, image, mime, description, location_ctx="", audio=None, audio_mime="audio/webm"):
        return analysis_svc.analyze(image, mime, description, location_ctx, audio, audio_mime)

class ConservationIntelligenceAgent:
    name = "conservation_intelligence"
    def priority(self, severity, category, heritage, exposure, recurrence):
        return compute_priority(severity, category, heritage, exposure, recurrence)
    def compare(self, baseline_bytes, current_bytes):
        return cv_svc.compare_images(baseline_bytes, current_bytes)

class EnvironmentalIntelligenceAgent:
    name = "environmental_intelligence"
    def summarize(self, observations):
        seeded = any(o.get("source_type") == "seeded_demo" for o in observations)
        return {"observation_count": len(observations),
                "contains_seeded_demo": seeded,
                "note": ("Seeded synthetic demo values are present and are NOT real "
                         "Sentinel-2/Earth Engine measurements." if seeded else
                         "Earth Engine observations; area is surface extent, not volume.")}

class GrievanceAgent:
    name = "grievance"
    def draft(self, incident):
        from ..services.grievance import drafts
        return drafts(incident)  # (hindi, english); citizen submits manually

class ResolutionWorkflow:
    name = "resolution_verification"
    def run(self, original_bytes, new_bytes):
        cmp = cv_svc.compare_images(original_bytes, new_bytes)
        if cmp["verdict"] == "inconclusive":
            rec = "inconclusive"
        elif cmp["verdict"] == "no_significant_change":
            rec = "still_visible"
        else:
            rec = "likely_improved"
        return cmp, {"recommendation": rec, "human_approval_required": True,
                     "note": "AI cannot certify permanent resolution; a human must approve closure. "
                             "Visible change may also be lighting/viewpoint variation."}

class ReportingOrchestrator:
    """Bounded end-to-end report workflow: analyze -> priority.
    Duplicate consolidation and persistence stay in deterministic route code."""
    def __init__(self):
        self.multimodal = MultimodalAnalysisAgent()
        self.conservation = ConservationIntelligenceAgent()
        self.environmental = EnvironmentalIntelligenceAgent()
        self.grievance = GrievanceAgent()
        self.resolution = ResolutionWorkflow()
    def process_report(self, image, mime, description, location_ctx, audio, audio_mime,
                       heritage, exposure, recurrence):
        analysis = self.multimodal.run(image, mime, description, location_ctx, audio, audio_mime)
        priority = self.conservation.priority(analysis.severity, analysis.category,
                                              heritage, exposure, recurrence)
        return analysis, priority
