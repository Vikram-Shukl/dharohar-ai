import pytest
from pydantic import ValidationError
from app.services.priority import compute_priority, label_for
from app.services.geo import haversine_m
from app.services.cv import dhash, hamming, block_ssim, compare_images
from app.schemas import Analysis
from app.main import TRANSITIONS
from conftest import scene_bytes, noise_bytes
import numpy as np

def test_priority_weights_and_labels():
    p = compute_priority(10, "suspected_sewage_discharge", 10, 100, 100)
    assert p["score"] == pytest.approx(35 + 95*.25 + 20 + 10 + 10, abs=0.2)
    assert p["label"] == "high" and len(p["explanation"]) >= 5
    assert label_for(39) == "low" and label_for(40) == "medium" and label_for(70) == "high"
    low = compute_priority(1, "vegetation_on_structure", 1, 10, 0)
    assert low["label"] == "low"

def test_haversine():
    # Gangaur Ghat -> Ambrai Ghat approx 0.55 km
    d = haversine_m(24.5793, 73.6837, 24.5805, 73.6785)
    assert 450 < d < 650
    assert haversine_m(24.57, 73.68, 24.57, 73.68) == 0

def test_dhash_duplicate():
    a, b = scene_bytes(), scene_bytes()
    assert hamming(dhash(a), dhash(b)) == 0
    assert hamming(dhash(a), dhash(noise_bytes())) > 10

def test_ssim_identical():
    x = np.random.default_rng(1).integers(0, 255, (384, 512)).astype(float)
    assert block_ssim(x, x) == pytest.approx(1.0, abs=0.01)

def test_comparison_change_and_inconclusive():
    same = compare_images(scene_bytes(), scene_bytes())
    assert same["verdict"] in ("no_significant_change", "change_detected")
    assert same["alignment_quality"] >= 0.35 and same["ssim"] is not None
    changed = compare_images(scene_bytes(), scene_bytes(change=True))
    assert changed["verdict"] == "change_detected" and changed["change_regions"]
    unrelated = compare_images(scene_bytes(), noise_bytes())
    assert unrelated["verdict"] == "inconclusive"

def test_schema_validation():
    a = Analysis(category="not_a_category", severity=5)
    assert a.category == "unknown_insufficient_evidence"  # coerced, never invented
    with pytest.raises(ValidationError):
        Analysis(category="graffiti", severity=99)

def test_status_transitions():
    assert "under_review" in TRANSITIONS["reported"]
    assert "closed" not in TRANSITIONS["reported"]
    assert TRANSITIONS["resolution_reviewed"] == {"closed", "reopened"}

def test_gemini_connector_parsing(monkeypatch):
    """Connector mode: mocked helper subprocess, real parsing + mode label."""
    import json as _json
    from app.services import analysis as an
    fake = {"candidates": [{"content": {"parts": [{"text": _json.dumps({
        "category": "floating_plastic_waste", "observations": ["bottles visible"],
        "severity": 7, "evidence_limitations": ["distance"],
        "suggested_action": "clean", "recommended_department": "",
        "human_review_required": True, "description_en": "x",
        "description_hi": "y", "confidence": 0.82})}]}}]}
    class Proc:
        returncode = 0
        stdout = _json.dumps(fake)
        stderr = ""
    monkeypatch.setattr(an.subprocess, "run", lambda *a, **k: Proc())
    a = an.gemini_connector_analysis(scene_bytes(), "image/png", "plastic", "Gangaur Ghat")
    assert a.mode.startswith("gemini_live_connector:")
    assert a.category == "floating_plastic_waste" and a.confidence == 0.82
    assert a.recommended_department  # filled from category map

def test_gemini_connector_failure_falls_back(monkeypatch):
    from app.services import analysis as an
    from app.core import config as cfg
    monkeypatch.setattr(cfg, "GEMINI_API_KEY", "")
    monkeypatch.setattr(cfg, "GEMINI_CONNECTOR", True)
    def boom(*a, **k):
        raise RuntimeError("helper down")
    monkeypatch.setattr(an, "gemini_connector_analysis", boom)
    a = an.analyze(scene_bytes(), "image/png", "plastic waste")
    assert a.mode == "offline_heuristic_gemini_failed"
    assert a.human_review_required is True and a.confidence is None

def test_gemini_payload_fast_and_downscaled():
    """Regression: Render report hung >100s. Payload must disable thinking,
    cap output, and downscale large photos before sending to Gemini."""
    import base64 as _b64, io as _io
    from PIL import Image as _Image
    from app.services import analysis as an
    buf = _io.BytesIO(); _Image.new("RGB", (3000, 2000), (90, 120, 80)).save(buf, "JPEG", quality=95)
    p = an._payload(buf.getvalue(), "image/jpeg", "kachra", "Gangaur Ghat", None, "audio/webm")
    gc = p["generationConfig"]
    assert gc["thinkingConfig"] == {"thinkingBudget": 0}
    assert gc["maxOutputTokens"] == 1024
    sent = _b64.b64decode(p["contents"][0]["parts"][1]["inline_data"]["data"])
    assert max(_Image.open(_io.BytesIO(sent)).size) <= 1024

def test_one_tap_complaint_text_and_whatsapp_link():
    from urllib.parse import unquote
    from app.services.grievance import complaint_text
    inc = {"id": 42, "category": "garbage_dumping", "lat": 24.5793, "lng": 73.6837,
           "priority_score": 62.2, "priority_label": "medium", "report_count": 3,
           "recommended_department": "Udaipur Municipal Corporation",
           "description_en": "Plastic waste near the ghat steps.",
           "description_hi": "घाट की सीढ़ियों के पास प्लास्टिक कचरा है।",
           "created_at": "2026-12-13T10:00:00+00:00"}
    out = complaint_text(inc, "Gangaur Ghat", "गंगौर घाट")
    for key in ("complaint_text_en", "complaint_text_hi"):
        assert len(out[key]) < 900
        assert "24.57930" in out[key] and "google.com/maps?q=24.57930,73.68370" in out[key]
        assert "#42" in out[key] and "62/100" in out[key] and "2026-12-13" in out[key]
    assert "Gangaur Ghat" in out["complaint_text_en"]
    assert "गंगौर घाट" in out["complaint_text_hi"]
    for lang in ("en", "hi"):
        url = out[f"whatsapp_url_{lang}"]
        assert url.startswith("https://wa.me/919461067924?text=")
        assert unquote(url.split("?text=", 1)[1]) == out[f"complaint_text_{lang}"]
    assert out["sampark_helpline"] == "181"
