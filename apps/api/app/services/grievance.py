"""Bilingual grievance drafts + PDF evidence package.
Never claims automatic government submission; citizen submits via Sampark."""
import io, os
from pathlib import Path

SAMPARK_URL = "https://sampark.rajasthan.gov.in/"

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
          f"conservation/cleaning action, and update the status. Evidence photographs are attached in "
          f"the PDF package. This draft was prepared with AI assistance and reviewed by the citizen "
          f"before submission through the Rajasthan Sampark portal.\n\nYours faithfully,\n"
          f"A concerned citizen of Udaipur\nDate: {incident['created_at'][:10]}")
    hi = (f"सेवा में,\n{incident['recommended_department']}\n\n"
          f"विषय: उदयपुर में दर्ज समस्या पर कार्यवाही हेतु निवेदन (धरोहर AI घटना #{incident['id']})\n\n"
          f"महोदय/महोदया,\n\nधरोहर AI के माध्यम से दर्ज नागरिक सूचना में उदयपुर, राजस्थान में अक्षांश "
          f"{incident['lat']:.5f}, देशांतर {incident['lng']:.5f} पर समस्या दर्ज की गई है। "
          f"विवरण: {incident.get('description_hi') or 'संलग्न साक्ष्य तस्वीर देखें।'} "
          f"घटना की प्राथमिकता {incident['priority_score']:.0f}/100 ({incident['priority_label']}) है। "
          f"इस घटना के समर्थन में {incident['report_count']} नागरिक सूचना(एँ) दर्ज हैं।\n\n"
          f"आपसे निवेदन है कि स्थान का निरीक्षण कर उचित संरक्षण/सफाई कार्यवाही करें तथा स्थिति अद्यतन करें। "
          f"साक्ष्य तस्वीरें PDF पैकेज में संलग्न हैं। यह प्रारूप AI सहायता से तैयार किया गया है और नागरिक द्वारा "
          f"राजस्थान संपर्क पोर्टल पर जमा करने से पहले समीक्षा की गई है।\n\nभवदीय,\nउदयपुर का एक जागरूक नागरिक\n"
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
    story.append(Paragraph("Submit manually at Rajasthan Sampark: " + SAMPARK_URL +
                           ". Dharohar AI does not submit grievances automatically. "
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
