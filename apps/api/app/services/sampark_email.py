"""Automated complaint filing to Rajasthan Sampark by email.

Verified channel: rajsampark@rajasthan.gov.in is listed on the DOIT&C
Rajasthan contact page as the Rajasthan Sampark grievance email. With the
citizen's explicit consent, DHAROHAR emails the ready complaint (photo +
PDF attached) to that address. The Sampark team then registers the
complaint from the email, so there is no instant parivad number and it may
take longer than the portal. We never claim otherwise.

If SMTP is not configured the complaint is stored in the sampark_outbox
table with status queued_setup_pending and a prefilled mailto link is
returned. It is never reported as sent when it was not.
"""
import mimetypes, os, smtplib
from email.message import EmailMessage
from pathlib import Path
from urllib.parse import quote

from . import grievance as grievance_svc

DEFAULT_SAMPARK_EMAIL = "rajsampark@rajasthan.gov.in"


def smtp_settings() -> dict:
    return {
        "host": os.getenv("SMTP_HOST", "smtp.gmail.com").strip() or "smtp.gmail.com",
        "port": int(os.getenv("SMTP_PORT", "587") or "587"),
        "user": os.getenv("SMTP_USER", "").strip(),
        "password": os.getenv("SMTP_PASS", "").strip(),
        "from_addr": os.getenv("SMTP_FROM", "").strip(),
        "recipient": os.getenv("SAMPARK_EMAIL", DEFAULT_SAMPARK_EMAIL).strip()
                     or DEFAULT_SAMPARK_EMAIL,
    }


def smtp_configured(settings: dict | None = None) -> bool:
    s = settings or smtp_settings()
    return bool(s["user"] and s["password"])


def build_email(incident: dict, site_name: str | None, site_name_hi: str | None,
                citizen_name: str, citizen_mobile: str,
                citizen_email: str | None, language: str,
                photo_path: str | None = None,
                pdf_bytes: bytes | None = None,
                settings: dict | None = None) -> EmailMessage:
    s = settings or smtp_settings()
    cat = incident["category"].replace("_", " ")
    place = f"{site_name}, Udaipur" if site_name else "Udaipur"
    texts = grievance_svc.complaint_text(incident, site_name, site_name_hi)
    hindi, english = grievance_svc.drafts(incident)
    maps = f"https://www.google.com/maps?q={incident['lat']:.5f},{incident['lng']:.5f}"
    body = (
        "Respected Sir/Madam,\n\n"
        "A citizen complaint is being filed with Rajasthan Sampark through "
        "DHAROHAR AI (Udaipur lake & heritage conservation reporting), with "
        "the citizen's consent. Please register this grievance and share the "
        "parivad number with the citizen on the mobile number below.\n\n"
        f"Citizen name: {citizen_name}\n"
        f"Citizen mobile: {citizen_mobile}\n"
        + (f"Citizen email: {citizen_email}\n" if citizen_email else "")
        + f"Issue: {cat} at {place}\n"
        f"Location: {incident['lat']:.5f}, {incident['lng']:.5f} ({maps})\n"
        f"Priority: {incident['priority_score']:.0f}/100 ({incident['priority_label']}), "
        f"{incident['report_count']} citizen report(s)\n"
        f"Recommended department: {incident['recommended_department']}\n"
        f"DHAROHAR AI incident: #{incident['id']}\n\n"
        "--- Complaint (English) ---\n" + texts["complaint_text_en"] + "\n\n"
        + english + "\n\n"
        "--- शिकायत (हिंदी) ---\n" + texts["complaint_text_hi"] + "\n\n"
        + hindi + "\n\n"
        "Evidence photograph and a PDF evidence package are attached when available.\n"
        "Filed automatically by DHAROHAR AI on the citizen's behalf, with consent."
    )
    msg = EmailMessage()
    msg["Subject"] = (f"Complaint: {cat} at {place} "
                      f"(DHAROHAR AI incident #{incident['id']})")
    msg["From"] = s["from_addr"] or s["user"] or "dharohar-ai@localhost"
    msg["To"] = s["recipient"]
    if citizen_email:
        msg["Cc"] = citizen_email
        msg["Reply-To"] = citizen_email
    msg.set_content(body)
    if photo_path and Path(photo_path).exists():
        data = Path(photo_path).read_bytes()
        mime = mimetypes.guess_type(photo_path)[0] or "image/jpeg"
        maintype, subtype = mime.split("/", 1)
        msg.add_attachment(data, maintype=maintype, subtype=subtype,
                           filename=f"dharohar-incident-{incident['id']}-photo"
                                    f"{Path(photo_path).suffix or '.jpg'}")
    if pdf_bytes:
        msg.add_attachment(pdf_bytes, maintype="application", subtype="pdf",
                           filename=f"dharohar-incident-{incident['id']}.pdf")
    return msg


def mailto_url(msg: EmailMessage) -> str:
    """Prefilled mailto fallback (text only; attachments cannot ride mailto)."""
    body = msg.get_body(preferencelist=("plain",)).get_content()
    if len(body) > 1800:
        body = body[:1800] + "\n[Full complaint with photo/PDF is in the DHAROHAR app.]"
    return (f"mailto:{msg['To']}?subject={quote(msg['Subject'])}"
            f"&body={quote(body)}")


def send_email(msg: EmailMessage, settings: dict | None = None) -> None:
    s = settings or smtp_settings()
    with smtplib.SMTP(s["host"], s["port"], timeout=25) as server:
        server.ehlo()
        if server.has_extn("starttls"):  # 587 submission (Gmail): TLS before login
            server.starttls()
            server.ehlo()
        if s["user"]:
            server.login(s["user"], s["password"])
        server.send_message(msg)
