"""DHAROHAR AI API - FastAPI modular monolith (SQLite default).
Run: .venv/bin/uvicorn app.main:app --app-dir apps/api --port 8000"""
import base64, io, json, secrets, time
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fastapi import FastAPI, File, Form, Header, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from starlette.concurrency import run_in_threadpool
from PIL import Image

from .agents.orchestrator import ReportingOrchestrator
from .core import config, db
from .schemas import GrievanceRequest, SendToSamparkRequest, StatusUpdate
from .services import cv as cv_svc
from .services import grievance as grievance_svc
from .services import sampark_email as sampark_svc
from .services.geo import haversine_m

app = FastAPI(title="Dharohar AI API", version="1.0.0",
              description="Heritage & lake conservation intelligence for Udaipur. "
                          "Seeded demo data is always labeled source_type=seeded_demo.")
app.add_middleware(CORSMiddleware, allow_origins=config.CORS_ORIGINS,
                   allow_methods=["GET", "POST", "PATCH"], allow_headers=["*"])
orchestrator = ReportingOrchestrator()
_rate = defaultdict(list)

@app.middleware("http")
async def security_headers(request, call_next):
    resp = await call_next(request)
    resp.headers.update({"X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY",
                         "Referrer-Policy": "strict-origin-when-cross-origin",
                         "Content-Security-Policy": "default-src 'self'; "
                         "img-src 'self' data: blob: https://tile.openstreetmap.org https://*.tile.openstreetmap.org https://*.basemaps.cartocdn.com https://unpkg.com; "
                         "style-src 'self' 'unsafe-inline' https://unpkg.com https://fonts.googleapis.com; "
                         "font-src 'self' https://fonts.gstatic.com; "
                         "script-src 'self' 'unsafe-inline' https://unpkg.com; "
                         "connect-src 'self'; media-src 'self' blob:"})
    return resp

@app.on_event("startup")
def _startup():
    db.init_db()

db.init_db()  # also at import so TestClient without lifespan works

# ---------- helpers ----------
ALLOWED = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}
TRANSITIONS = {
    "reported": {"under_review", "rejected"},
    "under_review": {"verified", "rejected"},
    "verified": {"action_recommended", "rejected"},
    "action_recommended": {"resolution_reported"},
    "resolution_reported": {"resolution_reviewed", "action_recommended"},
    "resolution_reviewed": {"closed", "reopened"},
    "closed": {"reopened"}, "rejected": {"reopened"}, "reopened": {"under_review"},
}

def rate_limit(request: Request):
    ip = request.client.host if request.client else "unknown"
    now = time.time()
    _rate[ip] = [t for t in _rate[ip] if now - t < 3600]
    if len(_rate[ip]) >= config.RATE_LIMIT_PER_HOUR:
        raise HTTPException(429, "Guest report rate limit exceeded; try again later.")
    _rate[ip].append(now)

async def read_image(upload: UploadFile) -> tuple[bytes, str]:
    data = await upload.read()
    if len(data) > config.MAX_UPLOAD_BYTES:
        raise HTTPException(413, "Image exceeds 8MB limit.")
    if upload.content_type not in ALLOWED:
        raise HTTPException(415, "Only JPEG, PNG or WebP images are accepted.")
    try:
        img = Image.open(io.BytesIO(data)); img.verify()
        fmt = Image.open(io.BytesIO(data)).format
    except Exception:
        raise HTTPException(422, "File is not a valid image.")
    if fmt not in ("JPEG", "PNG", "WEBP"):
        raise HTTPException(415, "Only JPEG, PNG or WebP images are accepted.")
    return data, upload.content_type

def save_upload(data: bytes, ext: str) -> str:
    name = secrets.token_hex(12) + ext
    (config.UPLOAD_DIR / name).write_bytes(data)
    return name

def incident_dict(row) -> dict:
    d = dict(row)
    return {k: d.get(k) for k in
            ["id", "title", "category", "status", "lat", "lng", "priority_score",
             "priority_label", "evidence_quality", "report_count",
             "recommended_department", "created_at", "source_type",
             "description_en", "description_hi", "image_url"]}

