# DHAROHAR AI — Product Requirements Document (condensed)

**Tagline:** Every Smartphone Becomes a Conservation Sensor.
**Event:** Build with Gemini Mini Hackathon, GDG/CCD Udaipur. Submission deadline **17 Dec 2026, 11:59 PM IST**; top-10 pitch **20 Dec 2026**. Solo builder: vikram.
**Scope:** Udaipur — Lake Pichola, Fateh Sagar Lake, Gangaur Ghat, Ambrai Ghat, Old City heritage locations.

## Problem
Plastic/garbage, suspected sewage discharge, graffiti/vandalism, surface deterioration of historic structures, fragmented duplicate complaints, language/literacy barriers, and no way to verify resolution. Traditional grievance apps register single complaints; they do not monitor change over time.

## Core innovation: Space-to-Street Conservation Intelligence
1. **Street:** citizen photo + voice + GPS.
2. **Historical:** repeat photography + computer-vision change detection vs baseline.
3. **Space:** Sentinel-2 satellite lake surface-water monitoring (NDWI).

Inspired by Monument Monitor (Scotland), CoastSnap (Australia), CrowdWater (Switzerland), bloomWatch (USA), EyeOnWater (Europe) — adapted, not copied.

## Objectives / non-objectives
Report in ~60s, Hindi+English voice-first, auto-classify visible issues, detect duplicates, compare historical photos, explainable priority, map dashboard, bilingual grievance + PDF, satellite demo.
**Not in MVP:** auto government submission, certified structural safety, chemical water quality, 3D twins, blockchain, IoT sensors, custom model training, native apps, nationwide deployment.

## Users
Citizens (minimal typing), tourists (QR, no install), conservation authorities/municipal teams (consolidated, prioritised incidents), administrators (review, lifecycle).

## Journey
Open via browser/QR → language → photo → location (GPS or manual) → optional voice → Gemini analysis → nearby-duplicate check → priority score → review/confirm → dashboard + map → optional bilingual grievance → admin review/status → resolution photo comparison (human-approved closure).

## Categories
Floating plastic waste · garbage dumping · suspected sewage discharge · unusual water discoloration · potential algae growth · graffiti · heritage vandalism · visible surface cracks · surface deterioration · vegetation on historic structures · unknown/insufficient evidence.
AI must never certify structural safety or chemical contamination, never invent measurements or calibrated confidence; uncertainty is explicit; output validated against a Pydantic schema.

## Functional requirements
P0 = mandatory for demo (66). P1 = only after P0 passes (14).

### Module 1 — Citizen Reporting
| ID | Requirement | Pri |
|---|---|---|
| FR-001 | Capture photo via device camera | P0 |
| FR-002 | Upload existing photo | P0 |
| FR-003 | Record voice observation | P0 |
| FR-004 | GPS with permission | P0 |
| FR-005 | Manual location selection | P0 |
| FR-006 | Hindi + English interface | P0 |
| FR-007 | QR links for designated locations | P0 |
| FR-008 | Guest reporting with abuse controls | P0 |
| FR-009 | Review/correct AI analysis before submit | P0 |
| FR-010 | Submitted report history | P1 |
| FR-011 | Offline draft reports | P1 |
| FR-012 | Short video upload | P1 |

Acceptance: no install; location denial does not block; voice optional; invalid formats rejected; unique report ID; user can correct AI output.

### Module 2 — Multimodal AI Analysis
| ID | Requirement | Pri |
|---|---|---|
| FR-013 | Analyse photo with Gemini | P0 |
| FR-014 | Transcribe/interpret voice | P0 |
| FR-015 | Classify category | P0 |
| FR-016 | Structured observations | P0 |
| FR-017 | Flag insufficient/unclear evidence | P0 |
| FR-018 | Bilingual descriptions | P0 |
| FR-019 | Recommend department | P0 |
| FR-020 | Suggested conservation actions | P0 |
| FR-021 | Flag photo/voice conflict | P1 |
| FR-022 | Highlight suspected damage regions | P1 |

Output: category, visible observations, estimated visible severity, evidence limitations, suggested action, department, human-review flag, Hindi + English description.

### Module 3 — Heritage Memory Engine
| ID | Requirement | Pri |
|---|---|---|
| FR-023 | Historical reference photos | P0 |
| FR-024 | Photos tied to heritage locations | P0 |
| FR-025 | Retrieve baseline photo | P0 |
| FR-026 | Align comparable photos (ORB + RANSAC homography) | P0 |
| FR-027 | Structural similarity (SSIM) | P0 |
| FR-028 | Highlight visible differences | P0 |
| FR-029 | Natural-language change summary | P0 |
| FR-030 | Before/after comparison UI | P0 |
| FR-031 | Chronological photo history | P1 |
| FR-032 | Guided repeat-photography overlay | P1 |

Poor alignment ⇒ **inconclusive**, never "damage". Lighting/weather/viewpoint differences are not damage.

