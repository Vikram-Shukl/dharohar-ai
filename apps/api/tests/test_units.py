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