def nearest_site(conn, lat, lng):
    best, best_d = None, 1e18
    for s in conn.execute("SELECT * FROM sites"):
        dist = haversine_m(lat, lng, s["lat"], s["lng"])
        if dist < best_d: best, best_d = s, dist
    return best, best_d

def audit(conn, actor, action, resource_type, resource_id, detail):
    """Append-only audit trail (governance transparency). Never stores secrets/PII."""
    conn.execute("INSERT INTO audit_logs(actor,action,resource_type,resource_id,detail,created_at)"
                 " VALUES (?,?,?,?,?,?)", (actor, action, resource_type, resource_id, detail[:300], db.now()))

# ---------- endpoints ----------
@app.get("/health")
def health():
    mode = (f"gemini:{config.GEMINI_MODEL}" if config.GEMINI_API_KEY
            else f"gemini_live_connector:{config.GEMINI_MODEL}" if config.GEMINI_CONNECTOR
            else "offline_heuristic")
    return {"status": "ok",
            "gemini_configured": bool(config.GEMINI_API_KEY or config.GEMINI_CONNECTOR),
            "mode": mode,
            "sampark_email_configured": sampark_svc.smtp_configured()}

@app.get("/api/v1/sites")
def sites():
    conn = db.connect()
    rows = [dict(r) for r in conn.execute("SELECT * FROM sites ORDER BY id")]
    conn.close(); return rows

@app.get("/api/v1/sites/{site_id}/history")
def site_history(site_id: int):
    conn = db.connect()
    rows = [dict(r) for r in conn.execute(
        "SELECT id,capture_date,source,source_license,image_url FROM historical_images WHERE site_id=?",
        (site_id,))]
    conn.close(); return rows

@app.get("/api/v1/sites/{site_id}/qr")
def site_qr(site_id: int):
    conn = db.connect()
    s = conn.execute("SELECT * FROM sites WHERE id=?", (site_id,)).fetchone()
    conn.close()
    if not s: raise HTTPException(404, "Site not found.")
    report_url = f"/?site={site_id}"
    qr_b64 = None
    try:
        import qrcode
        buf = io.BytesIO(); qrcode.make(report_url).save(buf, "PNG")
        qr_b64 = base64.b64encode(buf.getvalue()).decode()
    except Exception:
        pass
    return {"qr_identifier": s["qr_identifier"], "report_url": report_url, "qr_png_base64": qr_b64}

@app.get("/api/v1/incidents")
def list_incidents(category: str = "", status: str = "", priority: str = ""):
    q, args = "SELECT * FROM incidents WHERE 1=1", []
    if category: q += " AND category=?"; args.append(category)
    if status: q += " AND status=?"; args.append(status)
    if priority: q += " AND priority_label=?"; args.append(priority)
    q += " ORDER BY priority_score DESC, created_at DESC"
    conn = db.connect()
    rows = [incident_dict(r) for r in conn.execute(q, args)]
    conn.close(); return rows

@app.get("/api/v1/incidents/nearby")
def nearby(lat: float, lng: float, radius_m: float = 500):
    conn = db.connect(); out = []
    for r in conn.execute("SELECT * FROM incidents"):
        dist = haversine_m(lat, lng, r["lat"], r["lng"])
        if dist <= radius_m:
            d = incident_dict(r); d["distance_m"] = round(dist, 1); out.append(d)
    conn.close()
    return sorted(out, key=lambda d: d["distance_m"])

@app.get("/api/v1/incidents/{incident_id}")
def incident_detail(incident_id: int):
    conn = db.connect()
    row = conn.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
    if not row: conn.close(); raise HTTPException(404, "Incident not found.")
    d = incident_dict(row)
    d["reports"] = [{k: r[k] for k in ["id", "description", "lat", "lng", "language",
                                       "category", "source_type", "created_at"]}
                    | {"image_url": f"/media/{Path(r['image_path']).name}" if r["image_path"] else None,
                       "analysis": json.loads(r["analysis_json"]) if r["analysis_json"] else None}
                    for r in conn.execute("SELECT * FROM reports WHERE incident_id=? ORDER BY id", (incident_id,))]
    d["status_history"] = [dict(r) for r in conn.execute(
        "SELECT from_status,to_status,note,actor,created_at FROM status_history WHERE incident_id=? ORDER BY id",
        (incident_id,))]
    conn.close(); return d