### Module 4 — Incident Intelligence
| ID | Requirement | Pri |
|---|---|---|
| FR-033 | Nearby existing incidents | P0 |
| FR-034 | Identical/near-identical photo detection (perceptual hash) | P0 |
| FR-035 | Category comparison | P0 |
| FR-036 | Merge confirmed duplicates | P0 |
| FR-037 | Preserve independent evidence | P0 |
| FR-038 | Priority score 0–100 | P0 |
| FR-039 | Explain priority factors | P0 |
| FR-040 | Uncertain duplicates flagged for review | P0 |
| FR-041 | Recurring location incidents | P1 |
| FR-042 | Hotspot trend summaries | P1 |

Duplicate thresholds (prototype): 50 m radius, 24 h window, same category, configurable hash threshold. Proximity alone never merges.
Priority weights (prototype assumptions, not scientifically validated): severity 35%, environmental impact 25%, heritage significance 20%, public exposure 10%, recurrence 10%. Bands: 0–39 Low, 40–69 Medium, 70–100 High. Evidence quality is separate; weak evidence triggers human review, it does not lower priority.

### Module 5 — Geospatial Intelligence
| ID | Requirement | Pri |
|---|---|---|
| FR-043 | Interactive incident map | P0 |
| FR-044 | Priority-differentiated markers | P0 |
| FR-045 | Marker clustering | P0 |
| FR-046 | Filter by category/status | P0 |
| FR-047 | Incident detail on selection | P0 |
| FR-048 | Pollution hotspots | P0 |
| FR-049 | Photography stations | P0 |
| FR-050 | GeoJSON export | P1 |

### Module 6 — Satellite Intelligence
| ID | Requirement | Pri |
|---|---|---|
| FR-051 | Historical Sentinel-2 observations (Earth Engine) | P0 |
| FR-052 | Cloud masking | P0 |
| FR-053 | NDWI for lake regions | P0 |
| FR-054 | Surface-water extent estimate | P0 |
| FR-055 | Two-date comparison | P0 |
| FR-056 | Water-mask visualisation | P0 |
| FR-057 | Lake-area change dashboard | P0 |
| FR-058 | Natural-language satellite summary | P1 |
| FR-059 | NDVI vegetation change | P1 |

Fallback if Earth Engine unavailable: previously exported, clearly dated observations, labelled historical — never fake/live. No claim of detecting individual plastic or chemical contamination. Surface area ≠ volume/depth.

### Module 7 — Governance & Grievance
| ID | Requirement | Pri |
|---|---|---|
| FR-060 | Hindi grievance draft | P0 |
| FR-061 | English grievance draft | P0 |
| FR-062 | Department recommendation | P0 |
| FR-063 | Location + observations in draft | P0 |
| FR-064 | PDF evidence report | P0 |
| FR-065 | Redirect to Rajasthan Sampark | P0 |
| FR-066 | Store manual grievance reference no. | P1 |
| FR-067 | Status history | P0 |
| FR-068 | Admin resolution updates | P0 |
| FR-069 | Resolution evidence upload | P0 |
| FR-070 | Original vs resolution comparison | P0 |

Lifecycle: Reported → Under Review → Verified → Action Recommended → Resolution Reported → Resolution Reviewed → Closed (or Rejected/Reopened). No claim of government acknowledgement without evidence. AI never auto-closes.

### Module 8 — Administrative Dashboard
| ID | Requirement | Pri |
|---|---|---|
| FR-071 | Total reports + unique incidents | P0 |
| FR-072 | High-priority incidents | P0 |
| FR-073 | Searchable incident table | P0 |
| FR-074 | AI observations + original evidence | P0 |
| FR-075 | Human verification controls | P0 |
| FR-076 | Historical comparisons | P0 |
| FR-077 | Satellite dashboard | P0 |
| FR-078 | Status management | P0 |
| FR-079 | Category analytics | P0 |
| FR-080 | Export filtered data | P1 |

## Non-functional
Load <3 s on suitable connection; analysis <30 s normal API conditions; compress before upload; clear processing/failure states. Keys server-side only; RBAC; MIME/size validation; signed media where applicable; guest rate limits; structured-output validation; uploads untrusted; AI cannot execute admin actions. Explicit location/mic permission; reporter identity not published; deletion-request path; unreviewed photos restricted. No silent report loss; retries on transient AI failure; seeded demo data always labelled `seeded_demo`.

## Success targets (targets, not results)
Report ≤60 s; classification ≥85% on curated set; duplicate precision ≥90% on controlled examples; ≥3 successful controlled comparison pairs; bilingual grievance; 2 satellite observations; full E2E demo; zero known critical security defects. **None of these is claimed achieved until measured — see QA_REPORT.md.**

## Definition of done
Citizen UI operational; Gemini processes photo+voice; ADK-style orchestration coordinates workflow; historical comparison works; duplicates consolidate; priority explained; map shows incidents; satellite shows dated observations; bilingual grievance + PDF; admin verification; resolution comparison; core security/QA pass; deployed or reliable local demo. See REQUIREMENTS_TRACEABILITY.md for actual status per requirement.
