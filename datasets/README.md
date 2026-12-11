# Datasets

## Labelling policy (non-negotiable)
Every record carries a source type: `live_user_submission`, `verified_historical`, `public_dataset`, `seeded_demo`, or `synthetic_test`. Seeded/synthetic data is labelled in the database, API and UI, and is never presented as a real observation or measurement. Historical photos need usage rights + attribution (`source`, `source_license` columns) before any real deployment.

## Demo dataset (`demo/`, seeded)
5 Udaipur sites (Lake Pichola, Fateh Sagar Lake, Gangaur Ghat, Ambrai Ghat, Old City heritage point) with approximate real coordinates, repeat-photography stations, controlled baseline/current image pairs, and seeded incidents across categories/priorities — all `seeded_demo`. Satellite observations in the demo are **synthetic placeholder values** until `scripts/earth_engine_ndwi.py` is run with Earth Engine credentials and dated exports replace them.

## Evaluation dataset (`evaluation/`, planned 30–50 images)
Curate with human-reviewed expected labels before measuring anything:
| Category | Target count |
|---|---:|
| Floating plastic / garbage | 6 |
| Suspected sewage discharge / water discoloration / algae | 6 |
| Graffiti / heritage vandalism | 5 |
| Visible cracks / surface deterioration / vegetation on structures | 6 |
| Normal heritage surfaces (negative) | 5 |
| Unrelated images (negative) | 4 |
| Duplicate / near-duplicate pairs | 4 pairs |
| Poor-quality (blur, dark, rotated) | 4 |
| Conflicting photo vs voice; prompt-injection attempts | 3 |

Record per image: file, source + licence, expected category, expected uncertainty behaviour, notes. Metrics and reporting rules: `docs/TEST_PLAN.md` (AI evaluation). Report Gemini-mode and heuristic-mode results separately; never publish target metrics as results.

## Satellite dataset (`satellite/`)
Output location for Earth Engine exports (water masks, dated observation CSV/JSON) once credentials exist. Each observation must carry: water body, observation date, sensor (Sentinel-2), cloud coverage, NDWI threshold, estimated surface area, and processing script version. Surface area is not volume or depth.
