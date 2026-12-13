# QA Report

**Status: EXECUTED (backend + integration).** Latest run 2026-12-13: `pytest apps/api/tests -q` -> **30 passed, 0 failed**. Live Gemini VERIFIED 2026-12-12 via Secure Vault connector and 2026-12-13 on the deployed Render app (garbage_dumping, confidence 0.85, 3.5 s; `/health` mode `gemini:gemini-2.5-flash`, `sampark_email_configured: true`). Earth Engine, real-device camera/GPS and axe scan remain BLOCKED/unverified. Target metrics are never copied here as results.

## Run metadata
- Date/time (IST): _pending_
- Build/commit: _pending_
- Environment: _pending (local/Docker, Gemini key present? yes/no)_
- Tester: _pending_

## Summary counts
| Metric | Value |
|---|---|
| Total tests planned | 30 backend + QA-001..020 scenarios |
| Executed | 30 backend tests + live integration checks |
| Passed | 30 |
| Failed | 0 |
| Blocked | Earth Engine, real-device, axe |
| Pass rate | 100% of executed backend tests |
| Open critical defects | 0 known |
| Open high defects | 0 known |

## PRD QA scenarios (QA-001…QA-020, see TEST_PLAN.md)
| ID | Result | Evidence / notes |
|---|---|---|
| QA-001…QA-020 | Partially executed | Live Gemini report flow verified 2026-12-12/13 (QA-001/003 path); heritage comparison 5/5 change_detected; QA-014 labelled fallback verified; remaining scenarios not formally run |

## Unit / integration / E2E
| Suite | Command | Result | Notes |
|---|---|---|---|
| Backend unit | `.venv/bin/python -m pytest apps/api/tests -q` | **30 passed** (2026-12-13; 14 on 2026-12-11, then connector-mode, governance/GeoJSON, filing-channel and sample tests) | priority, haversine, dHash, SSIM, comparison, schema, lifecycle, report+duplicate merge, auth, grievance PDF, resolution |
| Frontend check | node syntax check (CI) | BLOCKED — not run | |
| E2E desktop+mobile | Playwright/manual per TEST_PLAN | BLOCKED — not run | Attach screenshots to `docs/screenshots/` |

## AI evaluation
Dataset: see `datasets/README.md` (30–50 images planned). **No accuracy numbers exist yet.** Record separately for Gemini mode vs heuristic mode: classification accuracy, per-category precision/recall, structured-output validity, duplicate precision, false merges, unsupported-claim rate, latency. Targets: ≥85% classification, ≥90% duplicate precision — targets, not results.

## Accessibility / security / performance
Axe scan: BLOCKED. Security tests (QA-012/016/017 + TEST_PLAN list): BLOCKED. Performance measurements: BLOCKED. Dependency scan: BLOCKED.

## Defects
Log in BUG_TRACKER.md; summarise counts here after the run.

## Executed run — 2026-12-11 (integration verification by lead agent)
- Backend unit/integration: **14 passed, 0 failed** (`pytest apps/api/tests -q`).
- Live boot verified: `/health`, `/`, `/api/v1/sites`, `/api/v1/dashboard/summary` (8 seeded demo incidents), report POST -> floating_plastic_waste severity 7 priority 76 high, identical second report -> duplicate_status=merged into same incident, grievance generate (Hindi+English), PDF download 200 `%PDF-1.4` 19,986 bytes, admin PATCH 401 without token / 200 with token, QR endpoint returns PNG base64, site history returns labeled synthetic baseline.
- Heritage comparison: ORB+RANSAC alignment_quality 0.951; graffiti-style color change initially MISSED (grayscale-only diff, luminance-similar colors) -> fixed with color-aware max-channel diff on homography-warped RGB -> verdict change_detected with 12 change regions. Regression covered by existing comparison tests (14 passed after fix).
- Browser screenshots captured headless Chrome: report desktop/mobile, map, dashboard, satellite (docs/screenshots/). Found+fixed: CSP blocked Leaflet CDN and OSM tiles -> Leaflet self-hosted in apps/web/public/vendor/, CSP allows tile.openstreetmap.org + Google Fonts. Map markers/filters/list verified in screenshot; tile rendering in headless capture still blank (tiles return 200 via curl; verify in real browser).
- NOT verified: Earth Engine (no access), voice transcription quality (audio accepted in live call, content not explicitly referenced by model), real-device camera/GPS, Hindi PDF shaping quality beyond Devanagari font embedding.

## Gemini live run 2026-12-12 (Secure Vault connector)
- Route: `GEMINI_CONNECTOR=1`, helper `~/workspace/custom-connectors/custom.gemini/bin/gemini_call.py`, surrogate credential, real key never in app/helper/logs. Requested model `gemini-2.5-flash` (API reported modelVersion `gemini-3.5-flash-lite` on text test).
- Text test: prompt `Reply with exactly: DHAROHAR GEMINI LIVE` -> exact reply received.
- Vision test: `gangaur-ghat.jpg` + Hindi citizen text -> structured JSON parsed: category `unknown_insufficient_evidence` (honest: wide shot, waste not visible), severity 0, confidence 0.85, Hindi description generated, mode `gemini_live_connector:gemini-2.5-flash`.
- E2E report POST (photo + Hindi text + synthetic flite WAV audio): mode `gemini_live_connector:gemini-2.5-flash`, category `unknown_insufficient_evidence`, severity 1.0, confidence 0.4, priority 44.5 medium. UI submit re-run: confidence 85%, priority 49, duplicate merged. Screenshot `docs/screenshots/v6-gemini-live.png`.
- Confidence is the model uncalibrated self-estimate, labelled as AI confidence in UI; None in offline mode.
- Bug found+fixed during E2E: frontend sent `latitude/longitude`, backend expects `lat/lng` (BUG-INT-004); UI report submit was failing 422.

