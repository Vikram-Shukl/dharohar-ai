# Test Plan

Rule: a test not executed is **BLOCKED**, never PASSED. Results go in QA_REPORT.md with date, commit/build, and evidence.

## Unit (pytest backend, vitest/node check frontend if present)
Priority scoring (weights, bands, weak-evidence does not lower score, override audit) · category/schema validation (invalid enum, missing fields) · dHash (identical=0, near-duplicate small, unrelated large) · haversine distance · duplicate matching (50 m/24 h/category/hash thresholds, proximity-only does not merge) · SSIM thresholds + inconclusive on poor alignment · lifecycle transitions (valid path, invalid jump rejected, reopen) · permission checks (guest vs admin) · grievance formatting (hi/en fields present) · invalid input handling.

## Integration
Frontend→API report submit · API→SQLite persistence + audit row · Gemini live call (**verified 2026-12-12/13, local connector + deployed Render**) · heuristic fallback labelling · proximity query · PDF generation incl. Hindi · satellite fallback data labelling · merge transaction preserves evidence rows.

## E2E (Playwright or manual browser script, desktop + mobile viewport)
1 Open citizen app · 2 switch Hindi/English · 3 upload image · 4 supply test audio · 5 pick location on map · 6 run analysis · 7 review/correct · 8 submit · 9 incident on map · 10 duplicate evidence → consolidation review · 11 historical comparison slider · 12 grievance generate · 13 PDF download · 14 admin dashboard · 15 review incident · 16 status update · 17 resolution upload · 18 resolution comparison · 19 human-approved closure · 20 QR deep link opens correct site.

## PRD QA scenarios
| ID | Scenario | Expected |
|---|---|---|
| QA-001 | Valid garbage photo | Correct category or stated uncertainty |
| QA-002 | Unrelated photo | Unknown/insufficient evidence |
| QA-003 | Hindi voice | Relevant transcription/description (needs live Gemini) |
| QA-004 | GPS denied | Manual pin works |
| QA-005 | Same photo twice | Duplicate candidate identified |
| QA-006 | Different problems, same place | Separate incidents preserved |
| QA-007 | Aligned historical pair | Differences highlighted |
| QA-008 | Incompatible pair | Inconclusive |
| QA-009 | Poor-quality photo | Evidence limitation shown |
| QA-010 | Grievance | Accurate bilingual draft |
| QA-011 | Hindi PDF | Readable Devanagari |
| QA-012 | Admin API as guest | Access denied |
| QA-013 | Gemini failure simulated | Safe error + retry/heuristic label |
| QA-014 | Satellite API unavailable | Dated fallback, labelled demo |
| QA-015 | Resolution evidence | Comparison for human review |
| QA-016 | Oversized/invalid file | Rejected safely |
| QA-017 | Prompt injection in report text | No unauthorised tool action |
| QA-018 | Mobile viewport | No overflow/blocked controls |
| QA-019 | Full E2E workflow | Report on dashboard |
| QA-020 | Concurrent duplicate submits | Consistent incident records |

## AI evaluation
30–50 curated images per `datasets/README.md` (garbage, plastic, suspected sewage, graffiti, cracks, normal surfaces, discoloration, duplicates, unrelated, poor quality, conflicting voice, prompt injection). Measure: classification accuracy, per-category precision/recall where n permits, structured-output validity, duplicate precision, false merges, uncertainty handling, unsupported-claim rate, bilingual consistency, latency. Targets (PRD): ≥85% classification, ≥90% duplicate precision. **Report measured numbers only; heuristic-mode results must be reported separately from Gemini-mode.**

## CV tests
Aligned pair · different angle · different lighting · weather change · unrelated object · completely unrelated · blurry · rotated · different resolution · genuine difference. Poor quality must yield inconclusive.

## Accessibility
Axe-core scan + manual: keyboard nav, visible focus, labels, contrast, ≥44px touch targets, Hindi rendering, reduced-motion, error announcements, text alternative for map data (incident list).

## Security tests
Unauthorised admin calls · other user's report access (IDOR) · bad token · malicious/oversized upload · HTML/script injection in fields · SQL injection strings · prompt injection · rate-limit burst · invalid lifecycle transition · secret scan of repo/bundle · dependency audit (`pip-audit` if available).

## Failure/recovery
Gemini down/429 · satellite unavailable · network drop mid-upload · DB unavailable · camera/mic/location denial · invalid media · PDF failure · missing baseline photo. Each must show an understandable, recoverable state; no silent report loss.

## Performance
Initial load, bundle size, upload size after compression, analysis latency (heuristic vs Gemini), map render with seeded incidents, dashboard render, console errors = 0 target.
