# Requirements Traceability Matrix

Statuses: IMPLEMENTED = built; backend subset test-verified per QA_REPORT.md, browser/live-credential checks pending where noted · BLOCKED = credential-dependent · DEFERRED = P1, intentionally not built. **No requirement is marked PASSED until QA_REPORT.md records a real run.**

| ID | Requirement | Pri | Implementation location | Test | Status | Limitation |
|---|---|---|---|---|---|---|
| FR-001 | Camera capture | P0 | PWA report screen (getUserMedia/input capture) | E2E-01 manual | IMPLEMENTED | Permission denial falls back to upload |
| FR-002 | Photo upload | P0 | PWA + POST /api/v1/reports | QA-001/016 | IMPLEMENTED | MIME/size validated server-side |
| FR-003 | Voice recording | P0 | PWA MediaRecorder | QA-003 | IMPLEMENTED | Optional; denial does not block |
| FR-004 | GPS capture | P0 | PWA Geolocation API | QA-004 | IMPLEMENTED | Accuracy recorded; denial handled |
| FR-005 | Manual location | P0 | Leaflet pin picker | QA-004 | IMPLEMENTED |  |
| FR-006 | Hindi+English UI | P0 | PWA i18n strings | E2E-02 | IMPLEMENTED | Two languages only |
| FR-007 | QR location links | P0 | QRCode deep link ?site= | E2E-03 | IMPLEMENTED | Printed placement is manual |
| FR-008 | Guest reporting + abuse controls | P0 | Rate limit + validation | QA-012/016 | IMPLEMENTED | IP-based limit only |
| FR-009 | Review/correct AI before submit | P0 | PWA review screen | E2E-04 | IMPLEMENTED |  |
| FR-010 | Report history | P1 | - | - | DEFERRED | P1; guest model has no account history |
| FR-011 | Offline drafts | P1 | - | - | DEFERRED | P1; no IndexedDB draft store |
| FR-012 | Video upload | P1 | - | - | DEFERRED | P1 |
| FR-013 | Gemini photo analysis | P0 | Gemini REST service | QA-001/013 | IMPLEMENTED | LIVE VERIFIED 2026-12-12 via Secure Vault connector (mode gemini_live_connector:gemini-2.5-flash, structured JSON parsed); GEMINI_API_KEY route also supported |
| FR-014 | Voice transcription/interpretation | P0 | Gemini audio input | QA-003 | IMPLEMENTED | Audio part accepted in live report call 2026-12-12 (synthetic flite WAV); model did not explicitly reference audio content - treat transcription quality as unverified |
| FR-015 | Category classification | P0 | Analysis schema enum | QA-001/002 | IMPLEMENTED | Accuracy unmeasured - see QA_REPORT |
| FR-016 | Structured observations | P0 | Pydantic analysis schema | Unit: schema | IMPLEMENTED |  |
| FR-017 | Insufficient-evidence flag | P0 | evidence_quality + limitations | QA-002/009 | IMPLEMENTED |  |
| FR-018 | Bilingual descriptions | P0 | Analysis output hi/en | QA-010 | IMPLEMENTED | Heuristic Hindi is template-based |
| FR-019 | Department recommendation | P0 | Curated department directory | Unit: directory | IMPLEMENTED | Directory is small/curated, verify before real use |
| FR-020 | Suggested actions | P0 | Analysis output | QA-001 | IMPLEMENTED |  |
| FR-021 | Photo/voice conflict flag | P1 | - | - | DEFERRED | P1 |
| FR-022 | Damage region highlight | P1 | Diff mask partially covers | QA-007 | DEFERRED | P1; diff mask is change highlight, not semantic damage |
| FR-023 | Historical reference photos | P0 | historical_images + seed | QA-007 | IMPLEMENTED | Demo pairs are controlled/synthetic, labelled |
| FR-024 | Photos tied to sites | P0 | site_id FK | Unit: schema | IMPLEMENTED |  |
| FR-025 | Baseline retrieval | P0 | GET /sites/{id}/history | Integration | IMPLEMENTED |  |
| FR-026 | Photo alignment ORB+RANSAC | P0 | CV service (OpenCV if present) | QA-007/008 | IMPLEMENTED | Without OpenCV: no homography, may return inconclusive |
| FR-027 | SSIM similarity | P0 | numpy/Pillow SSIM | Unit: CV | IMPLEMENTED |  |
| FR-028 | Difference highlight | P0 | Diff mask overlay | QA-007 | IMPLEMENTED | Pixel diff != damage; labelled as such |
| FR-029 | Change summary text | P0 | Gemini/heuristic summary | QA-007 | IMPLEMENTED | Gemini live verified for report analysis; comparison summary path not separately live-tested |
| FR-030 | Before/after UI | P0 | Comparison slider | E2E-05 | IMPLEMENTED |  |
| FR-031 | Chronological photo history | P1 | - | - | DEFERRED | P1 |
| FR-032 | Guided repeat-photo overlay | P1 | - | - | DEFERRED | P1 |
| FR-033 | Nearby incidents | P0 | Haversine proximity (PostGIS schema provided) | QA-005/006 | IMPLEMENTED | SQLite runtime; ST_DWithin in Postgres schema |
| FR-034 | Near-identical photo detection | P0 | dHash distance | QA-005 | IMPLEMENTED | Threshold configurable |
| FR-035 | Category comparison | P0 | Duplicate engine | QA-006 | IMPLEMENTED |  |
| FR-036 | Merge confirmed duplicates | P0 | Admin-confirmed merge | QA-005/020 | IMPLEMENTED | Human confirmation required |
| FR-037 | Preserve independent evidence | P0 | reports keep own rows/media | QA-005 | IMPLEMENTED |  |
| FR-038 | Priority score | P0 | Deterministic priority engine | Unit: priority | IMPLEMENTED | Weights are prototype assumptions |
| FR-039 | Priority explanation | P0 | Per-factor breakdown | Unit: priority | IMPLEMENTED |  |
| FR-040 | Uncertain duplicate review flag | P0 | Duplicate candidate state | QA-006 | IMPLEMENTED |  |
| FR-041 | Recurring incidents | P1 | Recurrence factor only | - | DEFERRED | P1 |
| FR-042 | Hotspot trend summaries | P1 | Hotspot layer only | - | DEFERRED | P1 |
| FR-043 | Interactive map | P0 | Leaflet/OSM | E2E-06 | IMPLEMENTED | Not Google Maps - no API key |
| FR-044 | Priority markers | P0 | Marker styling + label | E2E-06 | IMPLEMENTED | Not colour-only: label included |
| FR-045 | Marker clustering | P0 | Deterministic jitter ring for co-located markers (no extra plugin) | E2E-06 | IMPLEMENTED | Overlapping markers offset, stay tappable |
| FR-046 | Category/status filters | P0 | Map + table filters | E2E-06 | IMPLEMENTED |  |
| FR-047 | Incident detail on select | P0 | Detail panel | E2E-06 | IMPLEMENTED |  |
| FR-048 | Hotspots | P0 | Heat layer | E2E-06 | IMPLEMENTED | Seeded demo incidents included, labelled |
| FR-049 | Photography stations | P0 | Site markers + QR | E2E-03 | IMPLEMENTED |  |
| FR-050 | GeoJSON export | P1 | GET /api/v1/incidents.geojson + client-side filtered export | Unit: test_incidents_geojson | IMPLEMENTED | FeatureCollection, filters honoured |
| FR-051 | Sentinel-2 via Earth Engine | P0 | scripts/earth_engine_ndwi.py | QA-014 | BLOCKED | No EE credentials; script written, NOT run |
| FR-052 | Cloud masking | P0 | SCL/QA60 mask in EE script | QA-014 | BLOCKED | In script only, unexecuted |
| FR-053 | NDWI calculation | P0 | NDWI=(B3-B8)/(B3+B8) in script | QA-014 | BLOCKED | Unexecuted |
| FR-054 | Surface-water extent | P0 | pixelArea sum in script | QA-014 | BLOCKED | Dashboard shows seeded synthetic values, labelled |
| FR-055 | Two-date comparison | P0 | Satellite dashboard UI | QA-014 | BLOCKED | UI works on seeded demo data only |
| FR-056 | Water-mask visualisation | P0 | Dashboard mask panel | QA-014 | BLOCKED | No real mask until EE run |
| FR-057 | Lake-area dashboard | P0 | Satellite dashboard | QA-014 | BLOCKED | Seeded synthetic, labelled not-a-measurement |
| FR-058 | Satellite NL summary | P1 | - | - | DEFERRED | P1; also needs real observations |
| FR-059 | NDVI vegetation | P1 | - | - | DEFERRED | P1 |
| FR-060 | Hindi grievance draft | P0 | Grievance service | QA-010 | IMPLEMENTED | Editable before use |
| FR-061 | English grievance draft | P0 | Grievance service | QA-010 | IMPLEMENTED |  |
| FR-062 | Department recommendation (grievance) | P0 | Department directory | QA-010 | IMPLEMENTED |  |
| FR-063 | Location+observations in draft | P0 | Grievance template | QA-010 | IMPLEMENTED |  |
| FR-064 | PDF evidence report | P0 | ReportLab | QA-011 | IMPLEMENTED | Hindi shaping must be verified in QA run |
| FR-065 | Rajasthan Sampark redirect | P0 | External link, citizen submits | E2E-07 | IMPLEMENTED | No auto-submission claimed |
| FR-066 | Manual grievance reference | P1 | Schema column exists | - | DEFERRED | P1 UI |
| FR-067 | Status history | P0 | audit_logs + status history + public GET /api/v1/governance/register | Unit: test_governance_register_and_audit_trail | IMPLEMENTED | Append-only audit: report_created, duplicate_merged, grievance_generated, status_changed; no backfill for seeded rows |
| FR-068 | Admin resolution updates | P0 | PATCH status, admin-gated | QA-012 | IMPLEMENTED |  |
| FR-069 | Resolution evidence upload | P0 | POST resolution | QA-015 | IMPLEMENTED |  |
| FR-070 | Original vs resolution compare | P0 | CV comparison reuse | QA-015 | IMPLEMENTED | Human approves closure; AI cannot auto-close |
| FR-071 | Totals: reports + incidents | P0 | GET /dashboard/summary | Integration | IMPLEMENTED | Seeded demo counts labelled |
| FR-072 | High-priority list | P0 | Dashboard | E2E-08 | IMPLEMENTED |  |
| FR-073 | Searchable incident table | P0 | Admin table | E2E-08 | IMPLEMENTED |  |
| FR-074 | AI observations + evidence view | P0 | Incident detail | E2E-08 | IMPLEMENTED | analysis_source shown |
| FR-075 | Human verification controls | P0 | Verify/reject/merge actions | QA-012 | IMPLEMENTED |  |
| FR-076 | Historical comparisons in admin | P0 | Comparison viewer | E2E-05 | IMPLEMENTED |  |
| FR-077 | Satellite dashboard in admin | P0 | Satellite panel | QA-014 | IMPLEMENTED | Seeded synthetic data, labelled; live EE BLOCKED (FR-051) |
| FR-078 | Status management | P0 | Lifecycle state machine | Unit: lifecycle | IMPLEMENTED | Invalid transitions rejected |
| FR-079 | Category analytics | P0 | Dashboard charts | E2E-08 | IMPLEMENTED | Demo data labelled |
| FR-080 | Export filtered data | P1 | - | - | DEFERRED | P1 |

## Summary (computed from table above)

- Total requirements: **80** (P0: 66, P1: 14)
- IMPLEMENTED (built, unverified): **59** — of which P0: 59/66 (89% P0 implementation coverage)
- BLOCKED: **7** (FR-051…FR-057, Earth Engine credentials)
- DEFERRED: **14** (all P1)
- Verified subset: backend/integration QA executed 2026-12-11 and re-run 2026-12-12, **25/25 tests passed** (14 on 2026-12-11, +2 connector-mode, +2 governance/map, +5 audit fixes on 2026-12-12) (see QA_REPORT.md) covering priority, duplicate merge, comparison, schema, lifecycle, auth, grievance PDF and resolution. Rows stay IMPLEMENTED (not PASSED) where only browser/manual or live-credential verification is still pending — implementation coverage is not full verification.
- Known verification gaps inside IMPLEMENTED: Gemini report analysis live-verified 2026-12-12 via connector; audio transcription quality + comparison summary not separately verified; Hindi PDF shaping (FR-064) pending QA run.
