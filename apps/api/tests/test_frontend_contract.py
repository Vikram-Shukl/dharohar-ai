"""Frontend contract regression tests (v8 audit fixes).

Static checks on the shipped vanilla frontend: hash routing, tile-failure
fallback, accessible validation messages, English default, i18n parity
for keys added in the audit.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
JS = (ROOT / "apps/web/public/js/app.js").read_text(encoding="utf-8")
HTML = (ROOT / "apps/web/public/index.html").read_text(encoding="utf-8")


def test_hashchange_routing_present():
    assert 'addEventListener("hashchange"' in JS


def test_tile_failure_fallback_wired():
    assert "tileerror" in JS
    assert JS.count("tiles_blocked") >= 3  # EN string, HI string, usage


def test_validation_message_is_alert():
    assert 'id="photo-msg" role="alert"' in HTML


def test_english_is_default_language():
    assert 'localStorage.getItem("dharohar-lang") || "en"' in JS
    assert '<html lang="en">' in HTML


def test_no_hinglish_in_english_ui():
    # user-facing English copy must not contain Hinglish filler words
    en_block = JS.split("hi:{")[0]
    for word in ("karo", "batao", "chahiye", "nahi hai", "krdo"):
        assert not re.search(rf"\b{word}\b", en_block, re.IGNORECASE), word
