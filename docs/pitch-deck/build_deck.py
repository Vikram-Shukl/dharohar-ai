#!/usr/bin/env python3
"""DHAROHAR AI pitch deck — 8 slides, matches UI v6 (warm gray, white cards, coral).
Content source: docs/SUBMISSION_PACKAGE.md, updated 12 Dec 2026 (live Gemini verified, tests 30/30).
Run: ../../.venv/bin/python build_deck.py
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
IMG = ROOT / "apps/web/public/img"
SHOT = ROOT / "docs/screenshots"
OUT = Path(__file__).parent / "DHAROHAR-AI-pitch-deck.pptx"

BG = RGBColor(0xEF, 0xED, 0xEA); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1C, 0x1A, 0x17); MUTED = RGBColor(0x6B, 0x66, 0x5E)
CORAL = RGBColor(0xE4, 0x57, 0x3D); FOREST = RGBColor(0x17, 0x3D, 0x32)
LINE = RGBColor(0xE6, 0xE2, 0xDC)
HEAD, BODY, MONO = "Geist", "DM Sans", "Geist Mono"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W, H = 13.333, 7.5

def slide():
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb = BG; r.line.fill.background(); r.shadow.inherit = False
    return s

def card(s, x, y, w, h, fill=WHITE, radius=0.045):
    c = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    c.adjustments[0] = radius
    c.fill.solid(); c.fill.fore_color.rgb = fill
    c.line.color.rgb = LINE; c.line.width = Pt(0.75); c.shadow.inherit = False
    return c

def text(s, x, y, w, h, runs, size=20, font=BODY, color=INK, bold=False,
         align=PP_ALIGN.LEFT, spacing=1.08, anchor=MSO_ANCHOR.TOP):
    """runs: str, or list of paragraphs; each paragraph str or list of (txt, dict) runs."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if isinstance(runs, str): runs = [runs]
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = spacing
        if isinstance(para, str): para = [(para, {})]
        for txt, ov in para:
            r = p.add_run(); r.text = txt
            f = r.font
            f.name = ov.get("font", font); f.size = Pt(ov.get("size", size))
            f.bold = ov.get("bold", bold); f.italic = ov.get("italic", False)
            f.color.rgb = ov.get("color", color)
    return tb

def kicker(s, x, y, label, color=CORAL):
    text(s, x, y, 6, 0.35, label.upper(), size=12, font=MONO, color=color, bold=True)

def pic_cover(s, path, x, y, w, h):
    """Insert image cropped to fill the box (no distortion)."""
    iw, ih = Image.open(path).size
    box, img = w / h, iw / ih
    p = s.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))
    if img > box:
        crop = (1 - box / img) / 2; p.crop_left = crop; p.crop_right = crop
    else:
        crop = (1 - img / box) / 2; p.crop_top = crop; p.crop_bottom = crop
    p.line.fill.background(); p.shadow.inherit = False
    return p

def notes(s, txt):
    s.notes_slide.notes_text_frame.text = txt

def footer(s, n):
    text(s, 0.55, 7.02, 6, 0.3, "DHAROHAR AI · Build with Gemini Mini Hackathon · CCD Udaipur",
         size=10.5, font=MONO, color=MUTED)
    text(s, 12.3, 7.02, 0.5, 0.3, f"{n:02d}", size=10.5, font=MONO, color=MUTED, align=PP_ALIGN.RIGHT)

# 1 — Title
s = slide()
pic_cover(s, IMG / "pichola-hero.jpg", 7.0, 0, W - 7.0, H)
text(s, 0.7, 0.65, 5.8, 0.4, "LOCAL IMPACT · CCD UDAIPUR 2026", size=12, font=MONO, color=CORAL, bold=True)
text(s, 0.7, 1.45, 6.1, 1.1, [
    [("DHAROHAR ", {"bold": True}), ("AI", {"bold": True, "color": CORAL})],
], size=52, font=HEAD, spacing=1.0)
text(s, 0.7, 2.5, 5.9, 1.6, [
    [("Every smartphone becomes a ", {}), ("conservation sensor.", {"italic": True, "color": CORAL})],
], size=30, font=HEAD, spacing=1.12)
text(s, 0.7, 4.35, 5.7, 1.0,
     "Space-to-Street Conservation Intelligence for Udaipur's lakes and heritage.",
     size=17, color=MUTED, spacing=1.25)
