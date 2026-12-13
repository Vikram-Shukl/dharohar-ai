from conftest import scene_bytes, noise_bytes

def post_report(client, desc="plastic bottles floating garbage in lake", lat=24.5793, lng=73.6837, img=None):
    return client.post("/api/v1/reports",
                       files={"image": ("p.png", img or scene_bytes(), "image/png")},
                       data={"description": desc, "lat": lat, "lng": lng, "language": "en"})

def test_health_and_sites(client):
    h = client.get("/health").json()
    assert h["status"] == "ok" and h["gemini_configured"] is False and h["mode"] == "offline_heuristic"
    sites = client.get("/api/v1/sites").json()
    assert len(sites) == 5 and sites[0]["name"] == "Lake Pichola" and sites[0]["name_hi"]
    qr = client.get("/api/v1/sites/1/qr").json()
    assert qr["report_url"] == "/?site=1" and qr["qr_png_base64"]
    hist = client.get("/api/v1/sites/1/history").json()
    assert hist and "synthetic" in hist[0]["source"].lower()

def test_seeded_incidents_labeled(client):
    inc = client.get("/api/v1/incidents").json()
    seeded = [i for i in inc if i["source_type"] == "seeded_demo"]
    assert len(seeded) >= 8
    sat = client.get("/api/v1/satellite/observations").json()
    assert len(sat) == 4 and all(s["source_type"] == "seeded_demo" for s in sat)
    assert all("NOT" in s["source"] for s in sat)
    dash = client.get("/api/v1/dashboard/summary").json()
    assert dash["total_incidents"] >= 8 and "seeded" in dash["demo_data_notice"].lower()

def test_report_and_duplicate_merge(client):
    r1 = post_report(client); assert r1.status_code == 200, r1.text
    b1 = r1.json()
    assert b1["duplicate_status"] == "new" and b1["duplicate_of"] is None
    assert b1["analysis"]["category"] == "floating_plastic_waste"
    assert b1["analysis"]["mode"] == "offline_heuristic"
    assert b1["analysis"]["human_review_required"] is True
    assert 0 <= b1["priority"]["score"] <= 100 and b1["priority"]["explanation"]
    r2 = post_report(client)  # identical photo, same place/category
    b2 = r2.json()
    assert b2["duplicate_status"] == "merged" and b2["incident_id"] == b1["incident_id"]
    detail = client.get(f"/api/v1/incidents/{b1['incident_id']}").json()
    assert detail["report_count"] == 2 and len(detail["reports"]) == 2
    assert detail["status_history"]

def test_different_problem_same_location_not_merged(client):
    r = post_report(client, desc="graffiti spray paint on wall")
    assert r.json()["duplicate_status"] == "new"
    assert r.json()["analysis"]["category"] == "graffiti"

def test_invalid_upload_and_auth(client):
    bad = client.post("/api/v1/reports",
                      files={"image": ("x.txt", b"not an image", "text/plain")},
                      data={"lat": 24.57, "lng": 73.68})
    assert bad.status_code in (415, 422)
    fake = client.post("/api/v1/reports",
                       files={"image": ("x.png", b"not an image", "image/png")},
                       data={"lat": 24.57, "lng": 73.68})
    assert fake.status_code == 422
    inc = client.get("/api/v1/incidents").json()[0]
    noauth = client.patch(f"/api/v1/incidents/{inc['id']}/status", json={"status": "under_review"})
    assert noauth.status_code == 401
    bad_transition = client.patch(f"/api/v1/incidents/{inc['id']}/status",
                                  json={"status": "closed"}, headers={"X-Admin-Token": "demo-admin"})
    assert bad_transition.status_code == 409
    ok = client.patch(f"/api/v1/incidents/{inc['id']}/status",
                      json={"status": "under_review", "note": "triage"},
                      headers={"X-Admin-Token": "demo-admin"})
    assert ok.status_code == 200 and ok.json()["status"] == "under_review"

