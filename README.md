# DHAROHAR AI

**Every Smartphone Becomes a Conservation Sensor.**
Space-to-Street Conservation Intelligence for Udaipur's lakes and heritage — citizen photo/voice reports, Gemini analysis, heritage repeat-photography comparison, duplicate consolidation, explainable priority, map dashboard, satellite NDWI pipeline, one-tap Sampark filing (WhatsApp/181/copy, PDF as record), and human-approved resolution verification.

Built solo for the Build with Gemini Mini Hackathon (GDG/CCD Udaipur): submission 17 Dec 2026, pitch 20 Dec 2026.

**Live app:** https://dharohar-ai.onrender.com

**Repository:** https://github.com/Vikram-Shukl/dharohar-ai (public, `main` branch)
**Pitch deck:** `docs/pitch-deck/DHAROHAR-AI-pitch-deck.pdf` / `.pptx` (8 slides, repo QR on slide 8)

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # optional: set GEMINI_API_KEY (own machine) + ADMIN_TOKEN
uvicorn app.main:app --app-dir apps/api --host 0.0.0.0 --port 8000
# Citizen PWA + admin dashboard: http://localhost:8000
# Health: http://localhost:8000/health · API docs: http://localhost:8000/docs
```
Or Docker: `docker compose up --build` (see `docs/DEPLOYMENT.md` for Cloud Run).

Live Gemini has two routes: `GEMINI_API_KEY` env on your own machine (mode `gemini:<model>`), or `GEMINI_CONNECTOR=1` on the Muse VM where the key stays in Secure Vault and a helper calls with a surrogate credential (mode `gemini_live_connector:<model>`, verified live 2026-12-12). With neither, the app runs end-to-end on a clearly labelled offline heuristic (`offline_heuristic`) — it never disguises heuristic output as Gemini.

## How it works
1. **Report** — QR/photo/voice (Hindi or English)/GPS-or-manual pin, review before submit. No install.
2. **Analyse** — Gemini structured output validated by Pydantic (category, observations, severity, limitations, department, bilingual text), or labelled heuristic fallback.
3. **Consolidate** — duplicates matched on 50 m + 24 h + category + perceptual image hash; evidence preserved; uncertain matches need human confirmation.
4. **Prioritise** — deterministic 0–100 score with per-factor explanation; evidence quality separate.
5. **Remember** — Heritage Memory: baseline vs current photo, alignment + SSIM + change highlight; poor alignment returns *inconclusive*, not "damage".
6. **Watch** — Sentinel-2 NDWI Earth Engine script (`scripts/earth_engine_ndwi.py`) for lake surface-water area.
7. **Act** — one-tap filing: complaint ready in Hindi/English, share photo + text to Rajasthan Sampark on WhatsApp (94610 67924), call 181, or copy-paste to the portal; PDF is a record copy only. Citizen taps send; no auto-submission. Admin verifies, tracks lifecycle, and approves closure after resolution-photo comparison.

**One-tap filing (no double effort):** DHAROHAR taiyaar karta hai, ek tap mein Sampark tak. After analysis the complaint text is ready in Hindi/English (category, site, GPS + Maps link, priority, description, incident ID). The primary button uses the phone's native share sheet (Web Share API) with the actual report photo attached — the citizen picks WhatsApp and the Rajasthan Sampark chat (94610 67924) and taps send; no PDF upload, no re-typing. Fallbacks: a `wa.me` link with the text pre-filled (photo attached manually in WhatsApp), a `tel:181` call button with a read-out script, and copy-paste for the Sampark portal. The PDF remains only as a record copy. DHAROHAR never auto-submits to the government; the citizen always taps send themselves.

Architecture and agent workflow: `docs/ARCHITECTURE.md`. Stack: FastAPI + SQLite default (Postgres/PostGIS schema in `database/`), vanilla PWA + Leaflet/OpenStreetMap, Pillow/numpy CV (dHash/SSIM, ORB if OpenCV present), ReportLab PDF, Docker. Deviations from the original Next.js/Supabase/Google Maps plan are documented in `docs/TECHNICAL_DECISIONS.md`.

## Honest status
| Area | Status |
|---|---|
| Citizen reporting, duplicate/priority engines, map, admin, grievance/PDF, resolution | Implemented; backend/integration QA executed 2026-12-12, **26/26 tests passed** (`docs/QA_REPORT.md`) |
| Gemini live analysis | **Verified live 2026-12-12** via Secure Vault connector (text + vision + audio report, structured JSON); `GEMINI_API_KEY` route for own machine; labelled heuristic fallback |
| Satellite NDWI | Script written, **not run** — no Earth Engine credentials; dashboard values are seeded synthetic demo data, labelled as such |
| Supabase/PostGIS, Google Maps | Schema provided / Leaflet-OSM used; no credentials available |
| P1 features (14 of 80 requirements) | Deferred by plan |

Full matrix: `docs/REQUIREMENTS_TRACEABILITY.md` (59 implemented, 7 blocked, 14 deferred; backend/integration subset verified 25/25 on 2026-12-12, browser/manual rows stay IMPLEMENTED until separately verified). Seeded demo records are labelled `seeded_demo` everywhere; satellite surface area is never presented as volume, depth, or live monitoring.

## Demo
5-minute script + wifi/Gemini failure fallbacks: `docs/DEMO_PLAN.md`. Judge summary: `docs/PITCH.md`.

## Screenshots
Captured in `docs/screenshots/` — UI v6 home and dashboard, live Gemini result (`v6-gemini-live.png`), report flow, map and satellite panel. Earlier UI versions are kept there for the design audit trail.

## Docs
`docs/PRD.md` · `IMPLEMENTATION_PLAN.md` · `ARCHITECTURE.md` · `REQUIREMENTS_TRACEABILITY.md` · `TECHNICAL_DECISIONS.md` · `TEST_PLAN.md` · `SECURITY_PLAN.md` · `DEMO_PLAN.md` · `DESIGN_SYSTEM.md` · `REPOSITORY_RESEARCH.md` · `SKILLS_USED.md` · `BUG_TRACKER.md` · `QA_REPORT.md` · `HACKATHON_JUDGE_REVIEW.md` · `PITCH.md` · `DEPLOYMENT.md` · `datasets/README.md`

## Tests
```bash
pytest -q
```
CI (`.github/workflows/ci.yml`) runs backend tests, a JS syntax check, and a basic secret scan. Results belong in `docs/QA_REPORT.md` — unexecuted tests are recorded as BLOCKED, never passed.