## v7 AI Studio merge run 2026-12-12
- Backend: pytest **18/18** (new: governance register + audit trail events
  report_created/duplicate_merged/grievance_generated/status_changed;
  GeoJSON FeatureCollection + priority filter). node --check OK.
- Live boot `GEMINI_CONNECTOR=1`: /health gemini_live_connector; governance
  register returned 14 incidents (6 live, 8 seeded_demo labelled), audit
  events present; /api/v1/incidents.geojson = application/geo+json,
  13-14 Point features with category/status/priority/source_type.
- Playwright (headless Chromium): demo sample card filled photo+note+coords+site,
  flow progress 1-3 done / 4 current; submit showed step indicator + elapsed
  timer (2s, Gemini step active); real Gemini result rendered (category
  unknown_insufficient_evidence on wide scenic sample photo, confidence 40%,
  human review flagged) - honest, not faked.
- Map: More options/Filters toggle, layer switches (incidents/sites/lake
  basins approx./hotspots), "Showing 14 of 14" count, GeoJSON button present.
- Hindi: i18n audit EN=HI=447 keys, 0 missing either way, all HTML data-i18n
  keys present, category/status/factor/site labels localized; language
  persists across reload (localStorage + html lang=hi verified). Screenshot
  v7-hindi.png. Remaining English in Hindi mode: proper nouns (DHAROHAR,
  Gemini, GeoJSON, NDWI, site/photo credits), incident titles stored as data,
  audit detail strings, dates.
- Screenshots viewed + iterated (toggle-switch layout, mobile 6-tab bar,
  scroll-margin): v7-governance, v7-map, v7-report-samples,
  v7-report-result, v7-hindi, v7-mobile.
- NOT verified: OSM tiles still blank in headless capture (known; lake polygon
  + markers render), real-device camera/GPS, face/plate auto-redaction NOT
  built (stated in Governance privacy card).

## v8 developer-skills audit (2026-12-12)
Method: webapp-testing (Playwright, anthropics/skills) + systematic-debugging (obra/superpowers).
- Console/page errors on load: none from app code. Failed requests were Google Fonts and OSM
  tiles with `ERR_TUNNEL_CONNECTION_FAILED` — the sandbox browser has no direct egress; the same
  tile URL returns HTTP 200 via curl and CSP already allows `tile.openstreetmap.org`. Root cause
  is the test environment, not the app. Real-browser tile check still recommended before demo.
- Bugs found and fixed: (1) no `hashchange` routing, (2) silent tile failure, (3) validation
  message not announced/visible, (4) muted-text contrast 4.49:1, (5) decorative images not
  `aria-hidden`. Each fix re-verified in headless Chromium (hash switch works, tile fallback
  banner shows, validation alert text correct, default language `en`, zero page errors).
- Tests: pytest **25/25** (5 new frontend contract tests). Live Gemini smoke report verified
  (`gemini_live_connector:gemini-2.5-flash`). Mobile 390px: no horizontal overflow.
- Screenshots: `docs/screenshots/v8-home-en.png`, `v8-map-en.png`, `v8-governance-en.png`.

## Live deployment QA — 2026-12-13 (Render, real, no simulation)
- Found: report POST hung >100 s on Render (gemini-2.5-flash thinking +
  full-size image + sync handler blocking event loop). Fixed: thinkingBudget=0,
  maxOutputTokens cap, 1024px image downscale, explicit httpx timeouts,
  threadpool analysis, error logging. Retest: HTTP 200 in 3.5 s,
  mode gemini:gemini-2.5-flash, garbage_dumping, severity 4, confidence 0.85.
- Duplicate re-submit merged (hamming 0, priority recomputed 62.2 -> 66.2).
- Gangaur wide shot: unknown_insufficient_evidence, severity 0, confidence 0.8 (honest).
- Audio WAV part accepted, analysis returned in 2.4 s (tone file; speech
  transcription quality still unverified).
- Found: Heritage baselines missing for sites 2/4 (404), site 3 ghat scene
  inconclusive (flat bands, no ORB keypoints). Fixed: baselines for all 5
  sites + masonry texture; regression test added. Tests 25/25.
- Grievance EN+HI generated, PDF %PDF-1.4; admin PATCH 401 without/with wrong
  token; bad coords 422; wrong file type 415; GeoJSON FeatureCollection;
  governance register + audit events include live reports; OSM tile HTTP 200,
  CSP allows tiles (sandbox browser proxy blocks tile images; fallback notice shows).
## Filing channels + map QA — 2026-12-13 (later)
- Three filing channels live: WhatsApp photo share (fastest), 181 call with
  prepared script, automated email (photo + PDF, system sends after name +
  mobile; `sampark_email_configured: true` on Render; no test email sent to
  Sampark, as that would be a fake complaint).
- Map back on OpenStreetMap tiles (CARTO now needs an API key); roads and
  labels verified in the user's Chrome. One close-up waste sample only,
  honestly labelled illustrative; live Gemini: garbage_dumping, severity 5,
  confidence 0.85, priority 64.
- Tests re-run 2026-12-13: pytest **30/30 passed**. Deck, README and
  submission package synced to 30/30.
