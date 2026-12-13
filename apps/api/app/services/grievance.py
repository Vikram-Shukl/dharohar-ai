"""Bilingual grievance drafts + PDF evidence package.
Filing channels (honest speed labels): WhatsApp fastest, 181 talk-now,
automated email, we send it for you (see sampark_email.py). No instant parivad number."""
import io, os
from pathlib import Path

SAMPARK_URL = "https://sampark.rajasthan.gov.in/"
# Official Rajasthan Sampark WhatsApp number, as published on sampark.rajasthan.gov.in
SAMPARK_WHATSAPP = "919461067924"
SAMPARK_HELPLINE = "181"

def complaint_text(incident: dict, site_name: str | None = None,
                   site_name_hi: str | None = None) -> dict:
    """Short ready-to-send complaint (EN+HI, <900 chars) for one-tap filing:
    WhatsApp to Sampark, reading out on 181, or pasting into the portal.
    The citizen taps send themselves; nothing is auto-submitted."""
    from urllib.parse import quote
    cat = incident["category"].replace("_", " ")
    lat, lng = incident["lat"], incident["lng"]
    maps = f"https://www.google.com/maps?q={lat:.5f},{lng:.5f}"
    date = (incident.get("created_at") or "")[:10]
    place_en = f"{site_name}, Udaipur" if site_name else "Udaipur"
    place_hi = f"{site_name_hi or site_name}, उदयपुर" if (site_name_hi or site_name) else "उदयपुर"
    desc_en = (incident.get("description_en") or "").strip()
    desc_hi = (incident.get("description_hi") or "").strip()
    if len(desc_en) > 280: desc_en = desc_en[:277] + "..."
    if len(desc_hi) > 280: desc_hi = desc_hi[:277] + "..."
    en = (f"Complaint (Rajasthan Sampark): {cat} at {place_en}.\n"
          f"Location: {lat:.5f}, {lng:.5f} {maps}\n"
          f"Priority: {incident['priority_score']:.0f}/100 ({incident['priority_label']}), "
          f"{incident['report_count']} citizen report(s). Date: {date}.\n"
          + (f"Observation: {desc_en}\n" if desc_en else "")
          + f"Department: {incident['recommended_department']}. "
          f"Please inspect and take action. (DHAROHAR AI incident #{incident['id']}; photo attached separately.)")
    hi = (f"शिकायत (राजस्थान संपर्क): {place_hi} में समस्या दर्ज है।\n"
          f"स्थान: {lat:.5f}, {lng:.5f} {maps}\n"
          f"प्राथमिकता: {incident['priority_score']:.0f}/100 ({incident['priority_label']}), "
          f"{incident['report_count']} नागरिक रिपोर्ट। दिनांक: {date}।\n"
          + (f"विवरण: {desc_hi}\n" if desc_hi else "")
          + f"विभाग: {incident['recommended_department']}। "
          f"कृपया निरीक्षण कर कार्यवाही करें। (धरोहर AI घटना #{incident['id']}; फ़ोटो अलग से संलग्न है।)")
    return {"complaint_text_en": en, "complaint_text_hi": hi,
            "whatsapp_url_en": f"https://wa.me/{SAMPARK_WHATSAPP}?text={quote(en)}",
            "whatsapp_url_hi": f"https://wa.me/{SAMPARK_WHATSAPP}?text={quote(hi)}",
            "sampark_whatsapp": SAMPARK_WHATSAPP, "sampark_helpline": SAMPARK_HELPLINE}

