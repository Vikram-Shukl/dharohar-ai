"""Automated Sampark email filing: mock SMTP only, never a real send."""
import io
from conftest import scene_bytes


def _incident(client, lat=24.5793, lng=73.6837):
    r = client.post("/api/v1/reports",
                    files={"image": ("ghat.png", io.BytesIO(scene_bytes()), "image/png")},
                    data={"description": "Plastic near ghat steps", "lat": lat, "lng": lng,
                          "language": "hi"})
    assert r.status_code == 200, r.text
    return r.json()["incident_id"], r.json()["report_id"]


def _payload(incident_id, mobile="9876543210", **kw):
    p = {"incident_id": incident_id, "citizen_name": "Test Citizen",
         "citizen_mobile": mobile, "consent": True, "language": "hi"}
    p.update(kw)
    return p


def test_queued_when_smtp_not_configured(client, monkeypatch):
    monkeypatch.delenv("SMTP_USER", raising=False)
    monkeypatch.delenv("SMTP_PASS", raising=False)
    inc_id, _ = _incident(client, 24.5801, 73.6841)
    r = client.post("/api/v1/grievances/send-to-sampark", json=_payload(inc_id, "9876500001"))
    assert r.status_code == 200, r.text
    d = r.json()
    assert d["status"] == "queued_setup_pending"
    assert d["sent_at"] is None
    assert d["recipient"] == "rajsampark@rajasthan.gov.in"
    assert d["mailto_url"].startswith("mailto:rajsampark@rajasthan.gov.in?subject=")
    assert "NOT been sent" in d["message"]


def test_sent_with_mock_smtp_and_attachments(client, monkeypatch):
    sent = {}

    class FakeSMTP:
        def __init__(self, host, port, timeout=None):
            sent["host"], sent["port"] = host, port
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def ehlo(self): pass
        def has_extn(self, name): return name == "starttls"
        def starttls(self): sent["tls"] = True
        def login(self, user, password): sent["login"] = user
        def send_message(self, msg): sent["msg"] = msg

    monkeypatch.setenv("SMTP_USER", "sender@example.com")
    monkeypatch.setenv("SMTP_PASS", "app-password")
    monkeypatch.setattr("app.services.sampark_email.smtplib.SMTP", FakeSMTP)
    inc_id, rep_id = _incident(client, 24.5811, 73.6851)
    r = client.post("/api/v1/grievances/send-to-sampark",
                    json=_payload(inc_id, "9876500002", report_id=rep_id,
                                  citizen_email="citizen@example.com"))
    assert r.status_code == 200, r.text
    d = r.json()
    assert d["status"] == "sent" and d["sent_at"]
    msg = sent["msg"]
    assert sent["tls"] is True and sent["login"] == "sender@example.com"
    assert msg["To"] == "rajsampark@rajasthan.gov.in"
    assert msg["Cc"] == "citizen@example.com"
    assert f"incident #{inc_id}" in msg["Subject"]
    body = msg.get_body(preferencelist=("plain",)).get_content()
    assert "Test Citizen" in body and "9876500002" in body
    assert "google.com/maps" in body
    assert "शिकायत" in body  # Hindi complaint included
    attachments = list(msg.iter_attachments())
    types = {a.get_content_type() for a in attachments}
    assert "application/pdf" in types
    assert any(t.startswith("image/") for t in types)
    # dedupe: same incident + mobile never sends twice
    r2 = client.post("/api/v1/grievances/send-to-sampark", json=_payload(inc_id, "9876500002"))
    assert r2.json()["status"] == "already_sent"
    # governance audit trail shows the send (no PII in detail)
    reg = client.get("/api/v1/governance/register").json()
    events = [e for e in reg["audit_events"] if e["action"] == "sampark_email_sent"]
    assert events and "9876500002" not in events[0]["detail"]


def test_validation_consent_mobile_email(client, monkeypatch):
    monkeypatch.delenv("SMTP_USER", raising=False)
    monkeypatch.delenv("SMTP_PASS", raising=False)
    inc_id, _ = _incident(client, 24.5821, 73.6861)
    r = client.post("/api/v1/grievances/send-to-sampark",
                    json=_payload(inc_id, "9876500003", consent=False))
    assert r.status_code == 422
    r = client.post("/api/v1/grievances/send-to-sampark",
                    json=_payload(inc_id, "12345"))
    assert r.status_code == 422
    r = client.post("/api/v1/grievances/send-to-sampark",
                    json=_payload(inc_id, "9876500003", citizen_email="not-an-email"))
    assert r.status_code == 422
    r = client.post("/api/v1/grievances/send-to-sampark",
                    json={"citizen_name": "Test Citizen", "citizen_mobile": "9876500003",
                          "consent": True})
    assert r.status_code == 422
    # +91 prefix normalises
    r = client.post("/api/v1/grievances/send-to-sampark",
                    json=_payload(inc_id, "+91 98765 00004"))
    assert r.status_code == 200