card(s, 0.7, 5.75, 5.5, 0.95)
text(s, 1.0, 5.95, 5.0, 0.6, [
    [("Vikram Kumar Shukla", {"bold": True, "size": 16})],
    [("Solo build · Build with Gemini Mini Hackathon", {"size": 12.5, "color": MUTED})],
], spacing=1.2)
notes(s, "Udaipur's lakes get complaints. Nobody tracks change. DHAROHAR AI turns every smartphone into a conservation sensor. (0:00-0:15 of demo)")

# 2 — Problem
s = slide(); footer(s, 2)
kicker(s, 0.7, 0.6, "The problem")
text(s, 0.7, 1.0, 7.6, 1.7, "Complaints pile up.\nChange goes unproven.", size=40, font=HEAD, bold=True, spacing=1.05)
problems = [
    ("Isolated reports", "Plastic, sewage suspicion, graffiti, surface damage — each complaint sits alone, duplicates included."),
    ("No change over time", "Nobody can show whether a ghat wall or lake edge got worse, or better, since last month."),
    ("Hindi speakers locked out", "English-first forms exclude the people who see the damage first."),
    ("No proof of fix", "A complaint closes on paper. Nobody verifies the place actually changed."),
]
for i, (t, d) in enumerate(problems):
    x = 0.7 + (i % 2) * 4.05; y = 2.95 + (i // 2) * 1.85
    card(s, x, y, 3.85, 1.65)
    text(s, x + 0.3, y + 0.22, 3.3, 1.3, [
        [(t, {"bold": True, "size": 17, "font": HEAD})],
        [(d, {"size": 13, "color": MUTED})],
    ], spacing=1.18)
pic_cover(s, IMG / "gangaur-ghat.jpg", 8.95, 0.6, 3.7, 6.1)
text(s, 8.95, 6.78, 3.7, 0.3, "Gangaur Ghat · Jakub Hałun, CC BY-SA 4.0", size=9.5, font=MONO, color=MUTED)
notes(s, "Name the four failures of complaint systems: isolation, no time dimension, language, no verification. Each maps to a feature later.")

# 3 — Citizen flow
s = slide(); footer(s, 3)
kicker(s, 0.7, 0.6, "Citizen flow · 60 seconds")
text(s, 0.7, 1.0, 7.4, 1.6, [
    [("Scan. Photograph. Speak Hindi. ", {"bold": True}), ("Gemini structures it.", {"bold": True, "color": CORAL})],
], size=36, font=HEAD, spacing=1.08)
steps = ["QR at the ghat — no app install", "Photo + Hindi or English voice note",
         "Pin on the map", "Gemini structured analysis, limitations stated, not hidden",
         "Submit — evidence preserved with the report"]
for i, st in enumerate(steps):
    y = 2.75 + i * 0.78
    c = card(s, 0.7, y, 6.9, 0.62)
    text(s, 1.0, y + 0.14, 0.5, 0.4, f"{i+1}", size=16, font=MONO, color=CORAL, bold=True)
    text(s, 1.45, y + 0.15, 6.0, 0.4, st, size=15.5)
_iw, _ih = Image.open(SHOT / "v6-gemini-live.png").size
_nat = 4.65 * _ih / _iw; _keep = min(1.0, 6.1 / _nat)
_p = s.shapes.add_picture(str(SHOT / "v6-gemini-live.png"), Inches(8.0), Inches(0.6), Inches(4.65), Inches(_nat * _keep))
_p.crop_bottom = 1 - _keep; _p.line.color.rgb = LINE; _p.line.width = Pt(0.75); _p.shadow.inherit = False
text(s, 8.0, 6.78, 4.65, 0.3, "Live Gemini result in the app · verified 12 Dec", size=9.5, font=MONO, color=MUTED)
notes(s, "Live Gemini verified 12 Dec: photo + Hindi text, structured analysis with confidence, 'Analyzed with Gemini' badge in UI. Wide scenic shots honestly return insufficient evidence.")

# 4 — What a form cannot do
s = slide(); footer(s, 4)
kicker(s, 0.7, 0.6, "What a form cannot do")
text(s, 0.7, 1.0, 11.9, 1.0, "Duplicates consolidate. Priority explains itself.",
     size=33, font=HEAD, bold=True)
card(s, 0.7, 2.35, 5.85, 4.25)
text(s, 1.05, 2.65, 5.2, 3.8, [
    [("Duplicate consolidation", {"bold": True, "size": 21, "font": HEAD})],
    [("Same place, same problem, one incident.", {"size": 14.5, "color": CORAL, "bold": True})],
    [("Matched on 50 m radius, 24 h window, category and perceptual image hash. Every report's evidence is preserved. Uncertain matches go to human review, never auto-merged.", {"size": 14.5, "color": MUTED})],
], spacing=1.3)
card(s, 6.8, 2.35, 5.85, 4.25, fill=FOREST)
text(s, 7.15, 2.65, 5.2, 3.8, [
    [("Explainable priority", {"bold": True, "size": 21, "font": HEAD, "color": WHITE})],
    [("35 / 25 / 20 / 10 / 10", {"size": 26, "font": MONO, "color": CORAL, "bold": True})],
    [("Severity, environment, heritage value, public exposure, recurrence. Every factor visible on the incident. Evidence quality is scored separately, so a weak photo never inflates urgency.", {"size": 14.5, "color": RGBColor(0xD8,0xDE,0xD8)})],
], spacing=1.3)
notes(s, "Deterministic scoring, not a black box. Judges can audit any priority number factor by factor.")

# 5 — Heritage Memory
s = slide(); footer(s, 5)
kicker(s, 0.7, 0.6, "Heritage Memory")
text(s, 0.7, 1.0, 11.9, 1.6, [
    [("Baseline vs today. ", {"bold": True}), ("Inconclusive beats invented damage.", {"bold": True, "color": CORAL})],
], size=36, font=HEAD, spacing=1.08)
bullets = [
    ("Alignment first", "ORB feature matching + homography aligns today's photo to the baseline before any comparison."),
    ("Change, highlighted", "Structural similarity and colour-aware diff mark what actually changed — graffiti, cracks, surface loss."),
    ("Honest refusal", "Poor alignment returns “inconclusive”. The system never cries damage it cannot support."),
]
for i, (t, d) in enumerate(bullets):
    y = 2.7 + i * 1.32
    card(s, 0.7, y, 6.6, 1.15)
    text(s, 1.0, y + 0.18, 6.1, 0.9, [
        [(t, {"bold": True, "size": 16.5, "font": HEAD})],
        [(d, {"size": 13.5, "color": MUTED})],
    ], spacing=1.2)
pic_cover(s, IMG / "city-palace.jpg", 7.7, 2.7, 4.95, 3.8)
text(s, 7.7, 6.6, 4.95, 0.3, "City Palace · Jakub Hałun, CC BY-SA 4.0", size=9.5, font=MONO, color=MUTED)
notes(s, "Verified: alignment 0.951, change detected with 12 regions on test pair. Colour-aware diff fix after grayscale missed graffiti-style change.")

# 6 — Space to street
s = slide(); footer(s, 6)
kicker(s, 0.7, 0.6, "Space to street")
text(s, 0.7, 1.0, 7.6, 1.7, "Satellite flags change.\nCitizens verify it.", size=38, font=HEAD, bold=True, spacing=1.05)
text(s, 0.7, 2.85, 7.3, 2.2, [
    "Sentinel-2 NDWI pipeline (Earth Engine script in the repo) watches lake water extent over time.",
    "A flagged change becomes a ground-verification task for citizens at that ghat — space narrows where to look, people confirm what is real.",
], size=16, color=MUTED, spacing=1.35)
card(s, 0.7, 5.15, 7.3, 1.45, fill=RGBColor(0xFB, 0xE9, 0xE4))
text(s, 1.0, 5.38, 6.8, 1.1, [
    [("Honest label, in the product itself", {"bold": True, "size": 15.5, "font": HEAD, "color": CORAL})],
    [("Demo satellite values until Earth Engine access lands. No fabricated measurements anywhere.", {"size": 14, "color": MUTED})],
], spacing=1.25)
pic_cover(s, IMG / "fateh-sagar.jpg", 8.45, 0.6, 4.2, 6.1)
text(s, 8.45, 6.78, 4.2, 0.3, "Fateh Sagar · Mustang Joe, CC0", size=9.5, font=MONO, color=MUTED)
notes(s, "7 satellite requirements blocked on Earth Engine access, tracked openly in REQUIREMENTS_TRACEABILITY.md. Script ready to run.")

# 7 — Governance
s = slide(); footer(s, 7)
kicker(s, 0.7, 0.6, "Governance + proof of fix")
text(s, 0.7, 1.0, 11.9, 1.0, [
    [("AI recommends. ", {"bold": True}), ("A human closes.", {"bold": True, "color": CORAL})],
], size=38, font=HEAD)
cols = [
    ("One tap to Sampark", "Complaint ready in Hindi + English. WhatsApp photo share to Rajasthan Sampark (94610 67924) is fastest, 181 call talks now, or automated email: we send it for you. No PDF upload, no re-typing."),
    ("Admin dashboard", "Incident lifecycle, priority queue, duplicate review, site history. Token-protected, rate-limited, audit-friendly."),
    ("Resolution verification", "After a fix, a new photo is compared against the incident evidence. Closure needs proof, not a checkbox."),
]
for i, (t, d) in enumerate(cols):
    x = 0.7 + i * 4.1
    card(s, x, 2.3, 3.9, 4.3)
    text(s, x + 0.3, 2.6, 3.35, 2.6, [
        [(f"0{i+1}", {"size": 13, "font": MONO, "color": CORAL, "bold": True})],
        [(t, {"bold": True, "size": 19, "font": HEAD})],
        [(d, {"size": 14, "color": MUTED})],
    ], spacing=1.3)
notes(s, "Three filing channels: WhatsApp photo share to Sampark 94610 67924 fastest (citizen taps send), 181 call with prepared script, automated email with photo + PDF sent by the system after name + mobile (Sampark team registers it, so it can take some time; no instant parivad number promised). Admin PATCH returns 401 without token, 200 with.")

# 8 — Status + ask
s = slide(); footer(s, 8)
kicker(s, 0.7, 0.6, "Status · honesty · ask")
text(s, 0.7, 1.0, 11.9, 1.0, "Built, tested, labelled.", size=38, font=HEAD, bold=True)
stats = [("30/30", "backend tests passing"), ("Live", "Gemini analysis verified 12 Dec"),
         ("5", "Udaipur sites seeded, labelled demo"), ("0", "fabricated measurements")]
for i, (n, d) in enumerate(stats):
    x = 0.7 + i * 3.05
    card(s, x, 2.2, 2.85, 1.7, fill=CORAL if i == 1 else WHITE)
    col = WHITE if i == 1 else INK; sub = WHITE if i == 1 else MUTED
    text(s, x + 0.3, 2.45, 2.3, 1.3, [
        [(n, {"bold": True, "size": 34, "font": HEAD, "color": col})],
        [(d, {"size": 13, "color": sub})],
    ], spacing=1.2)
card(s, 0.7, 4.25, 8.55, 1.85)
text(s, 1.05, 4.5, 7.9, 1.5, [
    [("Roadmap: ", {"bold": True, "size": 15.5}),
     ("Earth Engine NDWI run · QR stations at ghats · municipal pilot with one lake ward.   ", {"size": 15.5, "color": MUTED}),
     ("Ask: ", {"bold": True, "size": 15.5}),
     ("a pilot partner and Earth Engine access.", {"size": 15.5, "color": MUTED})],
    [("Offline heuristic fallback is labelled whenever Gemini is unreachable. Every seeded record is labelled demo. Photo credits: Jakub Hałun CC BY-SA 4.0 (Pichola, Gangaur Ghat, City Palace) · Mustang Joe CC0 (Fateh Sagar), via Wikimedia Commons.", {"size": 11.5, "color": MUTED})],
], spacing=1.35)
card(s, 9.5, 4.25, 3.13, 1.85)
s.shapes.add_picture(str(Path(__file__).parent / "repo-qr.png"), Inches(9.78), Inches(4.42), Inches(1.5), Inches(1.5))
text(s, 11.42, 4.5, 1.15, 1.5, [
    [("Scan for the code", {"bold": True, "size": 12.5, "font": HEAD})],
    [("Public repo, main branch", {"size": 10.5, "color": MUTED})],
], spacing=1.25)
text(s, 0.7, 6.35, 11.9, 0.4, [
    [("DHAROHAR AI — space to street, built for Udaipur.   ", {"italic": True, "size": 17, "font": HEAD, "color": CORAL}),
     ("github.com/Vikram-Shukl/dharohar-ai", {"size": 14, "font": MONO, "color": INK, "bold": True})],
])
notes(s, "Close on honesty as the differentiator: labelled demo data, labelled fallback, inconclusive instead of invented damage. Point judges to the QR and repo: github.com/Vikram-Shukl/dharohar-ai (public, main branch).")

prs.save(OUT)
print("saved", OUT)