@app.post("/api/v1/reports")
async def create_report(request: Request, image: UploadFile = File(...),
                        audio: UploadFile | None = File(None),
                        description: str = Form(""), lat: float = Form(...),
                        lng: float = Form(...), language: str = Form("en"),
                        site_id: int | None = Form(None)):
    rate_limit(request)
    if not (-90 <= lat <= 90 and -180 <= lng <= 180):
        raise HTTPException(422, "Invalid coordinates.")
    data, mime = await read_image(image)
    audio_data, audio_mime = None, "audio/webm"
    audio_name = None
    if audio is not None and audio.filename:
        audio_data = await audio.read()
        if len(audio_data) > config.MAX_UPLOAD_BYTES:
            raise HTTPException(413, "Audio exceeds 8MB limit.")
        audio_mime = audio.content_type or "audio/webm"
        audio_name = save_upload(audio_data, Path(audio.filename).suffix[:6] or ".webm")
    image_name = save_upload(data, ALLOWED[mime])
    img_hash = cv_svc.dhash(data)
    conn = db.connect()
    site, site_dist = nearest_site(conn, lat, lng)
    if site_id:
        row = conn.execute("SELECT * FROM sites WHERE id=?", (site_id,)).fetchone()
        if row: site, site_dist = row, haversine_m(lat, lng, row["lat"], row["lng"])
    heritage = site["heritage_significance"] if site and site_dist < 1500 else 4.0
    exposure = 75.0 if site_dist < 500 else 50.0
    location_ctx = f"Near {site['name']}, Udaipur ({site_dist:.0f}m away)" if site else "Udaipur"
    # sync Gemini/CV work off the event loop so /health stays responsive
    analysis, priority = await run_in_threadpool(
        orchestrator.process_report, data, mime, description, location_ctx,
        audio_data, audio_mime, heritage, exposure, 20.0)
    # duplicate detection: 50m + 24h + same category + perceptual hash
    cutoff = (datetime.now(timezone.utc) - timedelta(hours=24)).isoformat()
    duplicate_of, duplicate_status, best_ham = None, "new", 65
    for inc in conn.execute("SELECT * FROM incidents WHERE category=? AND created_at>=? "
                            "AND status NOT IN ('closed','rejected')", (analysis.category, cutoff)):
        if haversine_m(lat, lng, inc["lat"], inc["lng"]) > 50:
            continue
        for rep in conn.execute("SELECT image_hash FROM reports WHERE incident_id=?", (inc["id"],)):
            ham = cv_svc.hamming(img_hash, rep["image_hash"] or "")
            if ham < best_ham:
                best_ham, duplicate_of = ham, inc["id"]
    if duplicate_of is not None and best_ham <= 10:
        duplicate_status = "merged"
        incident_id = duplicate_of
        conn.execute("UPDATE incidents SET report_count=report_count+1, updated_at=? WHERE id=?",
                     (db.now(), incident_id))
        # recurrence rises with corroborating reports; recompute priority
        rc = conn.execute("SELECT report_count FROM incidents WHERE id=?", (incident_id,)).fetchone()[0]
        priority = orchestrator.conservation.priority(
            analysis.severity, analysis.category, heritage, exposure,
            recurrence=min(100.0, 20 + rc * 20))
        conn.execute("UPDATE incidents SET priority_score=?, priority_label=? WHERE id=?",
                     (priority["score"], priority["label"], incident_id))
    else:
        if duplicate_of is not None and best_ham <= 22:
            duplicate_status = "needs_review"  # uncertain: keep separate, flag candidate
        else:
            duplicate_of = None
        cur = conn.execute(
            "INSERT INTO incidents(title,category,status,lat,lng,priority_score,priority_label,"
            "evidence_quality,report_count,recommended_department,source_type,description_en,"
            "description_hi,image_url,site_id,created_at,updated_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (f"{analysis.category.replace('_',' ').title()} near {site['name'] if site else 'Udaipur'}",
             analysis.category, "reported", lat, lng, priority["score"], priority["label"],
             analysis.evidence_quality, 1, analysis.recommended_department,
             "live_user_submission", analysis.description_en, analysis.description_hi,
             f"/media/{image_name}", site["id"] if site else None, db.now(), db.now()))
        incident_id = cur.lastrowid
        conn.execute("INSERT INTO status_history(incident_id,from_status,to_status,note,actor,created_at)"
                     " VALUES (?,?,?,?,?,?)",
                     (incident_id, None, "reported",
                      "Citizen report" + (f"; possible duplicate of #{duplicate_of}, needs human review"
                                          if duplicate_status == "needs_review" else ""),
                      "citizen", db.now()))
    cur = conn.execute(
        "INSERT INTO reports(incident_id,image_path,audio_path,description,lat,lng,language,category,"
        "image_hash,analysis_json,source_type,created_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        (incident_id, image_name, audio_name, description[:2000], lat, lng, language,
         analysis.category, img_hash, analysis.model_dump_json(), "live_user_submission", db.now()))
    report_id = cur.lastrowid
    audit(conn, "citizen", "report_created", "report", report_id,
          f"incident #{incident_id}, category {analysis.category}, mode {analysis.mode}")
    if duplicate_status == "merged":
        audit(conn, "system", "duplicate_merged", "incident", incident_id,
              f"report #{report_id} merged (hamming {best_ham})")
    elif duplicate_status == "needs_review":
        audit(conn, "system", "duplicate_needs_review", "incident", incident_id,
              f"possible duplicate of #{duplicate_of} (hamming {best_ham}), human review required")
    conn.commit(); conn.close()
    return {"report_id": report_id, "incident_id": incident_id,
            "duplicate_of": duplicate_of if duplicate_status != "new" else None,
            "duplicate_status": duplicate_status,
            "analysis": analysis.model_dump(), "priority": priority}

