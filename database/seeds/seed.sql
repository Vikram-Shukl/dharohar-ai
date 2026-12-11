-- DHAROHAR AI seed — ALL rows are seeded_demo demonstration data.
-- Site coordinates are approximate real locations in Udaipur (for map placement);
-- incidents and satellite values are synthetic and must never be shown as real
-- observations or measurements.
BEGIN;

INSERT INTO heritage_sites (name, name_hi, description, location, heritage_significance, qr_identifier, data_source) VALUES
 ('Lake Pichola',        'पिछोला झील',   'Historic lake, Old City waterfront',      ST_MakePoint(73.6800,24.5710)::geography, 5, 'UDA-PICHOLA-01',  'seeded_demo'),
 ('Fateh Sagar Lake',    'फतेह सागर झील','Northern lake, promenade and ghats',      ST_MakePoint(73.6750,24.5940)::geography, 4, 'UDA-FATEH-01',    'seeded_demo'),
 ('Gangaur Ghat',        'गणगौर घाट',    'Ceremonial ghat on Lake Pichola',         ST_MakePoint(73.6835,24.5766)::geography, 5, 'UDA-GANGAUR-01',  'seeded_demo'),
 ('Ambrai Ghat',         'अम्बराई घाट',  'Ghat opposite City Palace',               ST_MakePoint(73.6793,24.5789)::geography, 4, 'UDA-AMBRAI-01',   'seeded_demo'),
 ('Old City Heritage Point','पुराना शहर','Selected Old City heritage structure',   ST_MakePoint(73.6850,24.5800)::geography, 4, 'UDA-OLDCITY-01',  'seeded_demo')
ON CONFLICT (qr_identifier) DO NOTHING;

INSERT INTO incidents (category,title,description,location,priority_score,evidence_quality,report_count,recommended_department,status,data_source) VALUES
 ('floating_plastic','Seeded demo: floating plastic near Gangaur Ghat','Demonstration record, not a real observation.',ST_MakePoint(73.6835,24.5766)::geography,72,'medium',3,'Udaipur Municipal Corporation','verified','seeded_demo'),
 ('garbage_dumping','Seeded demo: garbage accumulation at Ambrai Ghat','Demonstration record, not a real observation.',ST_MakePoint(73.6793,24.5789)::geography,58,'medium',2,'Udaipur Municipal Corporation','under_review','seeded_demo'),
 ('suspected_sewage','Seeded demo: suspected discharge, Fateh Sagar inlet','Demonstration record; visual suspicion only, no chemical claim.',ST_MakePoint(73.6750,24.5940)::geography,81,'low',1,'Rajasthan State Pollution Control Board','reported','seeded_demo'),
 ('graffiti','Seeded demo: graffiti on Old City heritage wall','Demonstration record, not a real observation.',ST_MakePoint(73.6850,24.5800)::geography,44,'high',1,'Department of Archaeology & Museums, Rajasthan','action_recommended','seeded_demo'),
 ('water_discoloration','Seeded demo: unusual water colour, Lake Pichola','Demonstration record; visible colour only.',ST_MakePoint(73.6800,24.5710)::geography,63,'low',2,'Rajasthan State Pollution Control Board','under_review','seeded_demo');

-- Synthetic placeholder values ONLY to exercise the dashboard UI.
-- Replace with dated Earth Engine exports (scripts/earth_engine_ndwi.py).
INSERT INTO satellite_observations (water_body_name,observation_date,estimated_area_km2,cloud_coverage_pct,imagery_source,ndwi_threshold,data_source) VALUES
 ('Lake Pichola','2025-01-15',4.10,5.0,'seeded_demo_synthetic_NOT_A_MEASUREMENT',0.0,'seeded_demo'),
 ('Lake Pichola','2026-01-15',3.85,8.0,'seeded_demo_synthetic_NOT_A_MEASUREMENT',0.0,'seeded_demo'),
 ('Fateh Sagar Lake','2025-01-15',3.60,4.0,'seeded_demo_synthetic_NOT_A_MEASUREMENT',0.0,'seeded_demo'),
 ('Fateh Sagar Lake','2026-01-15',3.45,6.0,'seeded_demo_synthetic_NOT_A_MEASUREMENT',0.0,'seeded_demo')
ON CONFLICT DO NOTHING;

COMMIT;
