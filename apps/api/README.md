# DHAROHAR AI — API

FastAPI modular monolith. SQLite by default (documented hackathon deviation
from Supabase/PostGIS for demo reliability; `DATABASE_URL=sqlite:///...`
supported, Postgres not wired). Pillow + NumPy CV (dHash, block SSIM) with
OpenCV ORB + RANSAC homography alignment when `opencv-python-headless` is
installed, phase-correlation fallback otherwise. Poor alignment returns
`inconclusive`, never invented change.

## Run

From the repo root (`~/workspace/dharohar-ai`):

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn app.main:app --app-dir apps/api --port 8000
```

Then: `curl http://127.0.0.1:8000/health` and open
`http://127.0.0.1:8000/docs`. If `apps/web/public/index.html` exists it is
served at `/` by the same process (mounted last).

## Gemini

Set `GEMINI_API_KEY` (and optionally `GEMINI_MODEL`, default
`gemini-2.5-flash`) in the environment. Analysis then calls the Gemini REST
API with image + optional audio; output is Pydantic-validated. Without a key
(or on API failure) a transparent offline keyword/image-stats heuristic runs,
`analysis.mode` says `offline_heuristic`, and `human_review_required=true`.
No AI result is ever fabricated. Live Gemini was NOT tested during the build
(no key available).

## Admin

`PATCH /api/v1/incidents/{id}/status` requires header
`X-Admin-Token: $ADMIN_TOKEN` (default `demo-admin` — change it).
Lifecycle transitions are enforced; every change is audit-logged.

## Data honesty

Seeded incidents carry `source_type="seeded_demo"`. Satellite rows are
synthetic demo values, explicitly labeled NOT Sentinel-2/Earth Engine
measurements. Demo baseline images in `data/demo/` are Pillow-drawn scenes
labeled synthetic. Grievances are drafts for manual submission at
https://sampark.rajasthan.gov.in/ — never auto-submitted.

## Tests

```bash
.venv/bin/python -m pytest apps/api/tests -q
```

Covers priority scoring, dHash duplicates, haversine, status transitions,
schema validation, auth rejection, invalid uploads, duplicate merge via
TestClient, comparison change/inconclusive, grievance + PDF, resolution,
nearby search, and media path-traversal protection.

## Layout

- `app/main.py` — routes, security headers, rate limit, static frontend mount
- `app/agents/` — ReportingOrchestrator + Multimodal/Conservation/
  Environmental/Grievance/Resolution workflow classes; `adk_adapter.py`
  exposes them via Google ADK when `google-adk` is installed (guarded import)
- `app/services/` — analysis (Gemini/heuristic), cv, priority, geo, grievance/PDF
- `app/core/` — config, SQLite schema + seed data
- `data/uploads/`, `data/demo/` — uploaded media (random names) and demo baselines
