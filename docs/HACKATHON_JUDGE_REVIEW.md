# Hackathon Judge Review (critical self-review)

Internal weights from the master prompt — not confirmed official criteria. Scores are pre-QA estimates; revise after the QA run and live-Gemini verification. No inflation: where evidence does not exist yet, the score reflects that.

| Criterion | Weight | Score /10 | Evidence / weakness |
|---|---:|---:|---|
| Problem relevance | 15% | 8 | Real Udaipur problem: lakes, ghats, heritage decay, duplicate complaints, no resolution proof. Weakness: no authority/user interviews documented yet. |
| Originality | 15% | 7 | Space-to-street framing + repeat photography + resolution verification is genuinely more than a complaint form. Weakness: components exist internationally (CoastSnap etc.) — originality is in combination/localisation, say so honestly. |
| Technical implementation | 20% | 6 | Real duplicate/priority/CV engines, lifecycle, PDF, map. Weakness: satellite is script+seeded data, ORB optional, SQLite not PostGIS, QA not yet executed. |
| Google technology integration | 15% | 4 | Gemini path coded but **live-unverified** (no key in env); ADK is pattern, not runtime; Earth Engine not run. This is the biggest scoring risk at a "Build with Gemini" event — fix by providing the key and verifying before submission. |
| User experience | 10% | 7 | Hindi-first 4-step field tool, map-centred admin, original sandstone/lake identity. Weakness: untested with real low-literacy users; screenshots/audit pending. |
| Social impact | 10% | 8 | Preventive conservation, bilingual access, evidence for authorities. Weakness: impact is prospective; no pilot, no authority partner. |
| Demonstration reliability | 10% | 8 | Local-first, labelled heuristic fallback, seeded data, backup recording planned. Weakness: live Gemini segment depends on key/wifi. |
| Real-world feasibility | 5% | 6 | Cheap to run, QR stations practical, Sampark redirect realistic. Weakness: department routing unverified, photo rights, moderation load, OSM tiles at scale. |

**Weighted estimate: ~6.6/10** (0.15·8+0.15·7+0.20·6+0.15·4+0.10·7+0.10·8+0.10·8+0.05·6 = 6.65). With live Gemini verified + QA executed + real EE export, Google-tech and technical scores could plausibly rise 2–3 points each; without them, expect judges to probe exactly there.

## Judge questions to prepare for
- "Is this more than uploading a photo to Gemini?" → duplicate engine, priority maths, CV comparison with inconclusive state, lifecycle, resolution loop — demo each, don't just claim.
- "Where is ADK?" → honest answer: ADK-pattern agent/tool architecture in services; runtime migration path documented. Do not claim ADK runtime.
- "Are these satellite numbers real?" → No: labelled demo data; NDWI script in repo; blocked on EE access. Honesty here builds trust.
- "Accuracy?" → measured numbers only (QA_REPORT); targets are not results.
- "Who uses this Monday morning?" → QR stations at ghats, municipal/heritage teams triage by priority; grievance draft goes to Sampark by citizen.
- "Privacy/abuse?" → guest rate limits, EXIF strip, unreviewed photos not public, human merge/close.

## Top fixes before 17 Dec
1. Provide `GEMINI_API_KEY` via env, verify live analysis + Hindi voice, record in QA_REPORT.
2. Execute QA suite; fix critical/high; fill QA_REPORT + BUG_TRACKER.
3. Design audit screenshots desktop+mobile.
4. If EE access arrives, run NDWI script and replace seeded satellite rows with dated exports.
5. Rehearse demo ×3 including wifi-off fallback.
