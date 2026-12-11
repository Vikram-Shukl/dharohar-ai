# Deployment

## Environment variables
| Variable | Required | Purpose |
|---|---|---|
| `GEMINI_API_KEY` | For live AI | Gemini REST analysis. Without it the app runs the labelled offline heuristic. Never commit a real key. |
| `ADMIN_TOKEN` | Yes for admin | Admin route authentication (demo-grade; replace with Supabase Auth in production). |
| `DATABASE_URL` | No | Defaults to local SQLite. Postgres/PostGIS: run `database/migrations/001_init.sql` then `database/seeds/seed.sql`. |
| `PORT` | No | Listen port; Cloud Run injects it. Default 8000. |
| `DATA_DIR` | No | SQLite file + uploaded media location. Use a persistent volume in production. |

## Local run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill GEMINI_API_KEY / ADMIN_TOKEN if available
uvicorn app.main:app --app-dir apps/api --host 0.0.0.0 --port 8000
# open http://localhost:8000  ·  health: http://localhost:8000/health
```
Exact module path follows the backend layout in `apps/`; check `apps/api/` if the entrypoint differs.

## Docker
```bash
docker build -t dharohar-ai .
docker run --rm -p 8000:8000 -e GEMINI_API_KEY=... -e ADMIN_TOKEN=... -v dharohar-data:/data dharohar-ai
# or: docker compose up --build
```
Verify: `curl localhost:8000/health`, submit a test report, confirm it appears on the dashboard, download a grievance PDF.

## Google Cloud Run (target; needs a GCP project + billing)
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/dharohar-ai
gcloud run deploy dharohar-ai --image gcr.io/PROJECT_ID/dharohar-ai \
  --platform managed --region asia-south1 --allow-unauthenticated \
  --set-env-vars ADMIN_TOKEN=... \
  --set-secrets GEMINI_API_KEY=gemini-api-key:latest
```
Notes: Cloud Run filesystem is ephemeral — SQLite/media need Cloud SQL (Postgres+PostGIS) + Cloud Storage, or accept demo-only persistence. `--allow-unauthenticated` is for the public citizen PWA; admin routes still require `ADMIN_TOKEN`. Set min-instances=1 before the pitch if budget allows, to avoid cold starts.

## Pre-submission checks
Clean-machine run from README only · health endpoint OK · seeded demo data labelled in UI · no secrets in repo/image (`docker history`, git grep) · submitted URLs open logged-out · offline fallback rehearsed (wifi off, no Gemini key).
