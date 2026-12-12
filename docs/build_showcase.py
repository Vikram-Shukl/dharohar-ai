#!/usr/bin/env python3
"""Build DHAROHAR AI complete showcase PDF (A4 landscape, clarity-first)."""
import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = "/tmp/showcase_jpg" if os.path.isdir("/tmp/showcase_jpg") else os.path.join(ROOT, "docs/screenshots/showcase")
IMG = os.path.join(ROOT, "apps/web/public/img")
OUT = os.path.join(ROOT, "docs/DHAROHAR-AI-complete-showcase.pdf")
W, H = landscape(A4)  # 841.89 x 595.28

BG = HexColor("#EFEDEA"); INK = HexColor("#1C1A17"); CORAL = HexColor("#E4573D")
MUTED = HexColor("#5C564E"); CARD = white; LINE = HexColor("#DDD8D0")
GREEN = HexColor("#173D32"); AMBER = HexColor("#E8A33D")

pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("NotoDev", "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"))
F, FB = "DejaVu", "DejaVu-Bold"

page_no = 0
def new_page(c, footer=True):
    global page_no
    page_no += 1
    c.setFillColor(BG); c.rect(0, 0, W, H, stroke=0, fill=1)
    if footer:
        c.setFillColor(MUTED); c.setFont(F, 8)
        c.drawString(36, 22, "DHAROHAR AI  ·  Every Smartphone Becomes a Conservation Sensor  ·  Build with Gemini Mini Hackathon, Udaipur")
        c.drawRightString(W - 36, 22, f"{page_no}")
    return page_no