def _comparison_response(result: dict):
    diff_url = None
    if result.get("diff_png"):
        name = save_upload(result["diff_png"], ".png")
        diff_url = f"/media/{name}"
    return {"alignment_quality": result["alignment_quality"], "ssim": result["ssim"],
            "verdict": result["verdict"], "change_regions": result["change_regions"],
            "summary_en": result["summary_en"], "summary_hi": result["summary_hi"],
            "limitations": result["limitations"], "diff_image_url": diff_url}

@app.post("/api/v1/comparisons")
async def comparisons(current: UploadFile | None = File(None),
                      baseline: UploadFile | None = File(None),
                      site_id: int | None = Form(None),
                      demo: str | None = Form(None),
                      use_demo_pair: str | None = Form(None)):
    cur_data = None
    if current is not None and current.filename:
        cur_data, _ = await read_image(current)
    if baseline is not None and baseline.filename:
        base_data, _ = await read_image(baseline)
    elif site_id:
        conn = db.connect()
        row = conn.execute("SELECT image_url FROM historical_images WHERE site_id=? ORDER BY id LIMIT 1",
                           (site_id,)).fetchone()
        conn.close()
        if not row: raise HTTPException(404, "No baseline image for this site.")
        path = config.DEMO_DIR / Path(row["image_url"]).name
        if not path.exists(): path = config.UPLOAD_DIR / Path(row["image_url"]).name
        base_data = path.read_bytes()
    else:
        raise HTTPException(422, "Provide either a baseline file or site_id.")
    if cur_data is None:
        if not (demo or use_demo_pair):
            raise HTTPException(422, "Provide a current photo, or use the seeded demo pair.")
        # Seeded demo pair: derive a "current" frame from the synthetic baseline
        # with a visible colour change, clearly a demonstration, not a real photo.
        import io as _io
        from PIL import Image as _Image, ImageDraw as _Draw
        img = _Image.open(_io.BytesIO(base_data)).convert("RGB")
        d = _Draw.Draw(img)
        w, h = img.size
        d.rectangle([w * 0.55, h * 0.45, w * 0.85, h * 0.75], fill=(200, 40, 90))
        d.rectangle([w * 0.08, h * 0.70, w * 0.35, h * 0.88], fill=(30, 160, 60))
        buf = _io.BytesIO(); img.save(buf, format="PNG"); cur_data = buf.getvalue()
    return _comparison_response(orchestrator.conservation.compare(base_data, cur_data))

