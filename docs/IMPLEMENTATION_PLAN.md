# Implementation Plan

Solo builder, 11–17 Dec 2026 (submission Thu 17 Dec 11:59 PM IST), pitch Sun 20 Dec. Rule: complete P0 end-to-end workflows before any P1; a working narrow demo beats a broad broken one.

## Architecture actually being built (see TECHNICAL_DECISIONS.md)
FastAPI + SQLite default (Postgres/PostGIS schema in `database/` for Supabase), vanilla PWA frontend + Leaflet/OSM served by FastAPI, Gemini REST when `GEMINI_API_KEY` is set else a **labelled** offline heuristic, Pillow/numpy CV (dHash/SSIM; ORB if OpenCV present), ReportLab PDF, Docker. No Supabase / Earth Engine / Google Maps credentials available — those paths are BLOCKED with transparent fallbacks. Live Gemini is **verified** (2026-12-12 connector route; 2026-12-13 deployed on Render with `GEMINI_API_KEY` set by the builder).

## Phases
| Phase | Work | Exit criterion |
|---|---|---|
| 0 Research/plan | PRD traceability, stack deviations, design tokens | Docs in `docs/` |
| 1 Foundation | FastAPI app, SQLite schema, PWA shell, health endpoint, tests scaffold | App boots, `/health` OK |
| 2 Citizen reporting | Camera/upload, voice, GPS+manual pin, Hindi/English, QR deep link, guest rate limit, review screen | Report submittable on phone viewport |
| 3 AI intelligence | Gemini REST + Pydantic validation + labelled heuristic fallback, department directory | Structured analysis returned; failure state safe |
| 4 Heritage + incident intelligence | Baseline photos, dHash/SSIM (+ORB if available), duplicate engine, priority engine, Leaflet map + filters + hotspots | Controlled pair aligns or returns inconclusive; duplicates flagged, not auto-merged on proximity |
| 5 Governance | Admin dashboard, lifecycle + audit, bilingual grievance, PDF, Sampark redirect, resolution upload/compare | PDF downloads with readable Devanagari |
| 6 Satellite | `scripts/earth_engine_ndwi.py` (real EE code, not run — no credentials), seeded+synthetic dated observations labelled as such | Dashboard shows labelled demo observations; no fake measurements claimed |
| 7 Design audit | Browser screenshots desktop+mobile, anti-generic check, a11y pass | DESIGN_AUDIT notes; no dead controls |
| 8 QA | Unit/integration/E2E per TEST_PLAN, security checks, failure simulation | QA_REPORT filled with real results |
| 9 Deploy/demo | Docker image, local fallback dataset, demo script rehearsal, submission assets | Clean-machine run from README |

## Day-by-day (11–17 Dec)
- **Fri 11 Dec:** Foundation + citizen reporting + AI path (heuristic first, Gemini wiring). Docs/infra. *Risk: scope — freeze feature list tonight.*
- **Sat 12 Dec:** Heritage comparison, duplicate + priority engines, map. First end-to-end report → dashboard.
- **Sun 13 Dec:** Admin dashboard, grievance + PDF (test Hindi shaping early — known risk), resolution flow.
- **Mon 14 Dec:** Satellite fallback UI + EE script, QR stations, polish design audit, mobile pass.
- **Tue 15 Dec:** QA day: test suite, security checks, failure modes (Gemini down, GPS denied, bad file). Fix critical/high only.
- **Wed 16 Dec:** Deploy (Docker/Cloud Run if credentials allow, else local + recorded backup), screenshots, pitch deck, demo rehearsal ×3, README final.
- **Thu 17 Dec:** Buffer + submission before evening; no new features. Verify submitted links open logged-out.
- **18–19 Dec:** Pitch rehearsal, Q&A prep (limitations slide ready), offline demo kit on laptop + phone hotspot.
- **Sun 20 Dec:** Pitch.

## Dependencies / blockers
| Dependency | Status | Fallback |
|---|---|---|
| `GEMINI_API_KEY` in env | DONE — set in Render Environment 2026-12-13, live analysis verified on the deployed app | Labelled offline heuristic if Gemini is unreachable |
| Supabase project | BLOCKED — no credentials | SQLite default; PostGIS schema provided |
| Earth Engine access | BLOCKED — no credentials | Seeded synthetic observations, labelled; EE script ready to run |
| Google Maps API key | BLOCKED | Leaflet + OpenStreetMap |
| Historical baseline photos w/ rights | Partial — curated demo pairs | Controlled synthetic pairs, labelled |
| Hosting account | TBD | Docker local run + recorded demo |

## Acceptance
Per-requirement status lives in REQUIREMENTS_TRACEABILITY.md. A requirement is done only when its test passes; code existing ≠ verified.
