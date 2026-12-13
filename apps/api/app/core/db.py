import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from PIL import Image, ImageDraw
from . import config

SCHEMA = """
CREATE TABLE IF NOT EXISTS sites(id INTEGER PRIMARY KEY, name TEXT, name_hi TEXT,
 lat REAL, lng REAL, heritage_significance REAL, qr_identifier TEXT UNIQUE, description TEXT);
CREATE TABLE IF NOT EXISTS incidents(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT,
 category TEXT, status TEXT DEFAULT 'reported', lat REAL, lng REAL,
 priority_score REAL, priority_label TEXT, evidence_quality REAL, report_count INTEGER DEFAULT 1,
 recommended_department TEXT, source_type TEXT DEFAULT 'live_user_submission',
 description_en TEXT, description_hi TEXT, image_url TEXT, site_id INTEGER,
 created_at TEXT, updated_at TEXT);
CREATE TABLE IF NOT EXISTS reports(id INTEGER PRIMARY KEY AUTOINCREMENT, incident_id INTEGER,
 image_path TEXT, audio_path TEXT, description TEXT, lat REAL, lng REAL, language TEXT,
 category TEXT, image_hash TEXT, analysis_json TEXT, source_type TEXT DEFAULT 'live_user_submission',
 created_at TEXT);
CREATE TABLE IF NOT EXISTS status_history(id INTEGER PRIMARY KEY AUTOINCREMENT,
 incident_id INTEGER, from_status TEXT, to_status TEXT, note TEXT, actor TEXT, created_at TEXT);
CREATE TABLE IF NOT EXISTS grievances(id INTEGER PRIMARY KEY AUTOINCREMENT, incident_id INTEGER,
 hindi_draft TEXT, english_draft TEXT, recommended_department TEXT, reference_number TEXT, created_at TEXT);
CREATE TABLE IF NOT EXISTS satellite_observations(id INTEGER PRIMARY KEY AUTOINCREMENT,
 water_body TEXT, observation_date TEXT, estimated_area_km2 REAL, cloud_coverage_pct REAL,
 source TEXT, source_type TEXT, water_mask_url TEXT, limitations TEXT);
CREATE TABLE IF NOT EXISTS historical_images(id INTEGER PRIMARY KEY AUTOINCREMENT, site_id INTEGER,
 image_url TEXT, capture_date TEXT, source TEXT, source_license TEXT, image_hash TEXT);
CREATE TABLE IF NOT EXISTS audit_logs(id INTEGER PRIMARY KEY AUTOINCREMENT, actor TEXT,
 action TEXT, resource_type TEXT, resource_id INTEGER, detail TEXT, created_at TEXT);
CREATE TABLE IF NOT EXISTS sampark_outbox(id INTEGER PRIMARY KEY AUTOINCREMENT,
 incident_id INTEGER, report_id INTEGER, citizen_name TEXT, citizen_mobile TEXT,
 citizen_email TEXT, language TEXT, recipient TEXT, subject TEXT, body TEXT,
 status TEXT, error TEXT, created_at TEXT, sent_at TEXT);
CREATE INDEX IF NOT EXISTS idx_outbox_inc_mobile ON sampark_outbox(incident_id,citizen_mobile);
CREATE INDEX IF NOT EXISTS idx_inc_latlng ON incidents(lat,lng);
CREATE INDEX IF NOT EXISTS idx_rep_inc ON reports(incident_id);
"""

def now():
    return datetime.now(timezone.utc).isoformat()

def connect():
    config.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    config.DEMO_DIR.mkdir(parents=True, exist_ok=True)
    p = config.db_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(p)
    conn.row_factory = sqlite3.Row
    return conn

