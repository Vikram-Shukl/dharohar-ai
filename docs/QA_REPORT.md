# QA Report

**Status: EXECUTED (backend + integration).** Latest run 2026-12-12: `pytest apps/api/tests -q` -> **14 passed, 0 failed**. Live Gemini, Earth Engine, real-device camera/GPS and axe scan remain BLOCKED/unverified (see below). Target metrics are never copied here as results.

## Run metadata
- Date/time (IST): _pending_
- Build/commit: _pending_
- Environment: _pending (local/Docker, Gemini key present? yes/no)_
- Tester: _pending_

## Summary counts
| Metric | Value |
|---|---|
| Total tests planned | 14 backend + QA-001..020 scenarios |
| Executed | 14 backend tests + live integration checks |
| Passed | 14 |
| Failed | 0 |
| Blocked | Live Gemini, Earth Engine, real-device, axe |
| Pass rate | 100% of executed backend tests |
| Open critical defects | 0 known |
| Open high defects | 0 known |

## PRD QA scenarios (QA-001…QA-020, see TEST_PLAN.md)
| ID | Result | Evidence / notes |
|---|---|---|
| QA-001…QA-020 | BLOCKED — not run | QA-001/003 additionally blocked on live Gemini key; QA-014 expects labelled fallback |

## Unit / integration / E2E
| Suite | Command | Result | Notes |
|---|---|---|---|
| Backend unit | `.venv/bin/python -m pytest apps/api/tests -q` | **14 passed** (2026-12-11, re-run 2026-12-12) | priority, haversine, dHash, SSIM, comparison, schema, lifecycle, report+duplicate merge, auth, grievance PDF, resolution |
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
- NOT verified: live Gemini (no GEMINI_API_KEY in env), Earth Engine (no access), voice transcription (stored only in heuristic mode), real-device camera/GPS, Hindi PDF shaping quality beyond Devanagari font embedding.
