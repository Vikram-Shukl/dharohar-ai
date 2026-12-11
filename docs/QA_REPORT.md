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