SITES = [
    (1, "Lake Pichola", "झील पिछोला", 24.5760, 73.6800, 9.5, "site-lake-pichola", "Historic lake adjoining City Palace and old city ghats."),
    (2, "Fateh Sagar Lake", "फतेह सागर झील", 24.5950, 73.6750, 8.5, "site-fateh-sagar", "Northern lake with public promenade and Nehru Park island."),
    (3, "Gangaur Ghat", "गंगौर घाट", 24.5793, 73.6837, 9.0, "site-gangaur-ghat", "Ceremonial ghat on Lake Pichola near Bagore Ki Haveli."),
    (4, "Ambrai Ghat", "अम्बराई घाट", 24.5805, 73.6785, 8.0, "site-ambrai-ghat", "Ghat opposite City Palace, popular repeat-photography viewpoint."),
    (5, "City Palace / Old City", "सिटी पैलेस / पुराना शहर", 24.5764, 73.6835, 10.0, "site-city-palace", "Heritage palace complex and surrounding old-city fabric."),
]
# (title, category, lat, lng, score, label, dept, days_ago)
SEEDED = [
    ("Seeded demo: plastic waste near Gangaur Ghat steps", "floating_plastic_waste", 24.5794, 73.6836, 78, "high", "Udaipur Municipal Corporation - Lake Conservation Cell", 3),
    ("Seeded demo: garbage pile at Fateh Sagar promenade", "garbage_dumping", 24.5952, 73.6748, 64, "medium", "Udaipur Municipal Corporation - Sanitation Department", 4),
    ("Seeded demo: suspected drain discharge, Pichola inflow", "suspected_sewage_discharge", 24.5748, 73.6790, 86, "high", "Rajasthan State Pollution Control Board / Udaipur Municipal Corporation", 2),
    ("Seeded demo: graffiti on old-city wall", "graffiti", 24.5770, 73.6842, 42, "medium", "Udaipur Municipal Corporation / Archaeology & Museums Department, Rajasthan", 5),
    ("Seeded demo: visible crack on heritage facade", "visible_surface_cracks", 24.5766, 73.6833, 68, "medium", "Archaeology & Museums Department, Rajasthan", 6),
    ("Seeded demo: green discoloration patch, Fateh Sagar", "potential_algae_growth", 24.5945, 73.6755, 58, "medium", "Udaipur Municipal Corporation - Lake Conservation Cell", 3),
    ("Seeded demo: vegetation growth on ghat masonry", "vegetation_on_structure", 24.5806, 73.6784, 35, "low", "Archaeology & Museums Department, Rajasthan", 7),
    ("Seeded demo: surface deterioration, Ambrai wall", "surface_deterioration", 24.5803, 73.6787, 52, "medium", "Archaeology & Museums Department, Rajasthan", 4),
]

def _demo_scene(path: Path, kind: str):
    """Programmatically drawn DEMO scene (not a real photograph)."""
    img = Image.new("RGB", (640, 480), (247, 244, 237))
    d = ImageDraw.Draw(img)
    if kind == "lake":
        d.rectangle([0, 0, 640, 200], fill=(180, 210, 220))          # sky
        d.rectangle([0, 200, 640, 480], fill=(52, 125, 145))         # lake blue
        d.polygon([(0, 200), (180, 120), (360, 200)], fill=(23, 61, 50))
        d.rectangle([420, 110, 560, 200], fill=(217, 197, 165))      # sandstone palace block
        for x in range(435, 555, 28): d.rectangle([x, 130, x+14, 165], fill=(23, 32, 29))
        for i in range(6): d.line([40+i*90, 260+i*28, 220+i*90, 260+i*28], fill=(247, 244, 237), width=3)
    elif kind == "ghat":
        d.rectangle([0, 0, 640, 170], fill=(180, 210, 220))
        d.rectangle([0, 330, 640, 480], fill=(52, 125, 145))
        for i in range(6):
            y = 170 + i * 27
            d.rectangle([0, y, 640, y+25], fill=(217-i*8, 197-i*8, 165-i*8))
        d.rectangle([470, 60, 540, 170], fill=(217, 197, 165))       # chhatri
        d.polygon([(460, 60), (505, 20), (550, 60)], fill=(23, 61, 50))
        # masonry texture so ORB finds keypoints (flat bands gave inconclusive)
        for i in range(6):
            y = 170 + i * 27
            for x in range(20 + (i % 2) * 40, 620, 80):
                d.rectangle([x, y + 5, x + 34, y + 20], outline=(90, 70, 50), width=2)
                d.ellipse([x + 44, y + 7, x + 56, y + 19], fill=(23, 61, 50))
        for x in range(40, 460, 60):
            d.rectangle([x, 80, x + 36, 150], fill=(217, 197, 165), outline=(90, 70, 50), width=2)
            d.arc([x, 58, x + 36, 102], 180, 360, fill=(247, 244, 237), width=4)
    else:  # palace facade
        d.rectangle([0, 0, 640, 480], fill=(217, 197, 165))
        d.rectangle([0, 0, 640, 60], fill=(23, 61, 50))
        for r in range(3):
            for c in range(5):
                x, y = 50 + c*115, 95 + r*120
                d.rectangle([x, y, x+62, y+88], fill=(23, 32, 29))
                d.arc([x, y-22, x+62, y+30], 180, 360, fill=(247, 244, 237), width=5)
    d.rectangle([0, 448, 640, 480], fill=(23, 32, 29))
    d.text((12, 458), "DEMO SYNTHETIC BASELINE - NOT A REAL PHOTOGRAPH", fill=(247, 244, 237))
    img.save(path, "PNG")