@app.get("/api/v1/satellite/observations")
def satellite():
    conn = db.connect()
    rows = [dict(r) for r in conn.execute("SELECT * FROM satellite_observations ORDER BY water_body, observation_date")]
    conn.close(); return rows

@app.post("/api/v1/grievances/generate")
def generate_grievance(req: GrievanceRequest):
    conn = db.connect()
    row = conn.execute("SELECT * FROM incidents WHERE id=?", (req.incident_id,)).fetchone()
    if not row: conn.close(); raise HTTPException(404, "Incident not found.")
    inc = dict(row)
    site = conn.execute("SELECT name, name_hi FROM sites WHERE id=?",
                        (inc.get("site_id"),)).fetchone() if inc.get("site_id") else None
    hindi, english = orchestrator.grievance.draft(inc)
    cur = conn.execute("INSERT INTO grievances(incident_id,hindi_draft,english_draft,"
                       "recommended_department,created_at) VALUES (?,?,?,?,?)",
                       (req.incident_id, hindi, english, inc["recommended_department"], db.now()))
    gid = cur.lastrowid
    audit(conn, "citizen", "grievance_generated", "grievance", gid,
          f"incident #{req.incident_id}, draft only - not auto-submitted")
    conn.commit(); conn.close()
    return {"id": gid, "incident_id": req.incident_id,
            "hindi_draft": hindi, "english_draft": english,
            "recommended_department": inc["recommended_department"],
            "sampark_url": grievance_svc.SAMPARK_URL,
            **grievance_svc.complaint_text(inc, site["name"] if site else None,
                                           site["name_hi"] if site else None)}

_sampark_rate = defaultdict(list)

def _sampark_rate_limit(request: Request, mobile: str):
    """Anti-spam: max 5 sends/hour per IP, 3/hour per mobile."""
    ip = request.client.host if request.client else "unknown"
    now = time.time()
    for key, cap in ((f"ip:{ip}", 5), (f"mob:{mobile}", 3)):
        _sampark_rate[key] = [t for t in _sampark_rate[key] if now - t < 3600]
        if len(_sampark_rate[key]) >= cap:
            raise HTTPException(429, "Too many complaint sends; please try again later "
                                     "or call Sampark helpline 181.")
    _sampark_rate[f"ip:{ip}"].append(now)
    _sampark_rate[f"mob:{mobile}"].append(now)

