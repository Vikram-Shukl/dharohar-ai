# Technical Decisions & Deviations from PRD stack

Each deviation: PRD said → we built → why → impact / path back.

## 1. SQLite default instead of Supabase Postgres/PostGIS
PRD: Supabase + PostGIS + RLS + Supabase Auth/Storage. **Built:** SQLite via FastAPI; full Postgres/PostGIS schema + RLS sketch in `database/migrations/001_init.sql`. **Why:** no Supabase credentials available; a demo that boots anywhere beats a blocked integration. Proximity uses haversine in Python (equivalent at 50 m radius scale). **Impact:** no RLS enforcement or spatial indexes at runtime; auth is a simple admin token check. **Path back:** point `DATABASE_URL` at Supabase, run migration, swap haversine for `ST_DWithin`.

## 2. Vanilla PWA instead of Next.js + Tailwind + shadcn
PRD: Next.js/TypeScript/Tailwind/shadcn/Motion. **Built:** dependency-light vanilla HTML/CSS/JS PWA served by FastAPI. **Why:** solo builder, 7 days; zero build step = zero build failure on demo day, instant load on cheap phones, one deployable. Design system (tokens/typography) is implemented in plain CSS. **Impact:** less component reuse, manual state handling; acceptable at this screen count. **Path back:** port screens to Next.js post-hackathon; API contract unchanged.

## 3. Leaflet/OpenStreetMap instead of Google Maps
**Why:** no Google Maps API key/billing. Leaflet gives clustering, filters, heat layer. **Impact:** OSM tile usage policy — fine for demo, needs a tile provider/attribution plan at scale. Google Maps remains a drop-in swap behind the map module.

## 4. Gemini REST + labelled heuristic fallback; ADK pattern, not ADK runtime
PRD: Google ADK + Gen AI SDK. **Built:** direct Gemini REST calls with Pydantic-validated structured output when `GEMINI_API_KEY` is set; otherwise a deterministic offline heuristic (filename/colour/keyword signals) whose output is labelled `analysis_source="offline_heuristic"` in API and UI. Agent roles/tools follow the ADK pattern as Python services. **Why:** the demo must not die if wifi/quota fails. Live Gemini is **verified**: 2026-12-12 via the Secure Vault connector, and 2026-12-13 on the deployed Render app (`GEMINI_API_KEY` in Render Environment, `/health` mode `gemini:gemini-2.5-flash`, garbage_dumping severity 4, confidence 0.85, 3.5 s). **Impact:** heuristic classification is weak by design and says so; ADK evaluation tooling not used. **Path back:** optionally re-host agents on ADK post-hackathon.

## 5. Pillow/numpy CV: dHash + SSIM; ORB only if OpenCV present
PRD: OpenCV ORB+RANSAC homography, scikit-image SSIM, ImageHash. **Built:** dHash (perceptual, for duplicates) and SSIM + difference mask with numpy/Pillow; ORB alignment attempted only when OpenCV is importable, else comparison reports alignment quality honestly and can return `inconclusive`. **Why:** OpenCV wheels are heavy and a common Docker/demo failure; dHash/SSIM cover duplicate + change-highlight needs. **Impact:** viewpoint-shifted pairs are more likely inconclusive (safe failure). **Path back:** `pip install opencv-python-headless` enables the ORB path already coded for.

## 6. Satellite: EE script provided, demo data seeded+synthetic
PRD: live Earth Engine Sentinel-2 NDWI. **Built:** `scripts/earth_engine_ndwi.py` (real EE code: Sentinel-2 SR, SCL/QA60 cloud mask, NDWI=(B3−B8)/(B3+B8), area via `pixelArea`) — **not run**, no EE credentials. Dashboard observations are seeded synthetic values labelled `seeded_demo` / "demonstration data, not a measurement". **Why:** honesty rule — never fabricate satellite measurements. **Impact:** FR-051…057 are BLOCKED, not passed. **Path back:** register EE project, run script, replace seed rows with dated exports.

## 7. ReportLab PDF with embedded Devanagari
Chosen per PRD. Hindi shaping is a known risk — tested early (QA-011); fallback is English PDF + Hindi text download if shaping fails.

## 8. Docker single image, Cloud Run target
One container, uvicorn, `PORT` env honoured. No compose services needed for SQLite demo; `docker-compose.yml` provided for local convenience + optional Postgres profile.

## Rejected for MVP
SAM2, COLMAP/3D, blockchain, Kubernetes, pgvector embeddings, native apps — per PRD non-objectives; revisit only after P0 passes.