def wrap(c, text, font, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if c.stringWidth(t, font, size) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def para(c, text, x, y, maxw, size=12.5, font=F, color=INK, leading=None):
    c.setFillColor(color); c.setFont(font, size)
    for ln in wrap(c, text, font, size, maxw):
        c.drawString(x, y, ln); y -= (leading or size * 1.45)
    return y

def title_block(c, eyebrow, title, sub=None):
    c.setFillColor(CORAL); c.setFont(FB, 11)
    c.drawString(36, H - 48, eyebrow.upper())
    c.setFillColor(INK); c.setFont(FB, 27)
    c.drawString(36, H - 82, title)
    if sub:
        para(c, sub, 36, H - 106, W - 72, size=12.5, color=MUTED)

def shot(c, name, x, y_top, w):
    path = os.path.join(SHOTS, name.replace(".png", ".jpg"))
    if not os.path.exists(path): path = os.path.join(SHOTS, name)
    ir = ImageReader(path); iw, ih = ir.getSize()
    h = w * ih / iw
    # white card + border
    c.setFillColor(CARD); c.setStrokeColor(LINE)
    c.roundRect(x - 6, y_top - h - 6, w + 12, h + 12, 10, stroke=1, fill=1)
    c.drawImage(ir, x, y_top - h, width=w, height=h, preserveAspectRatio=True, mask="auto")
    return h

def bullets(c, items, x, y, maxw, size=12):
    for head, body in items:
        c.setFillColor(CORAL); c.circle(x + 4, y + 4, 4, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont(FB, size)
        c.drawString(x + 16, y, head); y -= size * 1.5
        y = para(c, body, x + 16, y, maxw - 16, size=size - 0.5, color=MUTED)
        y -= 10
    return y

def section_page(c, eyebrow, title, sub, image, items, img_w=520):
    new_page(c); title_block(c, eyebrow, title, sub)
    shot(c, image, 36, H - 140, img_w)
    bullets(c, items, 36 + img_w + 34, H - 168, W - img_w - 106)
    c.showPage()

def card(c, x, y_top, w, h, head, body, accent=CORAL):
    c.setFillColor(CARD); c.setStrokeColor(LINE)
    c.roundRect(x, y_top - h, w, h, 12, stroke=1, fill=1)
    c.setFillColor(accent); c.roundRect(x, y_top - 8, w, 8, 3, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont(FB, 14); c.drawString(x + 16, y_top - 34, head)
    para(c, body, x + 16, y_top - 58, w - 32, size=11.5, color=MUTED)

def main():
    c = canvas.Canvas(OUT, pagesize=landscape(A4))
    c.setTitle("DHAROHAR AI — Complete Showcase")
    c.setAuthor("Vikram Kumar Shukla")

    # ---- Cover ----
    new_page(c, footer=False)
    ir = ImageReader(os.path.join(IMG, "pichola-hero.jpg"))
    c.drawImage(ir, 0, H - 300, width=W, height=300, preserveAspectRatio=True, anchor="c", mask="auto")
    c.setFillColor(HexColor("#000000")); 
    c.setFillColor(white); c.setFont(F, 8.5)
    c.drawRightString(W - 16, H - 292, "Lake Pichola, Udaipur — photo: Jakub Hałun, CC BY-SA 4.0, Wikimedia Commons")
    c.setFillColor(CORAL); c.setFont(FB, 13)
    c.drawString(48, 252, "BUILD WITH GEMINI  ·  GOOGLE CLOUD COMMUNITY DAYS UDAIPUR 2026  ·  LOCAL IMPACT")
    c.setFillColor(INK); c.setFont(FB, 54); c.drawString(48, 196, "DHAROHAR AI")
    c.setFont(F, 22); c.drawString(48, 162, "Every Smartphone Becomes a Conservation Sensor")
    para(c, "Space-to-Street Conservation Intelligence for Udaipur's lakes and heritage: citizen photo and voice reports, "
            "live Gemini analysis, duplicate consolidation, explainable priority, heritage change detection, satellite lake "
            "monitoring, bilingual grievance drafts and an open governance register.",
         48, 128, 700, size=13, color=MUTED)
    c.setFillColor(INK); c.setFont(FB, 12.5)
    c.drawString(48, 58, "Vikram Kumar Shukla  ·  Complete showcase — every section, clearly visible  ·  12 December 2026")
    c.setFillColor(CORAL); c.roundRect(48, 34, 150, 6, 3, stroke=0, fill=1)
    c.showPage()

    # ---- Contents + problem ----
    new_page(c); title_block(c, "Start here", "The problem, and what this document shows",
        "Udaipur's lakes and ghats change faster than official inspections can track. Citizens see problems first — "
        "plastic at the ghat, a drain discharge, a crack on a facade — but reports are scattered, duplicated and hard to prioritise.")
    items = [
        "1  Home — the product in one screen",
        "2  How a report is processed — pipeline and bento",
        "3  Report — demo samples and the 4-step form",
        "4  Live Gemini result — a real analysis, captured",
        "5  Gemini evidence — exact values from a fresh test",
        "6  Conservation map — layers, filters, register, GeoJSON",
        "7  Heritage Memory — then vs. now, aligned comparison",
        "8  Satellite — lake surface extent, honestly labelled",
        "9  Dashboard — human review queue",
        "10  Governance — open register and audit trail",
        "11  Hindi mode and mobile — complete bilingual, phone-first",
        "12  Architecture, priority formula, data honesty",
        "13  Tech stack, tests, submission status, credits",
    ]
    y = H - 160
    for it in items:
        c.setFillColor(INK); c.setFont(F, 13.5); c.drawString(48, y, it); y -= 27
    card(c, 500, H - 140, 300, 150, "The idea in one line",
         "Every phone becomes a conservation sensor. A citizen sends a photo, voice note and location in about a minute. "
         "Gemini reads the evidence, the system merges duplicates, scores priority with a visible formula, and a human decides. "
         "Nothing is auto-submitted to government; the citizen submits the prepared draft.")
    card(c, 500, H - 310, 300, 130, "Honesty rule",
         "Seeded demo data is labelled everywhere. Satellite values are synthetic until Earth Engine access lands. "
         "AI output is an observation aid, never a safety certificate.", accent=GREEN)
    c.showPage()

    section_page(c, "01 · Home", "Every phone is a conservation sensor",
        "Centered hero, live incident preview, one clear action. English by default, complete Hindi one tap away.",
        "01-home-hero.png", [
            ("What it does", "Explains the product in five seconds and starts a field report or opens the live map."),
            ("How it works", "The preview panel is fed by the real incidents API. The top-priority card shows a seeded demo record, labelled as such."),
            ("Judge proof", "Real Udaipur photography with visible credits. No fake logos, no fake statistics."),
        ])
    section_page(c, "02 · Pipeline", "How a report is processed",
        "Photo received, Gemini analysis, duplicate check, priority scoring, grievance draft — each step visible to the citizen.",
        "02-pipeline-bento.png", [
            ("What it does", "Shows the full journey of a report, plus the platform's core ideas in a bento grid."),
            ("How it works", "Duplicate consolidation uses a 50 m radius, 24 h window, same category and perceptual-hash match. Uncertain pairs go to human review."),
            ("Judge proof", "The priority card shows the real formula weights. The satellite card states demo values are labelled synthetic."),
        ])
    section_page(c, "03 · Report", "Report in four simple steps",
        "1 Photo, 2 Note or voice, 3 Location, 4 Analyse. No account, no app install. Demo samples fill the form for judges.",
        "03-samples-form.png", [
            ("What it does", "Any citizen can report lake pollution or heritage damage in about a minute, in Hindi or English."),
            ("How it works", "Photo upload or camera, optional voice note, GPS or manual coordinates, site selection. Large tap targets, plain words."),
            ("Judge proof", "Three controlled demo samples are labelled illustrative. Pressing Analyse runs real Gemini on the sample."),
        ])
    section_page(c, "04 · Live Gemini result", "A real analysis, captured live",
        "This screenshot is a genuine submission made while building this document — not a mock-up.",
        "04-gemini-result.png", [
            ("What it does", "Category, severity, confidence, visible observations, evidence limitations, suggested action and department."),
            ("How it works", "Gemini reads photo plus citizen text and returns structured JSON. Priority is computed separately by a deterministic formula."),
            ("Judge proof", "Garbage dumping, severity 4/10, AI confidence 85%, priority 70/100 High, duplicate merged with the existing incident. Hindi description included."),
        ], img_w=540)

    # ---- Gemini evidence ----
    new_page(c); title_block(c, "05 · Evidence", "Live Gemini test — exact values",
        "Fresh test run on 12 December 2026 through the app's own API. Photo of accumulated waste near a ghat, English citizen note, Gangaur Ghat coordinates.")
    rows = [
        ("Mode", "gemini_live_connector : gemini-2.5-flash  (real model, key held in secure vault, never in code or logs)"),
        ("Category", "garbage_dumping"),
        ("Visible severity", "6 / 10 in the API test  ·  4 / 10 in the captured UI submission (model variance, both honest)"),
        ("AI confidence", "85%  (model self-estimate, shown as a meter, labelled uncalibrated)"),
        ("Priority", "77.2 / 100 High in the API test  ·  70 / 100 High in the UI capture"),
        ("Response time", "About 2.5 seconds for the full API round trip"),
        ("Duplicate handling", "Merged with the existing incident instead of creating a second record"),
        ("Department", "Municipal Corporation / Sanitation Department"),
        ("Suggested action", "Organize a cleanup drive to clear accumulated waste from the shoreline and implement regular monitoring."),
    ]
    y = H - 168
    for k, v in rows:
        c.setFillColor(CORAL); c.setFont(FB, 12.5); c.drawString(48, y, k)
        y = para(c, v, 210, y, W - 258, size=12.5) - 8
    c.setFillColor(INK); c.setFont(FB, 12.5); c.drawString(48, y, "Hindi description")
    c.setFont("NotoDev", 13)
    c.drawString(210, y, "ऐतिहासिक संरचनाओं के पास झील के किनारे बिखरा हुआ कचरा और प्लास्टिक का मलबा।")
    y -= 34
    para(c, "Wide scenic photos honestly return “not enough evidence” instead of inventing a category. "
            "That refusal behaviour is deliberate: the system would rather ask for a closer photo than hallucinate damage.",
         48, y, W - 96, size=12.5, color=MUTED)
    c.showPage()

    section_page(c, "06 · Map", "Conservation map — Udaipur",
        "Incidents, heritage sites and photo stations, lake basins and hotspots as toggleable layers. Search and filters work on real API data.",
        "05-map.png", [
            ("What it does", "One workspace for every incident: markers, register list, filters and GeoJSON export."),
            ("How it works", "Leaflet with OpenStreetMap. Overlapping markers are offset so each stays tappable. Advanced controls hide behind “More options”."),
            ("Judge proof", "Demo records are labelled. If map tiles cannot load, a visible fallback notice explains that markers and the list still work — tiles are never faked."),
        ])
    section_page(c, "06 · Map register", "Incident register beside the map",
        "The same filtered data drives markers and list, so what you see is what you export.",
        "06-map-register.png", [
            ("What it does", "Priority-ranked incident cards with category, status, report count and coordinates."),
            ("How it works", "Category, status and priority filters plus search. “Showing X of Y” count and a one-tap clear-filters empty state."),
            ("Judge proof", "GeoJSON download is generated from the filtered incidents and verified as a valid FeatureCollection."),
        ])
    section_page(c, "07 · Heritage Memory", "Then vs. now, aligned",
        "Repeat photography from fixed stations: today's photo is aligned to the baseline before any change is claimed.",
        "07-heritage.png", [
            ("What it does", "Detects visible change on facades and ghats between a baseline photograph and today."),
            ("How it works", "OpenCV ORB feature matching with RANSAC homography aligns the pair, SSIM measures similarity, colour-aware differencing finds change regions."),
            ("Judge proof", "Poor alignment returns “inconclusive” — pixel differences are never auto-labelled as damage."),
        ])
    section_page(c, "07 · Heritage result", "Comparison result, with limits stated",
        "Seeded demo pair run live for this document. The baseline is a labelled synthetic scene, not a real historical photograph.",
        "07b-heritage-result.png", [
            ("What it does", "Alignment quality, SSIM similarity, verdict, bilingual change summary and evidence limitations."),
            ("How it works", "Alignment 0.992, SSIM 0.957, change detected in 12 regions on the demo pair."),
            ("Judge proof", "The summary says a human must decide whether change is damage, cleaning or lighting. The method name is shown: orb_ransac_homography."),
        ], img_w=540)
    section_page(c, "08 · Satellite", "The lake, measured from orbit",
        "Sentinel-2 NDWI surface-water extent across dated observations for Lake Pichola and Fateh Sagar.",
        "08-satellite.png", [
            ("What it does", "Tracks lake surface area change over time to complement street-level reports — space to street."),
            ("How it works", "NDWI from green and near-infrared bands estimates visible surface water. It does not measure depth, volume or contamination."),
            ("Judge proof", "Current values are seeded synthetic demo data, labelled on screen. Real Earth Engine processing is blocked on access and is not claimed."),
        ])
    section_page(c, "09 · Dashboard", "Human review queue",
        "AI recommends; people decide closure. The dashboard is built around that rule.",
        "09-dashboard.png", [
            ("What it does", "Totals, category breakdown, priority-ranked verification queue and admin status controls."),
            ("How it works", "Low-confidence or high-severity AI results are flagged for review. Admin actions require a token header."),
            ("Judge proof", "Seeded records are labelled demo and are not presented as verified conservation observations."),
        ])
    section_page(c, "10 · Governance", "Open register — trust by default",
        "Everything the system records is public: incidents, statuses and an audit trail of actions. No reporter name is stored or shown.",
        "10-governance.png", [
            ("What it does", "Transparency register, status workflow from Reported to Verified, audit trail, privacy and role cards."),
            ("How it works", "Audit events are append-only and recorded live: report created, duplicate merged, grievance generated, status changed."),
            ("Judge proof", "Older seeded records have no audit events and nothing is backfilled. The gap is stated, not hidden."),
        ])
    section_page(c, "10 · Governance register", "Every incident, labelled by source",
        "Live reports and seeded demo records sit in one register, clearly distinguished.",
        "11-governance-register.png", [
            ("What it does", "ID, incident, site, category, priority, status, source and date for every record."),
            ("How it works", "Served by a dedicated governance API endpoint from the same database the citizen flow writes to."),
            ("Judge proof", "A judge can trace any incident from report to audit event without an account."),
        ])

    # ---- Hindi + mobile ----
    new_page(c); title_block(c, "11 · Bilingual and mobile", "Complete Hindi, phone-first",
        "447 interface strings in both English and Hindi, zero missing. Category, status and site names translate too. Language choice persists.")
    shot(c, "12-hindi.png", 36, H - 140, 460)
    shot(c, "13-mobile-home.png", 530, H - 140, 140)
    bullets(c, [
        ("Hindi", "Full Devanagari interface, readable sizes. Only proper nouns and technical terms stay in English."),
        ("Mobile", "Bottom tab bar, large buttons, one clear action per screen. Built for a citizen standing at the ghat."),
    ], 700, H - 168, 112, size=10.5)
    c.showPage()

    # ---- Architecture ----
    new_page(c); title_block(c, "12 · Architecture", "How the system fits together",
        "One FastAPI service serves the API and the installable PWA. Simple on purpose: demo reliability over framework fashion.")
    boxes = [
        (48, 400, 150, 74, "Citizen PWA", "Photo, voice,\nGPS, Hindi/EN"),
        (248, 400, 150, 74, "FastAPI", "Validation, rate\nlimit, security"),
        (448, 452, 160, 62, "Gemini", "Vision + structured\nJSON analysis"),
        (448, 372, 160, 62, "CV services", "dHash, ORB + SSIM\nchange detection"),
        (448, 292, 160, 62, "Engines", "Duplicate merge +\npriority formula"),
        (658, 400, 140, 74, "SQLite", "Incidents, audit,\ngrievances"),
        (658, 292, 140, 62, "Outputs", "Map, dashboard,\ngovernance, PDF"),
        (248, 292, 150, 62, "Fallback", "Labelled offline\nheuristic mode"),
    ]
    for x, y, w, h, head, body in boxes:
        c.setFillColor(CARD); c.setStrokeColor(LINE)
        c.roundRect(x, y - h, w, h, 12, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont(FB, 14); c.drawCentredString(x + w/2, y - 26, head)
        c.setFillColor(MUTED); c.setFont(F, 10.5)
        for i, ln in enumerate(body.split("\n")):
            c.drawCentredString(x + w/2, y - 46 - i * 14, ln)
    c.setStrokeColor(CORAL); c.setLineWidth(2)
    for x1, y1, x2, y2 in [(198,363,248,363),(398,390,448,421),(398,363,448,341),(398,336,448,268),
                           (608,421,658,390),(608,341,658,350),(608,261,658,261),(323,326,323,292)]:
        c.line(x1, y1, x2, y2)
        c.setFillColor(CORAL); c.circle(x2, y2, 3.5, stroke=0, fill=1)
    para(c, "Gemini key handling: the key lives in a secure vault and reaches requests through a surrogate helper; it never appears in code, "
            "logs or this document. On the developer's own machine the same app reads GEMINI_API_KEY from the environment. "
            "If Gemini is unavailable, a clearly labelled offline heuristic keeps the flow working and flags human review. "
            "A PostGIS/Supabase schema is kept ready in the repo for the production path.",
         48, 208, W - 96, size=12.5, color=MUTED)
    c.showPage()

    # ---- Priority formula ----
    new_page(c); title_block(c, "12 · Priority", "Explainable priority, not a black box",
        "Every score shows its working. Evidence quality is assessed separately and never lowers the score silently.")
    factors = [("Visible severity", 35, "What Gemini sees in the photo"),
               ("Environmental impact", 25, "Category-based harm to lake or heritage"),
               ("Heritage significance", 20, "How important the site is"),
               ("Public exposure", 10, "How many people are affected"),
               ("Recurrence", 10, "Whether this keeps happening")]
    y = H - 180
    for name, pct, desc in factors:
        c.setFillColor(INK); c.setFont(FB, 14); c.drawString(48, y, name)
        c.setFillColor(MUTED); c.setFont(F, 11.5); c.drawString(48, y - 20, desc)
        c.setFillColor(HexColor("#E7E1D8")); c.roundRect(380, y - 22, 330, 16, 8, stroke=0, fill=1)
        c.setFillColor(CORAL); c.roundRect(380, y - 22, 330 * pct / 35, 16, 8, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont(FB, 15); c.drawString(726, y - 20, f"{pct}%")
        y -= 66
    para(c, "Weights are prototype assumptions, stated as such in the app — not scientifically validated. "
            "Duplicate rule: same category within 50 metres and 24 hours with a perceptual-hash match merges into one incident; "
            "uncertain pairs wait for a human. AI never closes an incident; only a verified human action does.",
         48, y - 6, W - 96, size=12.5, color=MUTED)
    c.showPage()

    # ---- Honesty ----
    new_page(c); title_block(c, "12 · Data honesty", "What is real, what is demo, what is blocked",
        "Judges should never have to guess. This page is the whole truth in one place.")
    card(c, 48, H - 140, 240, 210, "Real and verified",
         "Live Gemini photo analysis with structured output and Hindi description. Duplicate merging and priority scoring on real submissions. "
         "Heritage alignment and change detection. Governance register and audit trail. Bilingual grievance PDF. 23 of 23 automated tests passing.")
    card(c, 312, H - 140, 240, 210, "Seeded demo, labelled",
         "Eight seeded incidents, synthetic satellite values and Pillow-drawn baseline scenes exist so judges can explore immediately. "
         "Every one is labelled demo or synthetic in the interface and is never presented as a verified observation.", accent=AMBER)
    card(c, 576, H - 140, 228, 210, "Blocked, not claimed",
         "Live Earth Engine NDWI processing needs access that has not landed; the processing script is in the repo, guarded and ready. "
         "Automatic face and plate redaction is not built. Voice transcription quality is not yet verified. "
         "No automatic government submission exists — citizens submit prepared drafts themselves.", accent=GREEN)
    para(c, "Map tiles: in the sandbox browser used for these screenshots, OpenStreetMap tiles are blocked by the proxy, so the map shows "
            "markers, lake outlines and the fallback notice. The tile URL and security policy are verified correct; a real-Chrome check is on the pre-demo list.",
         48, 190, W - 96, size=12.5, color=MUTED)
    c.showPage()

    # ---- Tech + tests ----
    new_page(c); title_block(c, "13 · Engineering", "Tech stack and test evidence",
        "Chosen for demo reliability without credentials, with the production path documented.")
    card(c, 48, H - 140, 240, 200, "Stack",
         "FastAPI and SQLite backend. Vanilla installable PWA frontend, Leaflet maps self-hosted. OpenCV and Pillow for computer vision. "
         "ReportLab for grievance PDFs. Docker and CI included. PostGIS schema ready for scale-up.")
    card(c, 312, H - 140, 240, 200, "Google technology",
         "Gemini multimodal analysis as the core intelligence: photo, voice and text in one structured call. "
         "Google AI Studio prototype explored in parallel; its best ideas — governance register, layer toggles, demo samples — were merged into this app.")
    card(c, 576, H - 140, 228, 200, "Design",
         "Layout system after Kole Jain's “7 Modern UI Layouts”, read from his actual Figma file via the Figma MCP. "
         "Geist, Instrument Serif italic, DM Sans and Geist Mono type system. Magic UI mechanisms adapted to vanilla, MIT attribution kept.")
    para(c, "Tests: 23 of 23 passing — report flow, duplicate merge, priority formula, heritage comparison, grievance generation, "
            "governance and GeoJSON endpoints, Gemini connector parsing and fallback, frontend contracts for language and routing. "
            "Developer skills applied for the audit: Anthropic webapp-testing and frontend-design; systematic-debugging, "
            "test-driven-development and verification-before-completion from obra/superpowers.",
         48, 215, W - 96, size=12.5, color=MUTED)
    c.showPage()

    # ---- Status + roadmap + credits ----
    new_page(c); title_block(c, "13 · Status", "Submission status and what comes next",
        "Build with Gemini Mini Hackathon — submission deadline 17 December 2026, live pitch for the top 10 on 20 December in Udaipur.")
    card(c, 48, H - 140, 240, 190, "Done",
         "Complete app with six sections. Live Gemini verified end to end. Complete Hindi. Pitch deck built with speaker notes. "
         "This showcase. Repository secret-scanned and push-ready.")
    card(c, 312, H - 140, 240, 190, "Next, before deadline",
         "GitHub push, then repo link and QR into the deck. Two-minute demo video. Real-Chrome map tile check. "
         "One close-up waste photograph from Udaipur for the demo. Rehearsal with the offline fallback.", accent=AMBER)
    card(c, 576, H - 140, 228, 190, "Roadmap",
         "Earth Engine live NDWI. Face and plate redaction. Municipal pilot with one ward and real photo stations. "
         "PostGIS deployment and public QR stations at the ghats.", accent=GREEN)
    para(c, "Credits and licences: Udaipur photography by Jakub Hałun (CC BY-SA 4.0) and Mustang Joe (CC0) via Wikimedia Commons, "
            "attributed in the app and on the cover. Magic UI components adapted under MIT. Layout inspiration from Kole Jain's public "
            "Figma file and resources; no brand, text or logos copied. Anthropic skills Apache 2.0; obra/superpowers MIT. "
            "Built by Vikram Kumar Shukla. Every smartphone becomes a conservation sensor.",
         48, 225, W - 96, size=12.5, color=MUTED)
    c.showPage()
    c.save()
    print("pages", page_no, "->", OUT, os.path.getsize(OUT))

if __name__ == "__main__":
    main()