@app.post("/api/v1/grievances/send-to-sampark")
def send_to_sampark(req: SendToSamparkRequest, request: Request):
    """One tap, automated: email the ready complaint (photo + PDF attached)
    to Rajasthan Sampark (rajsampark@rajasthan.gov.in) with citizen consent.
    The Sampark team registers it from email - no instant parivad number.
    Without SMTP configured the complaint is queued honestly, never 'sent'."""
    if not req.incident_id and not req.report_id:
        raise HTTPException(422, "Provide incident_id or report_id.")
    conn = db.connect()
    report = None
    if req.report_id:
        report = conn.execute("SELECT * FROM reports WHERE id=?", (req.report_id,)).fetchone()
        if not report: conn.close(); raise HTTPException(404, "Report not found.")
        incident_id = report["incident_id"]
    else:
        incident_id = req.incident_id
    row = conn.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
    if not row: conn.close(); raise HTTPException(404, "Incident not found.")
    inc = dict(row)
    if report is None:
        report = conn.execute("SELECT * FROM reports WHERE incident_id=? ORDER BY id LIMIT 1",
                              (incident_id,)).fetchone()
    site = conn.execute("SELECT name, name_hi FROM sites WHERE id=?",
                        (inc.get("site_id"),)).fetchone() if inc.get("site_id") else None
    # dedupe: one successful send per incident per mobile
    done = conn.execute("SELECT * FROM sampark_outbox WHERE incident_id=? AND citizen_mobile=? "
                        "AND status='sent' ORDER BY id DESC LIMIT 1",
                        (incident_id, req.citizen_mobile)).fetchone()
    if done:
        conn.close()
        return {"status": "already_sent", "incident_id": incident_id,
                "outbox_id": done["id"], "recipient": done["recipient"],
                "sent_at": done["sent_at"],
                "message": "This complaint was already emailed to Rajasthan Sampark "
                           "from this mobile number. For status, call 181."}
    _sampark_rate_limit(request, req.citizen_mobile)
    photo_path = None
    if report is not None and report["image_path"]:
        p = config.UPLOAD_DIR / Path(report["image_path"]).name
        photo_path = str(p) if p.exists() else None
    if not photo_path and inc.get("image_url"):
        p = config.DEMO_DIR / Path(inc["image_url"]).name
        photo_path = str(p) if p.exists() else None
    hindi, english = grievance_svc.drafts(inc)
    try:
        pdf_bytes = grievance_svc.make_pdf(inc, hindi, english, photo_path)
    except Exception:
        pdf_bytes = None
    settings = sampark_svc.smtp_settings()
    msg = sampark_svc.build_email(
        inc, site["name"] if site else None, site["name_hi"] if site else None,
        req.citizen_name, req.citizen_mobile, req.citizen_email, req.language,
        photo_path=photo_path, pdf_bytes=pdf_bytes, settings=settings)
    body = msg.get_body(preferencelist=("plain",)).get_content()
    # reuse a queued row for the same incident+mobile instead of piling up
    queued = conn.execute("SELECT id FROM sampark_outbox WHERE incident_id=? AND citizen_mobile=? "
                          "AND status!='sent' ORDER BY id DESC LIMIT 1",
                          (incident_id, req.citizen_mobile)).fetchone()
    if queued:
        outbox_id = queued["id"]
        conn.execute("UPDATE sampark_outbox SET report_id=?, citizen_name=?, citizen_email=?, "
                     "language=?, recipient=?, subject=?, body=? WHERE id=?",
                     (req.report_id, req.citizen_name, req.citizen_email, req.language,
                      settings["recipient"], msg["Subject"], body, outbox_id))
    else:
        cur = conn.execute(
            "INSERT INTO sampark_outbox(incident_id,report_id,citizen_name,citizen_mobile,"
            "citizen_email,language,recipient,subject,body,status,created_at) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (incident_id, req.report_id, req.citizen_name, req.citizen_mobile,
             req.citizen_email, req.language, settings["recipient"], msg["Subject"],
             body, "queued_setup_pending", db.now()))
        outbox_id = cur.lastrowid
    conn.commit()
    mailto = sampark_svc.mailto_url(msg)
    if not sampark_svc.smtp_configured(settings):
        audit(conn, "citizen", "sampark_email_queued", "incident", incident_id,
              "complaint queued; SMTP not configured, not sent")
        conn.commit(); conn.close()
        return {"status": "queued_setup_pending", "incident_id": incident_id,
                "outbox_id": outbox_id, "recipient": settings["recipient"],
                "sent_at": None, "mailto_url": mailto,
                "message": "Complaint is ready and saved, but email sending is not "
                           "set up on the server yet, so it has NOT been sent. "
                           "Use the mail link below, WhatsApp, or call 181."}
    try:
        sampark_svc.send_email(msg, settings)
    except Exception as exc:  # honest failure, complaint stays queued
        conn.execute("UPDATE sampark_outbox SET status='send_failed', error=? WHERE id=?",
                     (str(exc)[:300], outbox_id))
        audit(conn, "system", "sampark_email_failed", "incident", incident_id,
              "SMTP send failed; complaint kept in outbox, not sent")
        conn.commit(); conn.close()
        return {"status": "send_failed", "incident_id": incident_id,
                "outbox_id": outbox_id, "recipient": settings["recipient"],
                "sent_at": None, "mailto_url": mailto,
                "message": "Email could not be sent right now. Your complaint is "
                           "saved; please use the mail link below, WhatsApp, or call 181."}
    sent_at = db.now()
    conn.execute("UPDATE sampark_outbox SET status='sent', sent_at=?, error=NULL WHERE id=?",
                 (sent_at, outbox_id))
    audit(conn, "citizen", "sampark_email_sent", "incident", incident_id,
          f"complaint emailed to {settings['recipient']} with consent")
    conn.commit(); conn.close()
    return {"status": "sent", "incident_id": incident_id, "outbox_id": outbox_id,
            "recipient": settings["recipient"], "sent_at": sent_at,
            "message": "Complaint emailed to Rajasthan Sampark. Their team will "
                       "register it from the email; for status, call 181."}

