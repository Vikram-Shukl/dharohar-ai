# DHAROHAR AI — Submission Package (deadline 17 Dec 2026, 11:59 PM)

Prepared 12 Dec 2026. Three deliverables: GitHub repo, short demo video, pitch deck.
Status updated 12 Dec 2026: UI v6 (Kole Jain Figma file via official Figma MCP +
resources collections, Geist/DM Sans); backend tests 30/30; live Gemini VERIFIED
(photo + Hindi text, confidence in UI); satellite data labelled synthetic/demo.
Pitch deck BUILT: docs/pitch-deck/DHAROHAR-AI-pitch-deck.pptx + .pdf (8 slides,
speaker notes, builder script build_deck.py). GitHub push DONE 12 Dec 2026:
https://github.com/Vikram-Shukl/dharohar-ai (public, main branch); repo URL + QR
added to slide 8 and speaker note updated, deck rebuilt and verified.
Demo video made 12 Dec 2026 (62 s, 1080p landscape, kept local, to be added later;
real app screenshots, English AI voiceover, burned captions; demo labels visible).
Pending user decision: keep AI voice or re-record with his own voice.
Live app deployed 12 Dec 2026 on Render (free plan, no card):
https://dharohar-ai.onrender.com — verified loading logged-out the same night,
all sections render. GEMINI_API_KEY set by vikram in Render Environment 13 Dec;
live analysis verified on the deployed app (garbage_dumping, confidence 0.85,
3.5 s). Keep-alive ping every 5 min prevents free-plan sleep.

## 1. Pitch deck — 8 slides, exact content

Style: match UI v5 — warm gray background, white rounded cards, coral accent,
one idea per slide, real Udaipur photos (credits on slide 8). No stock/AI imagery.

1. **Title** — DHAROHAR AI. "Every smartphone becomes a conservation sensor."
   Space-to-Street Conservation Intelligence for Udaipur. Vikram Kumar Shukla, solo.
   Local Impact track, Build with Gemini Mini Hackathon, CCD Udaipur.
2. **Problem** — Pichola/Fateh Sagar photo. Plastic, sewage suspicion, graffiti,
   surface damage. Complaint systems register isolated reports: duplicates pile up,
   no change-over-time, Hindi speakers locked out, nobody proves a fix happened.
3. **Citizen flow (60 seconds)** — QR at ghat → photo → Hindi/English voice → pin →
   Gemini structured analysis with stated limitations → submit. No app install.
   Screenshot: report flow + analysis result with source label visible.
4. **What a form cannot do** — Duplicate consolidation (50 m + 24 h + category +
   perceptual hash, evidence preserved, uncertain = human review). Explainable
   priority 35/25/20/10/10; evidence quality scored separately.
5. **Heritage Memory** — Baseline vs today: alignment, SSIM, change highlight.
   Poor alignment returns "inconclusive" instead of crying damage. Before/after pair.
6. **Space to street** — Sentinel-2 NDWI pipeline (Earth Engine script in repo)
   flags lake change; citizens verify on ground. Honest label: demo satellite
   values until EE access; no fabricated measurements anywhere in the product.
7. **Governance + proof of fix** — Filing, citizen chooses speed vs effort:
   WhatsApp share to Rajasthan Sampark (94610 67924) fastest, 181 call to talk
   now, or automated email (photo + PDF, we send it for you, Sampark team registers it from email so it can take some time, no instant
   parivad number). Honest speed labels on every channel.
   Admin dashboard, lifecycle, resolution verification: AI recommends, human closes.
8. **Status, honesty, ask** — Built and tested (30/30), live Gemini verified,
   offline heuristic fallback labelled when Gemini unreachable, every seeded
   record labelled. Roadmap: EE run, QR stations at ghats, official Nagar Nigam / Sampark API integration (instant + automatic filing), municipal pilot.
   Photo credits. Repo link + QR: github.com/Vikram-Shukl/dharohar-ai.

Speaker notes per slide: reuse DEMO_PLAN.md timings (5-min pitch, 20 Dec).

## 2. Demo video — made 12 Dec 2026, kept local, add later

Built: 62 s, 1080p landscape, real app screenshots, English AI voiceover, burned
captions, demo labels visible. Pending user decision: keep AI voice or re-record
with his own voice. Original 2-minute plan kept below for a possible re-record.

| Time | Screen | Voiceover |
|---|---|---|
| 0:00–0:15 | Hero + dashboard preview | "Udaipur's lakes get complaints. Nobody tracks change. DHAROHAR AI turns every smartphone into a conservation sensor." |
| 0:15–0:45 | QR report: photo, Hindi voice, pin, analysis result | "A citizen scans, photographs, speaks in Hindi. Gemini returns structured observations — with its limitations stated, not hidden." |
| 0:45–1:05 | Same incident again → duplicate merge + priority breakdown | "Duplicates consolidate instead of piling up. Priority is explainable — every factor visible, evidence quality scored separately." |
| 1:05–1:25 | Heritage Memory before/after + inconclusive pair | "Heritage Memory compares today with the baseline. When photos don't align, it says inconclusive — it never invents damage." |
| 1:25–1:40 | Satellite panel (demo label visible) + three-channel filing | "Satellite NDWI flags lake change; citizens verify on the street. The complaint is ready in Hindi and English. WhatsApp is fastest, 181 is talk-now, automated email, we send it for you." |
| 1:40–2:00 | Admin dashboard, resolution before/after, closing hero | "AI recommends, a human closes. DHAROHAR AI — space to street, built for Udaipur." |

Fallback if live Gemini not ready at recording: keep the offline-heuristic label
visible and say the degradation line from DEMO_PLAN.md. Never hide the label.

## 3. Checklist to deadline (owner in brackets)

- 12 Dec: Gemini key via secure entry → live analysis + voice verified, docs updated [vikram: key only]
- 13 Dec: GitHub repo created + pushed — DONE 12 Dec: https://github.com/Vikram-Shukl/dharohar-ai (public, main)
- 14 Dec: Deck built from section 1, screenshots from live app [agent] — DONE early 12 Dec, repo QR added slide 8
- Demo video: made 12 Dec, kept local for now [vikram: add later, keep AI voice or record own]
- Live app: https://dharohar-ai.onrender.com deployed 12 Dec; Gemini key set + live analysis verified 13 Dec; 5-min keep-alive ping active
- 16 Dec: Full rehearsal x3 timed, OSM tiles checked in real Chrome, fresh-seed run [both]
- 17 Dec: Submit before evening, not 11:59 PM. Verify links open logged-out [both]
- 20 Dec: Top-10 pitch — DEMO_PLAN.md script, hotspot + backup recording ready [vikram]

## Honesty rules (unchanged)
Seeded/demo records labelled; satellite values demo until EE run; no accuracy
claims beyond QA_REPORT measurements; email filing never promised an instant parivad number.