def init_db():
    conn = connect()
    conn.executescript(SCHEMA)
    if conn.execute("SELECT COUNT(*) c FROM sites").fetchone()["c"] == 0:
        conn.executemany("INSERT INTO sites VALUES (?,?,?,?,?,?,?,?)", SITES)
        base = datetime.now(timezone.utc)
        for title, cat, lat, lng, score, label, dept, days in SEEDED:
            ts = (base - timedelta(days=days)).isoformat()
            cur = conn.execute(
                "INSERT INTO incidents(title,category,status,lat,lng,priority_score,priority_label,"
                "evidence_quality,report_count,recommended_department,source_type,description_en,"
                "description_hi,image_url,created_at,updated_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (title, cat, "reported", lat, lng, score, label, 0.5, 1, dept, "seeded_demo",
                 "Seeded demonstration record - not a verified conservation observation.",
                 "प्रदर्शन हेतु बीज रिकॉर्ड - सत्यापित संरक्षण अवलोकन नहीं है।",
                 "/media/demo_lake.png", ts, ts))
            conn.execute("INSERT INTO status_history(incident_id,from_status,to_status,note,actor,created_at)"
                         " VALUES (?,?,?,?,?,?)", (cur.lastrowid, None, "reported", "Seeded demo record", "system", ts))
        sat = [
            ("Lake Pichola", "2024-03-15", 6.82, 4.0), ("Lake Pichola", "2025-03-18", 6.41, 7.0),
            ("Fateh Sagar Lake", "2024-03-15", 3.94, 5.0), ("Fateh Sagar Lake", "2025-03-18", 3.71, 6.0),
        ]
        for lake, date, area, cloud in sat:
            conn.execute("INSERT INTO satellite_observations(water_body,observation_date,estimated_area_km2,"
                         "cloud_coverage_pct,source,source_type,water_mask_url,limitations) VALUES (?,?,?,?,?,?,?,?)",
                         (lake, date, area, cloud,
                          "Seeded synthetic demo values - NOT Sentinel-2 / Earth Engine measurements",
                          "seeded_demo", None,
                          "Synthetic demonstration data. Real NDWI processing requires Earth Engine access; "
                          "surface-water area is not volume or depth."))
    # Ensure a labelled synthetic baseline exists for EVERY site (also on
    # pre-existing DBs), so Heritage demo pair never 404s for a listed site.
    for site_id, kind, fname in [(1, "lake", "demo_lake.png"), (2, "lake", "demo_fateh.png"),
                                 (3, "ghat", "demo_ghat.png"), (4, "ghat", "demo_ambrai.png"),
                                 (5, "palace", "demo_palace.png")]:
        _demo_scene(config.DEMO_DIR / fname, kind)  # deterministic; refresh texture fixes
        if conn.execute("SELECT COUNT(*) c FROM historical_images WHERE site_id=?",
                        (site_id,)).fetchone()["c"] == 0:
            conn.execute("INSERT INTO historical_images(site_id,image_url,capture_date,source,source_license,image_hash)"
                         " VALUES (?,?,?,?,?,?)",
                         (site_id, f"/media/{fname}", "2024-01-15",
                          "Programmatically generated synthetic demo scene (Pillow)",
                          "Demo only - not a real historical photograph", ""))
    conn.commit()
    conn.close()
