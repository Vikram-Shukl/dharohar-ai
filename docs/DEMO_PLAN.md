# Demo Plan — 5-minute pitch (20 Dec 2026)

Setup before slot: app running locally (Docker), seeded demo data loaded, test photo + Hindi voice clip on phone, QR code printed/on slide, phone with WhatsApp ready (do not actually send during demo; do not submit the email form either), backup screen recording on laptop, phone hotspot ready. State the labelling rule in the first minute: "Seeded demo records are labelled; satellite values shown are demonstration data until Earth Engine access is granted — the NDWI pipeline code is in the repo."

| Time | Segment | Show | Say |
|---|---|---|---|
| 0:00–0:40 | Problem | Slide: Pichola/Fateh Sagar, fragmented complaints | Complaint apps answer "where". Nobody tracks change, duplicates, or whether it got fixed. |
| 0:40–1:30 | Live citizen report | Scan QR → photo → Hindi voice → pin → analysis → review → submit | 60-second, no-install, Hindi-first reporting. Point at `analysis_source` label — Gemini live if key set, honest heuristic label if not. |
| 1:30–2:10 | Consolidation + priority | Submit same incident again → duplicate candidate → evidence preserved → priority breakdown | 50 m + 24 h + category + image hash; proximity alone never merges; priority factors shown, evidence quality separate. |
| 2:10–3:00 | Heritage Memory | Baseline vs current, alignment, SSIM, diff highlight, slider; then an incompatible pair → inconclusive | Repeat photography; poor alignment refuses to call it damage. |
| 3:00–3:40 | Satellite | Two dated lake observations, water-mask panel, area change; show EE script briefly | NDWI pipeline ready; today's numbers are labelled demo data — no fake measurements. Space-to-street: satellite flags, citizens verify. |
| 3:40–4:30 | Governance | Prepared complaint → three filing channels with speed labels (WhatsApp fastest / 181 talk-now / automated email, we send it for you) → open email form, stop before sending → admin dashboard verify/status | Citizen chooses speed vs effort. WhatsApp registers instantly from their number; automated email, we send it for you; Sampark team registers it from email, so it can take some time, no instant parivad number — we say so. Roadmap: official Nigam/Sampark API for instant + automatic. Do not actually send. |
| 4:30–5:00 | Resolution + vision | Before/after resolution pair → human-approved closure | AI recommends, human closes. Vision: every ghat/lake with a QR station; authorities get change-over-time, not complaint piles. |

## Fallbacks
- **Wifi dead:** everything runs locally (SQLite + heuristic). Say so — it is a feature: offline-capable field tool. Map tiles may be blank; incident list/pins still work from cached/seeded data; switch to list view.
- **Gemini key/quota fails:** heuristic mode engages with visible label; pivot line: "This is the designed degradation path — structured output, human review flag, no fabricated confidence."
- **Camera/mic denied on stage:** use pre-loaded test photo/audio from the demo dataset.
- **App crash:** play backup recording, narrate over it, show repo + traceability matrix. Do not debug live.
- **Judge asks for accuracy:** give measured numbers from QA_REPORT only; if eval not run, say target vs measured honestly.

## Pre-demo checklist
Fresh DB seed · report flow rehearsed ×3 timed · duplicate pair ready · comparison pair ready · share sheet opens with photo attached · email form opens (do not send in demo) · QR scans from judge distance · charger + hotspot · notifications off · browser zoom set · backup recording + slides offline.