@app.get("/api/v1/grievances/{grievance_id}/pdf")
def grievance_pdf(grievance_id: int):
    conn = db.connect()
    g = conn.execute("SELECT * FROM grievances WHERE id=?", (grievance_id,)).fetchone()
    if not g: conn.close(); raise HTTPException(404, "Grievance not found.")
    inc = dict(conn.execute("SELECT * FROM incidents WHERE id=?", (g["incident_id"],)).fetchone())
    rep = conn.execute("SELECT image_path FROM reports WHERE incident_id=? ORDER BY id LIMIT 1",
                       (g["incident_id"],)).fetchone()
    conn.close()
    img_path = None
    if rep and rep["image_path"]:
        p = config.UPLOAD_DIR / Path(rep["image_path"]).name
        img_path = str(p) if p.exists() else None
    if not img_path and inc.get("image_url"):
        p = config.DEMO_DIR / Path(inc["image_url"]).name
        img_path = str(p) if p.exists() else None
    pdf = grievance_svc.make_pdf(inc, g["hindi_draft"], g["english_draft"], img_path)
    return Response(pdf, media_type="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="dharohar-incident-{inc["id"]}.pdf"'})

@app.patch("/api/v1/incidents/{incident_id}/status")
def update_status(incident_id: int, req: StatusUpdate,
                  x_admin_token: str = Header(default="")):
    if not secrets.compare_digest(x_admin_token, config.ADMIN_TOKEN):
        raise HTTPException(401, "Admin token required.")
    conn = db.connect()
    row = conn.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
    if not row: conn.close(); raise HTTPException(404, "Incident not found.")
    if req.status not in TRANSITIONS.get(row["status"], set()):
        conn.close()
        raise HTTPException(409, f"Invalid transition {row['status']} -> {req.status}. "
                                 f"Allowed: {sorted(TRANSITIONS.get(row['status'], []))}")
    conn.execute("UPDATE incidents SET status=?, updated_at=? WHERE id=?",
                 (req.status, db.now(), incident_id))
    conn.execute("INSERT INTO status_history(incident_id,from_status,to_status,note,actor,created_at)"
                 " VALUES (?,?,?,?,?,?)", (incident_id, row["status"], req.status, req.note[:500], "admin", db.now()))
    audit(conn, "admin", "status_changed", "incident", incident_id,
          f"{row['status']}->{req.status}: {req.note[:200]}")
    conn.commit()
    out = incident_dict(conn.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone())
    conn.close(); return out

@app.post("/api/v1/incidents/{incident_id}/resolution")
async def resolution(incident_id: int, image: UploadFile = File(...)):
    data, _ = await read_image(image)
    conn = db.connect()
    row = conn.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
    if not row: conn.close(); raise HTTPException(404, "Incident not found.")
    rep = conn.execute("SELECT image_path FROM reports WHERE incident_id=? ORDER BY id LIMIT 1",
                       (incident_id,)).fetchone()
    conn.close()
    original = None
    if rep and rep["image_path"]:
        p = config.UPLOAD_DIR / Path(rep["image_path"]).name
        if p.exists(): original = p.read_bytes()
    if original is None and row["image_url"]:
        p = config.DEMO_DIR / Path(row["image_url"]).name
        if p.exists(): original = p.read_bytes()
    if original is None:
        raise HTTPException(422, "No original evidence image available for comparison.")
    save_upload(data, ALLOWED[image.content_type])
    result, verdict = orchestrator.resolution.run(original, data)
    return _comparison_response(result) | verdict

@app.get("/api/v1/governance/register")
def governance_register(limit: int = 100):
    """Public transparency register: real incidents + append-only audit trail.
    Seeded demo rows stay labelled source_type=seeded_demo. No reporter PII exists
    in the schema (guest reporting), so nothing personal is exposed."""
    conn = db.connect()
    rows = []
    for r in conn.execute(
            "SELECT i.*, s.name AS site_name FROM incidents i LEFT JOIN sites s ON s.id=i.site_id "
            "ORDER BY i.created_at DESC, i.id DESC LIMIT ?", (max(1, min(limit, 500)),)):
        d = incident_dict(r)
        d["site_name"] = r["site_name"]
        d["source_label"] = "seeded_demo" if r["source_type"] == "seeded_demo" else "live"
        rows.append(d)
    events = [dict(r) for r in conn.execute(
        "SELECT id,actor,action,resource_type,resource_id,detail,created_at "
        "FROM audit_logs ORDER BY id DESC LIMIT 100")]
    counts = {
        "total_incidents": conn.execute("SELECT COUNT(*) c FROM incidents").fetchone()["c"],
        "live": conn.execute("SELECT COUNT(*) c FROM incidents WHERE source_type!='seeded_demo'").fetchone()["c"],
        "seeded_demo": conn.execute("SELECT COUNT(*) c FROM incidents WHERE source_type='seeded_demo'").fetchone()["c"],
        "audit_events": conn.execute("SELECT COUNT(*) c FROM audit_logs").fetchone()["c"],
    }
    conn.close()
    return {"register": rows, "audit_events": events, "counts": counts,
            "notice": "Seeded demo records are labelled and are not verified observations. "
                      "Audit trail records actions taken in this system from 2026-12-12 onward; "
                      "earlier seeded records have no audit events (no backfill)."}

@app.get("/api/v1/incidents.geojson")
def incidents_geojson(category: str = "", status: str = "", priority: str = ""):
    q, args = ("SELECT i.*, s.name AS site_name FROM incidents i "
               "LEFT JOIN sites s ON s.id=i.site_id WHERE 1=1"), []
    if category: q += " AND i.category=?"; args.append(category)
    if status: q += " AND i.status=?"; args.append(status)
    if priority: q += " AND i.priority_label=?"; args.append(priority)
    conn = db.connect()
    features = []
    for r in conn.execute(q + " ORDER BY i.priority_score DESC", args):
        if r["lat"] is None or r["lng"] is None:
            continue
        features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [r["lng"], r["lat"]]},
            "properties": {
                "id": r["id"], "title": r["title"], "category": r["category"],
                "status": r["status"], "priority_score": r["priority_score"],
                "priority_label": r["priority_label"], "report_count": r["report_count"],
                "site_name": r["site_name"], "source_type": r["source_type"],
                "created_at": r["created_at"],
                "recommended_department": r["recommended_department"],
            }})
    conn.close()
    return JSONResponse({"type": "FeatureCollection", "features": features},
                        media_type="application/geo+json",
                        headers={"Content-Disposition": 'attachment; filename="dharohar-incidents.geojson"'})

