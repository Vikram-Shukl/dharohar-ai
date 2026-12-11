# DHAROHAR AI — Judge Summary (1 page)

**Every Smartphone Becomes a Conservation Sensor.** Space-to-Street Conservation Intelligence for Udaipur's lakes and heritage. Build with Gemini Mini Hackathon, GDG/CCD Udaipur · solo build · submission 17 Dec 2026, pitch 20 Dec 2026.

## Problem
Udaipur's lakes and heritage face plastic and garbage accumulation, suspected sewage discharge, graffiti, and surface deterioration. Complaint systems register isolated reports: duplicates pile up, nothing tracks change over time, Hindi-speaking citizens face language barriers, and nobody can prove whether a reported problem was actually fixed.

## Solution
A citizen scans a QR code at a ghat or lake, takes a photo, speaks in Hindi or English, confirms the location — under a minute, no app install. Gemini analyses the evidence into structured observations with explicit limitations. Then the system does what a complaint form cannot:
- **Consolidates** duplicate reports (50 m + 24 h + category + perceptual image hash), preserving every citizen's evidence; uncertain matches go to human review.
- **Prioritises** with a transparent, explainable score (severity, environmental impact, heritage significance, exposure, recurrence); evidence quality is scored separately so weak evidence triggers review, not dismissal.
- **Remembers:** Heritage Memory compares today's photo with a baseline (alignment, SSIM, change highlight) and returns *inconclusive* rather than crying damage when photos don't align.
- **Watches from space:** a Sentinel-2 NDWI pipeline (Earth Engine script in repo) tracks lake surface-water change; satellite flags, citizens verify on the street.
- **Acts:** bilingual Hindi/English grievance draft + PDF evidence package for Rajasthan Sampark (citizen submits; no fake auto-submission), admin dashboard with map, verification and lifecycle, and resolution verification where AI recommends and a human closes.

## Demo (5 min)
Live QR report in Hindi → duplicate consolidation + priority explanation → heritage before/after (plus an honest inconclusive) → dated satellite lake comparison → grievance PDF + admin verification → resolution before/after.

## Impact & feasibility
Preventive conservation instead of reactive complaints; bilingual, low-literacy-friendly reporting; evidence authorities can act on. Runs cheaply (single container, SQLite demo / Postgres-PostGIS schema provided), works offline with a clearly labelled heuristic fallback when Gemini is unreachable, and labels every seeded/demo record — no fabricated measurements, no invented accuracy.

## Honest status
Core P0 workflows built; live Gemini verification, Earth Engine execution (no credentials yet — script ready, demo satellite data labelled synthetic), and the full QA run are the remaining steps before submission. Details: REQUIREMENTS_TRACEABILITY.md, QA_REPORT.md.
