# Repository Research

Honesty note: these repositories were **assessed from documentation/knowledge** during planning; "Integrated" means code in this repo actually depends on or directly implements the pattern. Assessed ≠ integrated, and no third-party application code was copied.

| Repository | Purpose | License | Decision | Reason / limitation |
|---|---|---|---|---|
| google/adk-python | Agent orchestration framework | Apache-2.0 | Pattern adopted, runtime not integrated | Agent/tool structure mirrored in Python services; adding ADK runtime was demo risk without verified Gemini key. Revisit post-hackathon. |
| google/adk-samples | ADK workflow examples | Apache-2.0 | Assessed | Reference for bounded workflows/human approval. |
| googleapis/python-genai | Gemini SDK | Apache-2.0 | Not integrated; Gemini REST used instead | REST avoids SDK version churn; structured JSON validated by Pydantic either way. |
| opencv/opencv | ORB features, homography | Apache-2.0 | Optional integration | Used only if importable; heavy wheel is a Docker/demo failure risk. Fallback: SSIM/dHash + inconclusive. |
| scikit-image/scikit-image | SSIM | BSD-3-Clause | Assessed; SSIM implemented with numpy/Pillow | Avoids scipy dependency weight for one metric. |
| JohannesBuchner/imagehash | Perceptual hashing | BSD-2-Clause | Assessed; dHash implemented directly | dHash is ~20 lines; no extra dependency. |
| postgis/postgis | Spatial queries/indexes | GPL-2.0 (extension) | Schema provided, not runtime | No Supabase/Postgres credentials; `database/` migration uses geography + GiST. Runtime proximity is haversine on SQLite. |
| maplibre/maplibre-gl-js | Vector maps | BSD-3-Clause | Not integrated; Leaflet/OSM used | Leaflet simpler for markers/clustering/heat in vanilla JS; MapLibre is the upgrade path for vector satellite layers. |
| visgl/deck.gl | Large-scale geo viz | MIT | Not integrated | Unjustified at demo data volumes. |
| google/earthengine-api | Sentinel-2 NDWI | Apache-2.0 | Script written (`scripts/earth_engine_ndwi.py`), **not run** | No EE project/credentials. Script follows official EE patterns (SCL cloud mask, NDWI, pixelArea). |
| fastapi/fastapi | Backend API | MIT | **Integrated** | Core framework; Pydantic validation, OpenAPI docs. |
| supabase/supabase | Postgres/Auth/Storage platform | Apache-2.0 | Schema/RLS sketch only | No project credentials; documented production swap. |
| pgvector/pgvector | Vector search | PostgreSQL License | Not integrated | Semantic embeddings are P1+; hash+category+geo covers MVP duplicates. |
| TanStack/query, dexie/Dexie.js, colinhacks/zod | Data fetching/offline/validation (React stack) | MIT | Not integrated | Vanilla PWA decision (TECHNICAL_DECISIONS #2); offline drafts are P1/DEFERRED. |
| shadcn-ui/ui, motiondivision/motion | UI primitives/animation | MIT | Not integrated | Same vanilla decision; design tokens implemented in plain CSS. |
| magicuidesign/magicui | Animated UI components | MIT | **Integrated (adapted)** | Commit 56da040; Border Beam, Animated Beam, Magic Card, Number Ticker, Blur Fade, Animated List, Marquee, Bento mechanisms ported to vanilla JS/CSS, restyled to Dharohar tokens. Attribution in vendor/ATTRIBUTION.md. |
| GLips/Figma-Context-MCP (Framelink) | Figma file -> AI context via MCP | MIT | Assessed, not run | Needs Figma API token (unavailable); Kole Jain layouts implemented from transcript + oEmbed instead. No Figma import claimed. |
| microsoft/playwright | E2E testing | Apache-2.0 | Planned in TEST_PLAN | To be recorded in QA_REPORT when actually run. |
| dequelabs/axe-core | Accessibility testing | MPL-2.0 | Planned | Same as above. |
| pytest-dev/pytest | Backend tests | MIT | **Integrated** (CI) | Unit/integration suite. |
| OWASP/CheatSheetSeries | Security guidance | CC BY-SA | Applied as guidance | SECURITY_PLAN checklist source. |
| aquasecurity/trivy, semgrep/semgrep | Scanning | Apache-2.0 / LGPL | Recommended, not claimed run | Record in QA_REPORT if executed. |
| anthropics/skills, vercel-labs/agent-skills, vercel-labs/agent-browser | Agent skills | Various | Assessed | See SKILLS_USED.md. |

No unknown install scripts were executed; dependencies are limited to the pinned `requirements.txt` (owned by the backend agent).
