# QA Report

**Status: NOT YET EXECUTED.** This file is the recording template. Fill it only with real runs (date, build/commit, command, evidence). Anything not run stays BLOCKED. Do not copy target metrics here as results.

## Run metadata
- Date/time (IST): _pending_
- Build/commit: _pending_
- Environment: _pending (local/Docker, Gemini key present? yes/no)_
- Tester: _pending_

## Summary counts
| Metric | Value |
|---|---|
| Total tests planned | _pending_ |
| Executed | 0 |
| Passed | 0 |
| Failed | 0 |
| Blocked | all, until run |
| Pass rate | n/a |
| Open critical defects | unknown until run |
| Open high defects | unknown until run |

## PRD QA scenarios (QA-001…QA-020, see TEST_PLAN.md)
| ID | Result | Evidence / notes |
|---|---|---|
| QA-001…QA-020 | BLOCKED — not run | QA-001/003 additionally blocked on live Gemini key; QA-014 expects labelled fallback |

## Unit / integration / E2E
| Suite | Command | Result | Notes |
|---|---|---|---|
| Backend unit | `pytest` | BLOCKED — not run | |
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
