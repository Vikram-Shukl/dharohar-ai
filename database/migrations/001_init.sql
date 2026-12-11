-- DHAROHAR AI — Postgres + PostGIS schema (Supabase target)
-- Demo runtime uses SQLite; this migration is the production schema.
-- Run: psql "$DATABASE_URL" -f database/migrations/001_init.sql
BEGIN;
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TYPE user_role AS ENUM ('citizen','admin','authority');
CREATE TYPE incident_status AS ENUM ('reported','under_review','verified','action_recommended',
  'resolution_reported','resolution_reviewed','closed','rejected','reopened');
CREATE TYPE data_source AS ENUM ('live_user_submission','verified_historical','public_dataset','seeded_demo','synthetic_test');

CREATE TABLE users (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  role user_role NOT NULL DEFAULT 'citizen',
  display_name text,
  preferred_language text NOT NULL DEFAULT 'en' CHECK (preferred_language IN ('en','hi')),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE heritage_sites (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name text NOT NULL,
  name_hi text,
  description text,
  location geography(Point,4326) NOT NULL,
  heritage_significance smallint NOT NULL DEFAULT 3 CHECK (heritage_significance BETWEEN 1 AND 5),
  qr_identifier text UNIQUE NOT NULL,
  data_source data_source NOT NULL DEFAULT 'seeded_demo',
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE incidents (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  category text NOT NULL CHECK (category IN ('floating_plastic','garbage_dumping','suspected_sewage',
    'water_discoloration','potential_algae','graffiti','heritage_vandalism','surface_cracks',
    'surface_deterioration','vegetation_growth','unknown')),
  title text NOT NULL,
  description text,
  description_hi text,
  location geography(Point,4326) NOT NULL,
  site_id uuid REFERENCES heritage_sites(id),
  priority_score numeric(5,2) CHECK (priority_score BETWEEN 0 AND 100),
  priority_explanation jsonb,
  evidence_quality text CHECK (evidence_quality IN ('low','medium','high')),
  report_count integer NOT NULL DEFAULT 1 CHECK (report_count >= 0),
  recommended_department text,
  status incident_status NOT NULL DEFAULT 'reported',
  data_source data_source NOT NULL DEFAULT 'live_user_submission',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE reports (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid REFERENCES users(id),            -- NULL for guests
  incident_id uuid REFERENCES incidents(id),
  media_url text NOT NULL,
  audio_url text,
  description text,
  location geography(Point,4326) NOT NULL,
  location_accuracy_m real CHECK (location_accuracy_m >= 0),
  category text,
  analysis_status text NOT NULL DEFAULT 'pending'
    CHECK (analysis_status IN ('pending','analysed','failed','needs_review')),
  analysis_source text CHECK (analysis_source IN ('gemini','offline_heuristic')),
  analysis jsonb,
  image_hash text,                              -- perceptual dHash, hex
  duplicate_candidate_of uuid REFERENCES incidents(id),
  data_source data_source NOT NULL DEFAULT 'live_user_submission',
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE historical_images (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  site_id uuid NOT NULL REFERENCES heritage_sites(id),
  image_url text NOT NULL,
  capture_date date,
  source text NOT NULL,
  source_license text NOT NULL,
  image_hash text,
  data_source data_source NOT NULL DEFAULT 'seeded_demo',
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE image_comparisons (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  baseline_image_id uuid REFERENCES historical_images(id),
  current_report_id uuid REFERENCES reports(id),
  alignment_quality text NOT NULL CHECK (alignment_quality IN ('good','poor','inconclusive')),
  similarity_score numeric(5,4) CHECK (similarity_score BETWEEN 0 AND 1),  -- SSIM
  difference_image_url text,
  observation_summary text,
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK (baseline_image_id IS NOT NULL OR current_report_id IS NOT NULL)
);

CREATE TABLE satellite_observations (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  water_body_name text NOT NULL,
  observation_date date NOT NULL,
  estimated_area_km2 numeric(10,4) CHECK (estimated_area_km2 >= 0),  -- surface area, NOT volume/depth
  cloud_coverage_pct numeric(5,2) CHECK (cloud_coverage_pct BETWEEN 0 AND 100),
  imagery_source text NOT NULL,                 -- e.g. 'Sentinel-2 SR via Earth Engine' or 'seeded_demo_synthetic'
  ndwi_threshold numeric(4,3),
  water_mask_url text,
  data_source data_source NOT NULL DEFAULT 'seeded_demo',
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (water_body_name, observation_date, imagery_source)
);

CREATE TABLE grievances (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  incident_id uuid NOT NULL REFERENCES incidents(id),
  hindi_draft text NOT NULL,
  english_draft text NOT NULL,
  recommended_department text,
  reference_number text,                        -- manually entered Sampark reference (P1 UI)
  pdf_url text,
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE resolution_evidence (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  incident_id uuid NOT NULL REFERENCES incidents(id),
  media_url text NOT NULL,
  comparison_result jsonb,
  reviewer_id uuid REFERENCES users(id),
  decision text CHECK (decision IN ('approved_close','needs_more_evidence','reopen')),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE audit_logs (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  actor_id uuid REFERENCES users(id),
  action text NOT NULL,
  resource_type text NOT NULL,
  resource_id uuid,
  details jsonb,
  created_at timestamptz NOT NULL DEFAULT now()
);

-- Spatial + lookup indexes
CREATE INDEX idx_incidents_location ON incidents USING gist (location);
CREATE INDEX idx_reports_location   ON reports   USING gist (location);
CREATE INDEX idx_sites_location     ON heritage_sites USING gist (location);
CREATE INDEX idx_incidents_status   ON incidents (status);
CREATE INDEX idx_incidents_category ON incidents (category);
CREATE INDEX idx_reports_incident   ON reports (incident_id);
CREATE INDEX idx_reports_hash       ON reports (image_hash);
CREATE INDEX idx_audit_resource     ON audit_logs (resource_type, resource_id);

-- Nearby-incident query pattern (50 m duplicate radius):
-- SELECT * FROM incidents
-- WHERE ST_DWithin(location, ST_MakePoint(:lng,:lat)::geography, 50)
--   AND category = :category AND created_at > now() - interval '24 hours';

-- Row Level Security sketch (Supabase). Service-role key bypasses RLS and
-- must never reach the browser. Adjust role claim to your auth setup.
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE reports ENABLE ROW LEVEL SECURITY;
ALTER TABLE incidents ENABLE ROW LEVEL SECURITY;
ALTER TABLE grievances ENABLE ROW LEVEL SECURITY;
ALTER TABLE audit_logs ENABLE ROW LEVEL SECURITY;

CREATE POLICY incidents_public_read ON incidents FOR SELECT
  USING (status NOT IN ('reported','rejected'));           -- unreviewed not public
CREATE POLICY reports_guest_insert ON reports FOR INSERT WITH CHECK (true);  -- + app rate limit
CREATE POLICY reports_owner_read ON reports FOR SELECT
  USING (user_id = auth.uid());
CREATE POLICY admin_all_incidents ON incidents FOR ALL
  USING (coalesce(auth.jwt() ->> 'role','') = 'admin');
CREATE POLICY admin_all_reports ON reports FOR ALL
  USING (coalesce(auth.jwt() ->> 'role','') = 'admin');
CREATE POLICY admin_read_audit ON audit_logs FOR SELECT
  USING (coalesce(auth.jwt() ->> 'role','') = 'admin');
-- heritage_sites / historical_images / satellite_observations: public read via
-- explicit policy when enabling RLS on them; writes admin-only.

COMMIT;