def drafts(incident: dict):
    cat = incident["category"].replace("_", " ")
    en = (f"To,\n{incident['recommended_department']}\n\n"
          f"Subject: Request for action - {cat} reported in Udaipur (Dharohar AI incident #{incident['id']})\n\n"
          f"Respected Sir/Madam,\n\nA citizen report recorded through Dharohar AI documents {cat} "
          f"at latitude {incident['lat']:.5f}, longitude {incident['lng']:.5f} in Udaipur, Rajasthan. "
          f"Observation: {incident.get('description_en') or 'See attached evidence photograph.'} "
          f"The incident priority score is {incident['priority_score']:.0f}/100 "
          f"({incident['priority_label']}), based on visible severity, environmental impact, heritage "
          f"significance, public exposure and recurrence. {incident['report_count']} citizen report(s) "
          f"support this incident.\n\nYou are requested to inspect the location, take appropriate "
          f"conservation/cleaning action, and update the status. An evidence photograph was recorded with this report. This complaint was prepared with AI "
          f"assistance and reviewed by the citizen before sending to Rajasthan Sampark.\n\nYours faithfully,\n"
          f"A concerned citizen of Udaipur\nDate: {incident['created_at'][:10]}")
    hi = (f"सेवा में,\n{incident['recommended_department']}\n\n"
          f"विषय: उदयपुर में दर्ज समस्या पर कार्यवाही हेतु निवेदन (धरोहर AI घटना #{incident['id']})\n\n"
          f"महोदय/महोदया,\n\nधरोहर AI के माध्यम से दर्ज नागरिक सूचना में उदयपुर, राजस्थान में अक्षांश "
          f"{incident['lat']:.5f}, देशांतर {incident['lng']:.5f} पर समस्या दर्ज की गई है। "
          f"विवरण: {incident.get('description_hi') or 'संलग्न साक्ष्य तस्वीर देखें।'} "
          f"घटना की प्राथमिकता {incident['priority_score']:.0f}/100 ({incident['priority_label']}) है। "
          f"इस घटना के समर्थन में {incident['report_count']} नागरिक सूचना(एँ) दर्ज हैं।\n\n"
          f"आपसे निवेदन है कि स्थान का निरीक्षण कर उचित संरक्षण/सफाई कार्यवाही करें तथा स्थिति अद्यतन करें। "
          f"इस रिपोर्ट के साथ साक्ष्य तस्वीर दर्ज है। यह शिकायत AI सहायता से तैयार की गई है और नागरिक द्वारा "
          f"राजस्थान संपर्क को भेजने से पहले समीक्षा की गई है।\n\nभवदीय,\nउदयपुर का एक जागरूक नागरिक\n"
          f"दिनांक: {incident['created_at'][:10]}")
    return hi, en

def _font():
    for p in ["/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
              "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"]:
        if Path(p).exists():
            return p
    return None

def make_pdf(incident: dict, hindi: str, english: str, image_path: str | None) -> bytes:
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import mm
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage
        from reportlab.lib.styles import ParagraphStyle
        from xml.sax.saxutils import escape
    except Exception:
        return _minimal_pdf(incident, english)
    font_name, font_path = "Helvetica", _font()
    if font_path:
        try:
            pdfmetrics.registerFont(TTFont("NotoDevanagari", font_path))
            font_name = "NotoDevanagari"
        except Exception:
            pass
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, topMargin=16*mm, bottomMargin=16*mm,
                            leftMargin=18*mm, rightMargin=18*mm,
                            title=f"Dharohar AI evidence - incident {incident['id']}")
    title = ParagraphStyle("t", fontName=font_name, fontSize=16, leading=20)
    body = ParagraphStyle("b", fontName=font_name, fontSize=10.5, leading=15)
    story = [Paragraph("DHAROHAR AI - Evidence &amp; Grievance Package", title), Spacer(1, 4*mm),
             Paragraph(f"Incident #{incident['id']} | {escape(incident['category'])} | "
                       f"Priority {incident['priority_score']:.0f}/100 ({escape(incident['priority_label'])}) | "
                       f"Status {escape(incident['status'])} | Source: {escape(incident['source_type'])}", body),
             Spacer(1, 3*mm)]
    if image_path and Path(image_path).exists():
        try:
            story += [RLImage(image_path, width=150*mm, height=112*mm), Spacer(1, 4*mm)]
        except Exception:
            pass
    for heading, text in [("English grievance draft", english), ("हिंदी शिकायत प्रारूप", hindi)]:
        story.append(Paragraph(escape(heading), title)); story.append(Spacer(1, 2*mm))
        for para in text.split("\n"):
            story.append(Paragraph(escape(para) if para.strip() else "&nbsp;", body))
        story.append(Spacer(1, 5*mm))
    story.append(Paragraph("Record copy. File from the app, fastest first: WhatsApp to Rajasthan Sampark "
                           "(94610 67924, from your number), call 181, or automated email to "
                           "rajsampark@rajasthan.gov.in (Sampark team registers it from email, so it can take some time, "
                           "no instant parivad number). Portal: " + SAMPARK_URL + ". "
                           "Hindi rendering uses Noto Sans Devanagari when available; complex-script "
                           "shaping in ReportLab is basic, verify before submission.", body))
    doc.build(story)
    return buf.getvalue()

def _minimal_pdf(incident, english) -> bytes:
    text = f"Dharohar AI incident {incident['id']}\\n" + english.replace("(", "").replace(")", "")[:1500]
    stream = f"BT /F1 11 Tf 50 800 Td ({text.replace(chr(10), ') Tj T* (')}) Tj ET"
    objs = ["<< /Type /Catalog /Pages 2 0 R >>", "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
            f"<< /Length {len(stream)} >>\nstream\n{stream}\nendstream",
            "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    out, offsets = "%PDF-1.4\n", []
    for i, o in enumerate(objs, 1):
        offsets.append(len(out)); out += f"{i} 0 obj\n{o}\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n" + "".join(f"{o:010d} 00000 n \n" for o in offsets)
    out += f"trailer << /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF"
    return out.encode("latin-1", "replace")