@app.get("/api/v1/dashboard/summary")
def dashboard():
    conn = db.connect()
    total_reports = conn.execute("SELECT COUNT(*) c FROM reports").fetchone()["c"]
    total_incidents = conn.execute("SELECT COUNT(*) c FROM incidents").fetchone()["c"]
    high = conn.execute("SELECT COUNT(*) c FROM incidents WHERE priority_label='high'").fetchone()["c"]
    by_cat = {r["category"]: r["c"] for r in conn.execute(
        "SELECT category, COUNT(*) c FROM incidents GROUP BY category")}
    by_status = {r["status"]: r["c"] for r in conn.execute(
        "SELECT status, COUNT(*) c FROM incidents GROUP BY status")}
    conn.close()
    return {"total_reports": total_reports, "total_incidents": total_incidents,
            "high_priority": high, "by_category": by_cat, "by_status": by_status,
            "demo_data_notice": "Seeded demonstration incidents (source_type=seeded_demo) and synthetic "
                                "satellite values are included for the hackathon demo and are not "
                                "verified conservation observations."}

@app.get("/media/{filename}")
def media(filename: str):
    safe = Path(filename).name  # strip any traversal
    if safe != filename or ".." in filename:
        raise HTTPException(400, "Invalid media name.")
    for folder in (config.UPLOAD_DIR, config.DEMO_DIR):
        p = folder / safe
        if p.exists() and p.is_file():
            return FileResponse(p)
    raise HTTPException(404, "Media not found.")

# Serve frontend static files last (single uvicorn serves whole app)
for _candidate in [config.API_DIR.parent / "web" / "public",
                   config.REPO_DIR / "web" / "public",
                   config.API_DIR.parent / "web"]:
    if _candidate.exists() and (_candidate / "index.html").exists():
        app.mount("/", StaticFiles(directory=str(_candidate), html=True), name="web")
        break
