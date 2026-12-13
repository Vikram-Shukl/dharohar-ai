# Bug Tracker

Severity: Critical = security/data-loss/workflow dead · High = P0 feature failure · Medium = partial/usability · Low = cosmetic. A bug is resolved only after fix + regression test + re-run.

Template: `ID | Title | Severity | Repro | Expected | Actual | Root cause | Fix | Regression test | Status`

## Known limitations entered as tracked items (not hidden)
| ID | Title | Severity | Status | Notes |
|---|---|---|---|---|
| LIM-001 | Live Gemini verification | High | RESOLVED 2026-12-13 | Verified 2026-12-12 via Secure Vault connector and 2026-12-13 on deployed Render app (mode `gemini:gemini-2.5-flash`, confidence 0.85, 3.5 s); heuristic fallback stays labelled |
| LIM-002 | Earth Engine NDWI not run — no EE credentials; dashboard satellite values are seeded synthetic, labelled | High | BLOCKED | `scripts/earth_engine_ndwi.py` ready; FR-051…057 BLOCKED |
| LIM-003 | SQLite runtime: no PostGIS/RLS enforcement; haversine proximity; token admin auth | Medium | OPEN (accepted) | Postgres schema in `database/`; see TECHNICAL_DECISIONS #1 |
| LIM-004 | ORB alignment only if OpenCV installed; otherwise viewpoint-shifted pairs return inconclusive | Medium | OPEN (accepted) | Safe failure by design |
| LIM-005 | Heuristic analysis cannot transcribe voice or truly classify; template Hindi | Medium | OPEN (accepted) | Always labelled `offline_heuristic`; human review required |
| LIM-006 | Historical baseline photos are controlled demo pairs, not verified archival imagery with rights | Medium | OPEN | Replace with licensed/curated photos + attribution before real deployment |
| LIM-007 | Department directory is small and curated; routing must be verified with authorities before real use | Medium | OPEN | Grievance is a draft; citizen submits on Sampark |
| LIM-008 | OSM tile usage fine for demo; needs provider/attribution plan at scale | Low | OPEN | |
| LIM-009 | Hindi PDF shaping (ReportLab + Devanagari) pending QA-011 verification | High | OPEN | Fallback: English PDF + Hindi text |
| LIM-010 | P1 features deferred (FR-010/011/012/021/022/031/032/041/042/050/058/059/066/080) | Low | DEFERRED | By plan; P0 first |

## Defects found in QA
_None recorded yet — QA run pending. Add rows here with repro steps as found; do not delete fixed rows._

## Integration bugs found & fixed 2026-12-11
- BUG-INT-001 (High): Heritage comparison missed color-only changes (graffiti/algae) because diff was grayscale-only. Fix: color-aware max-channel diff on homography-warped RGB. Verified: change_detected, 12 regions, tests still 14/14.
- BUG-INT-002 (High): CSP blocked Leaflet CDN + fonts, map blank. Fix: self-host Leaflet 1.9.4 in vendor/, CSP allowlist OSM tiles + Google Fonts.
- BUG-INT-003 (Medium): Dockerfile/README entrypoint `apps.api.main:app` wrong. Fix: `uvicorn app.main:app --app-dir apps/api`.
- OPEN: OSM tiles blank in headless screenshot despite 200 via curl; verify in real Chrome before demo; fallback is marker/list view which works.

- BUG-INT-004 (High): UI report submit sent `latitude/longitude` but API requires `lat/lng`; every UI submission 422'd. Found during Gemini live E2E 2026-12-12. Fix: append both `lat/lng` and `latitude/longitude`. Verified: UI submit returned live Gemini result, screenshot v6-gemini-live.png.
