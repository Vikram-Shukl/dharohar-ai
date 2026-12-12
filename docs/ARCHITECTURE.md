# Architecture

Modular monolith. One FastAPI process serves the API and the static PWA; SQLite by default; Postgres/PostGIS schema provided for Supabase. No microservices, no Kubernetes, no blockchain.

```mermaid
flowchart TB
  subgraph Client["Citizen PWA + Admin dashboard (vanilla JS, Leaflet/OSM)"]
    CAM[Camera / upload] --> FORM[Report form<br/>voice · GPS/manual pin · Hindi/English]
    MAP[Incident map + filters]
    ADMIN[Admin review · lifecycle · grievance]
  end
  FORM -->|HTTPS multipart| API
  MAP --> API
  ADMIN --> API
  subgraph API["FastAPI (apps/api)"]
    VAL[Validation · rate limit · auth check]
    ORCH[Reporting Orchestrator]
    VAL --> ORCH
    ORCH --> MAA[Multimodal Analysis Agent]
    ORCH --> CIA[Conservation Intelligence Agent]
    ORCH --> EIA[Environmental Intelligence Agent]
    ORCH --> GA[Grievance Agent]
    ORCH --> RES[Resolution workflow]
  end
  MAA -->|GEMINI_API_KEY or GEMINI_CONNECTOR=1| GEM[Gemini REST<br/>structured JSON]
  MAA -->|no key / API failure| HEU[Offline heuristic<br/>labelled in UI + response]
  CIA --> CV[CV tools: dHash · SSIM<br/>ORB+RANSAC if OpenCV present]
  CIA --> DUP[Duplicate engine<br/>50 m · 24 h · category · hash]
  CIA --> PRI[Priority engine<br/>deterministic, explainable]
  EIA --> SAT[(Satellite observations<br/>seeded demo; EE script offline)]
  GA --> PDF[ReportLab PDF<br/>Hindi + English]
  ORCH --> DB[(SQLite default<br/>Postgres/PostGIS schema in database/)]
  ORCH --> AUDIT[(Audit log)]
```

## Layers
- **Presentation:** mobile-first citizen PWA (photo → speak → confirm location → review/submit) and map-centred admin workspace. Leaflet + OpenStreetMap tiles (no Google Maps key available).
- **Application:** FastAPI routes under `/api/v1`, Pydantic schemas, incident lifecycle state machine, RBAC check on admin routes, guest rate limiting, MIME/size validation.
- **AI intelligence:** agent workflow below; deterministic tools do maths/geo/CV, the model only interprets.
- **Data:** SQLite tables mirroring `database/migrations/001_init.sql`; media on local disk (Supabase Storage is the documented production swap). Seeded rows carry `data_source='seeded_demo'`.
- **Infrastructure:** Docker image; Cloud Run target (`PORT` env honoured); GitHub Actions CI.

## Agent workflow (Google ADK pattern)
The workflow follows the ADK agent/tool pattern — bounded agents with structured I/O and explicit tool permissions — implemented as orchestrated Python services so the demo runs without extra infrastructure. Agents never get shell or unrestricted DB access; consequential state changes (merge, close) require human confirmation.

| Agent | Job | Deterministic tools |
|---|---|---|
| Reporting Orchestrator | End-to-end report pipeline, validation, failure states | lifecycle validator, audit writer |
| Multimodal Analysis | Photo+voice → category, observations, severity, limitations, bilingual text | Pydantic schema validation; Gemini REST or labelled heuristic |
| Conservation Intelligence | Baseline comparison, duplicates, priority explanation | dHash, SSIM, ORB/RANSAC (if OpenCV), haversine proximity, priority scorer |
| Environmental Intelligence | Interpret satellite observations with dates/limitations | NDWI results table (EE script output / seeded demo) |
| Grievance | Bilingual draft from curated department directory | template + PDF generator |
| Resolution workflow | Original vs new photo, recommend close/reopen | same CV comparison tools; human approves |

## Data flow (report)
1. PWA posts photo (+ optional audio, coords, language) → validation (type, size, rate limit).
2. Orchestrator stores report, computes dHash.
3. Multimodal agent returns schema-validated analysis (Gemini or labelled heuristic; `analysis_source` recorded).
4. Conservation agent finds nearby same-category incidents (50 m/24 h), scores duplicate likelihood (hash distance), flags uncertain matches for review — no silent auto-merge.
5. Priority engine scores 0–100 with per-factor explanation; evidence quality scored separately.
6. Citizen reviews/corrects → incident created or evidence attached to existing incident.
7. Admin verifies, updates lifecycle (audited), generates grievance/PDF, later compares resolution evidence.

## Key invariants
- Seeded/synthetic data is labelled in DB, API and UI; never presented as live observation.
- Satellite surface area is never presented as volume/depth or live monitoring.
- Poor image alignment ⇒ `inconclusive`, not damage.
- Weak evidence ⇒ human review, not lower priority.
- AI output cannot execute admin actions; grievance submission is always a citizen action on Rajasthan Sampark.


Gemini routes (verified live 2026-12-12): (a) `GEMINI_API_KEY` env direct REST, mode `gemini:<model>`; (b) `GEMINI_CONNECTOR=1` subprocess helper (`custom.gemini` Secure Vault connector, surrogate credential, key never in app), mode `gemini_live_connector:<model>`, 30s timeout; (c) labelled `offline_heuristic` fallback on any failure (`offline_heuristic_gemini_failed`).