def test_comparison_grievance_pdf_resolution(client):
    cmp = client.post("/api/v1/comparisons",
                      files={"baseline": ("b.png", scene_bytes(), "image/png"),
                             "current": ("c.png", scene_bytes(change=True), "image/png")}).json()
    assert cmp["verdict"] == "change_detected" and cmp["diff_image_url"]
    inc_id = post_report(client, desc="garbage kachra dumping near ghat", lat=24.5805, lng=73.6785).json()["incident_id"]
    g = client.post("/api/v1/grievances/generate", json={"incident_id": inc_id}).json()
    assert g["sampark_url"] == "https://sampark.rajasthan.gov.in/"
    assert "महोदय" in g["hindi_draft"] and "Subject" in g["english_draft"]
    assert g["whatsapp_url_en"].startswith("https://wa.me/919461067924?text=")
    assert g["whatsapp_url_hi"].startswith("https://wa.me/919461067924?text=")
    assert len(g["complaint_text_en"]) < 900 and len(g["complaint_text_hi"]) < 900
    assert g["sampark_helpline"] == "181"
    pdf = client.get(f"/api/v1/grievances/{g['id']}/pdf")
    assert pdf.status_code == 200 and pdf.content[:4] == b"%PDF"
    res = client.post(f"/api/v1/incidents/{inc_id}/resolution",
                      files={"image": ("r.png", scene_bytes(change=True), "image/png")}).json()
    assert res["human_approval_required"] is True
    assert res["recommendation"] in ("likely_improved", "still_visible", "inconclusive")

def test_nearby_and_media_traversal(client):
    near = client.get("/api/v1/incidents/nearby", params={"lat": 24.5793, "lng": 73.6837, "radius_m": 300}).json()
    assert near and all("distance_m" in n for n in near)
    assert client.get("/media/..%2F..%2Fetc%2Fpasswd").status_code in (400, 404)
    assert client.get("/media/demo_lake.png").status_code == 200

def test_governance_register_and_audit_trail(client):
    r1 = post_report(client, lat=24.5805, lng=73.6785)
    assert r1.status_code == 200, r1.text
    inc_id = r1.json()["incident_id"]
    post_report(client, lat=24.5805, lng=73.6785)  # identical -> merged
    g = client.post("/api/v1/grievances/generate", json={"incident_id": inc_id}).json()
    assert g["id"]
    patch = client.patch(f"/api/v1/incidents/{inc_id}/status",
                         json={"status": "under_review", "note": "checking"},
                         headers={"X-Admin-Token": "demo-admin"})
    assert patch.status_code == 200, patch.text
    gov = client.get("/api/v1/governance/register").json()
    assert gov["counts"]["seeded_demo"] >= 8 and gov["counts"]["live"] >= 1
    assert all("source_label" in row for row in gov["register"])
    assert any(row["source_label"] == "seeded_demo" for row in gov["register"])
    actions = {e["action"] for e in gov["audit_events"]}
    assert {"report_created", "duplicate_merged", "grievance_generated", "status_changed"} <= actions
    assert all(e["created_at"] for e in gov["audit_events"])

def test_incidents_geojson(client):
    post_report(client, lat=24.5805, lng=73.6785)
    res = client.get("/api/v1/incidents.geojson")
    assert res.status_code == 200
    assert "geo+json" in res.headers["content-type"]
    fc = res.json()
    assert fc["type"] == "FeatureCollection" and len(fc["features"]) >= 9
    f = fc["features"][0]
    assert f["geometry"]["type"] == "Point" and len(f["geometry"]["coordinates"]) == 2
    assert {"id", "category", "status", "priority_label", "source_type"} <= set(f["properties"])
    seeded = client.get("/api/v1/incidents.geojson", params={"priority": "high"}).json()
    assert all(x["properties"]["priority_label"] == "high" for x in seeded["features"])

def test_heritage_demo_pair_every_site(client):
    """Regression: sites 2/4 had no baseline (404), site 3 ghat scene was
    too flat for ORB (inconclusive). Every listed site must compare."""
    for sid in (1, 2, 3, 4, 5):
        r = client.post("/api/v1/comparisons", data={"site_id": sid, "use_demo_pair": "1"})
        assert r.status_code == 200, (sid, r.text)
        d = r.json()
        assert d["verdict"] == "change_detected", (sid, d)
        assert d["alignment_quality"] >= 0.35 and d["ssim"] is not None

def test_map_tile_headers(client):
    """OSM tiles 403 without Referer; policy must send origin cross-site."""
    r = client.get("/health")
    assert r.headers["referrer-policy"] == "strict-origin-when-cross-origin"
    assert "tile.openstreetmap.org" in r.headers["content-security-policy"]
    assert "cartocdn" not in r.headers["content-security-policy"]
