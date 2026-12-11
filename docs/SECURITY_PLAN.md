# Security Plan

Threat model: guest abuse/spam, malicious uploads, prompt injection via photo/voice/text, IDOR on reports, admin impersonation, secret leakage, XSS in incident fields, AI tool abuse. OWASP Top 10 as checklist.

## Implemented / required controls
- **AuthN/Z:** admin routes require admin token/role check server-side; guest role can only create reports and read public, reviewed incidents. Postgres schema carries RLS policy sketch (`database/migrations/001_init.sql`) — note: SQLite demo runtime does **not** enforce RLS; enforcement is application-layer. Do not claim otherwise.
- **Validation:** Pydantic schemas on every input; category/status enums; coordinate bounds (Udaipur sanity box + global lat/lng range); text length caps.
- **Uploads:** MIME sniffing (not extension trust), size cap, image re-encode/strip EXIF (also removes reporter GPS metadata from stored copy), random storage names, no path traversal, served from a dedicated media route — never executed.
- **Rate limiting:** per-IP guest report limit; analysis endpoint limited separately (protects Gemini quota).
- **Secrets:** `GEMINI_API_KEY` and admin token only via environment, server-side; `.env` git-ignored; `.env.example` contains placeholders only; no keys in frontend, docs, or screenshots.
- **CORS:** same-origin by default (PWA served by FastAPI); explicit allowlist if split hosting.
- **Headers:** `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`/CSP frame-ancestors, `Referrer-Policy`, CSP restricting script sources (Leaflet CDN allowlisted explicitly).
- **Injection:** parameterised queries only (no string-built SQL); output encoding in UI (no `innerHTML` with user text); grievance/PDF fields escaped.
- **Prompt injection:** report text/voice/photo treated as untrusted data, fenced in the Gemini prompt with instruction hierarchy; model output schema-validated; agents have no shell/DB-admin tools; AI output can never trigger merge/close/status change — those need human admin action. QA-017 tests this.
- **Privacy:** reporter identity not published; precise location shown only in admin view (public map may jitter); unreviewed photos not public; deletion-request path documented in README; faces in photos flagged for review (manual in MVP).
- **Audit:** status changes, merges, overrides, closures written to `audit_logs` with actor + timestamp.
- **Errors:** safe error bodies, no stack traces/paths to clients; detailed logs server-side without secrets or media contents.
- **Dependencies:** pinned requirements; CI runs tests; `pip-audit`/Trivy/Semgrep are recommended pre-release scans (not claimed run until recorded in QA_REPORT).

## Known gaps (honest)
SQLite runtime: no RLS, single-file DB permissions. Admin auth is token-based, not Supabase Auth/OAuth. No virus scanning of uploads. OSM tiles and any CDN assets are third-party trust. Guest rate limit is IP-based (NAT/shared networks). These are acceptable for a hackathon demo, not for production with real citizen data.

## Incident response (demo scale)
Rotate `GEMINI_API_KEY`/admin token if leaked; disable guest reporting via env flag; restore DB from backup copy; seeded demo data can be reset by re-running seed.
