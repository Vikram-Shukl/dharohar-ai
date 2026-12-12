# Design Audit — v2 redesign (2026-12-12)

User verdict on v1: "UI AI generic hai". Redesign direction: conservation field
journal x National Geographic editorial x GIS console. One bold moment (full-viewport
real Pichola photograph), disciplined everything else.

## Research actually done
- Cloned shallow/sparse into /tmp: anthropics/skills (read skills/frontend-design/SKILL.md in full),
  shadcn-ui/ui (MIT; inspected registry component/token approach — principles only, no code copied,
  this app is vanilla CSS), motiondivision/motion (MIT; spring/layout principles noted, not integrated —
  GSAP chosen for scroll work).
  Key frontend-design warnings applied: cream+serif is itself an AI-tell cluster, so the mandated
  ivory/sandstone palette is anchored by real photography, dark forest field sections, mono data type
  and asymmetric editorial layout instead of card soup; numbered markers kept only where content is a
  real sequence (report steps) or an index (nav); one orchestrated motion moment (hero), not
  fade-up on everything; copy in plain verbs.
- YouTube learning (honest limitation: videos were NOT watched; learned from search results,
  a transcript page and a summary page): JavaScript Mastery "Build and Deploy an Awwwards Winning
  Website | React.js, Tailwind CSS, GSAP" (transcript via youtubetotranscript.com) and
  "Master Web Animations in 2 Hours" (summary via glimpse.wozart.com). Techniques extracted and
  applied: SplitText-style line-mask headline reveal (implemented in CSS for determinism),
  ScrollTrigger scrub parallax on hero image, staggered reveals, marquee ticker, button fill sweep,
  number counters, hover states designed first. Lenis smooth-scroll deliberately NOT added
  (citizen form usability + demo reliability).
- Awwwards art-direction brief supplied by parent agent (type scale, four-corners frame,
  index lists, one personality element) applied throughout.

## Imagery (real, licensed)
Downloaded from Wikimedia Commons via API, license verified from extmetadata, resized <=1600px,
each <400KB, credits in apps/web/public/img/CREDITS.md and visible in hero/captions/footer:
- pichola-hero.jpg — Jakub Hałun, CC BY-SA 4.0 (hero)
- gangaur-ghat.jpg — Jakub Hałun, CC BY-SA 4.0 (editorial plate)
- city-palace.jpg — Jakub Hałun, CC BY-SA 4.0 (Heritage view plate)
- fateh-sagar.jpg — Mustang Joe, CC0 (editorial plate)

## Motion library
GSAP 3.12.5 + ScrollTrigger self-hosted in vendor/ (from cdnjs; GSAP standard license,
free for this use). Page fully works if GSAP fails to load; prefers-reduced-motion disables
animation including delays. Hero headline reveal is CSS keyframes (deterministic even when
rAF is throttled — found via headless screenshot where GSAP-from states froze text invisible).

## What changed per view
- Nav: desktop left vertical rail (vertical wordmark, numbered index, language at rail foot);
  mobile top bar + bottom tab bar. Active state: sand bar + filled field.
- Report: 100svh photo hero, survey-frame corners, mono coordinate strip, Fraunces 900 stacked
  headline (italic sandstone third line), site ticker marquee (pauses on hover), asymmetric
  editorial plates (Street/History/Space index + Gangaur/Fateh Sagar photos + forest field-note),
  journal-entry steps with rule lines, large survey-corner dropzone, fill-sweep buttons.
- Map: viewport-height map, incident list as index rows (hover slides, priority edge bar),
  mono filter labels, huge view headline.
- Heritage: City Palace plate, before/after in film frame with sprocket holes, big stat numerals.
- Satellite: dark charcoal field section for rhythm, lake cards on dark, mono km2 numerals.
- Dashboard: console metrics with 3.6rem numerals + GSAP counters, flat category bars,
  verification queue as index list, no card soup.
- Type: Fraunces (500/700/900 + italic), Manrope, Noto Sans Devanagari, IBM Plex Mono for data.
- Hindi toggle: new hero keys added in both dictionaries (hero_l1..l3, hero_cta, hero_place, hero_scroll).
- Hash routing changed to #/map style (plain #map scrolled browser to the map div element).

## Verification
- node --check js/app.js: OK.
- Backend booted; /health ok; /, /img/pichola-hero.jpg, /vendor/gsap.min.js, /css/app.css all 200.
- Report POST smoke test after redesign: returned analysis + duplicate needs_review (API wiring intact).
- Screenshots (headless Chrome, --force-prefers-reduced-motion so animation end-states are captured;
  each viewed and iterated — hero headline size, rail language position, hash-scroll bug,
  animation-delay under reduced motion all found and fixed from screenshots):
  docs/screenshots/v2-report.png, v2-map.png, v2-heritage.png, v2-satellite.png,
  v2-dashboard.png (1280x900), v2-mobile.png (390x844).

## Honest limitations
- OSM map tiles still blank in headless screenshots (markers/list render; tiles return 200 via curl).
  Pre-existing open issue; verify in real Chrome before demo.
- YouTube videos not watched directly (transcript/summary only).
- shadcn/Motion principles only; no components copied (vanilla stack).
- GSAP scroll reveals/counters not visually verified in motion (headless virtual-time freezes
  animation); end states verified via reduced-motion captures, code is guarded/no-op without GSAP.
- Hero photo sky is pale; headline contrast relies on forest shade gradient (checked in screenshots).

## v3 — Kole Jain "7 Modern UI Layouts from 50 Top Software Companies" (2026-12-12)
User rejected v1 (cream template), v2 (editorial photo hero + left rail) and did not pick A/B/C mockups; he chose this video (https://youtu.be/VPeTgU7la34) and asked for its file/layouts to be used.
Figma: oEmbed confirms both files exist — "Software Sections" (figma.com/design/P8WfgnVAH4Tw2r3VFgMlj7, the 7-layouts file) and "Sidebar Tutorial" (1chbtJ3iWE0lPhwjmnVCd0). A .fig cannot be imported without a Figma account/API token, so layouts were implemented from the video transcript + oEmbed evidence. No Figma import is claimed.

| # | Video layout | Dharohar v3 application |
|---|---|---|
| 1 | Logo marquee social proof, gradient + progressive blur | Marquee of 5 real Udaipur sites + Sentinel-2/Gemini/OpenStreetMap/Sampark wordmarks in varied type, mask + blur edges, pause on hover. No fake company logos. |
| 2 | Centered hero, big text, big image below, inline image chip in headline | Centered hero, Gangaur Ghat photo chip inline in headline, subtle forest/sandstone radial wash, large rounded Pichola frame with live top-priority overlay panel fetched from /api/v1/incidents (seeded-demo labelled). |
| 3 | Clickable multi-section, auto-switch + progress | Street/History/Space tabs, 6s auto-switch, progress bar, pause on hover/focus, arrow-key navigation, each panel image + mini UI (steps / ORB-SSIM strip / NDWI strip). |
| 4 | Simple tasteful animations | Hover lifts, underline travel in nav/footer, IntersectionObserver scroll reveal, dashboard counters (GSAP), view fade. Reduced-motion respected. |
| 5 | Simple bento grid, one tilted card | 6-card bento (duplicate merge wide, priority engine tilted -1.6deg, heritage, grievance, QR, satellite dark wide). |
| 6 | Straight-line grid (Vercel/Qatalog) | Landing stats row, dashboard metric row, footer — shared hairline borders, no floating cards. |
| 7 | Images in nav | Desktop top nav dropdown panels with real site thumbnail + description per section; mobile bottom tab bar retained. |

Screenshots: docs/screenshots/v3-report.png, v3-map.png, v3-heritage.png, v3-satellite.png, v3-dashboard.png, v3-mobile.png (1280x900 / 390x844, headless Chrome, viewed and iterated).
Verification: node --check OK; backend boot + /health OK; report POST smoke merged as duplicate (floating_plastic_waste); pytest 14/14. Hindi i18n added for all new chrome. Known limitation unchanged: OSM tiles blank in headless capture (markers/list render; verify in real Chrome before demo).

## v4 — Magic UI components (2026-12-12)
Real source read from magicuidesign/magicui (MIT, commit 56da040,
apps/www/registry/magicui/*.tsx); mechanisms ported to vanilla, restyled to
forest/sandstone/ivory/lake/amber (no purple-blue/neon):
- Border Beam: masked border-box, 120px gradient square on offset-path rect, 6s linear, around hero frame.
- Animated Beam: Street->History->Space node strip above multi-section, quadratic SVG paths
  recomputed on resize, gradient pulse 5s easeOutExpo, amber->lake stops (32.5% stop as source).
- Magic Card: bento cursor spotlight, radial 240px at pointer, hover opacity .8/.3s, reset on leave.
- Number Ticker: spring damping 60/stiffness 100 integrated in rAF, once-in-view; line-grid,
  bento priority, dashboard metrics (replaces GSAP counter feel).
- Blur Fade: reveal = blur(6px)+y14, .45s easeOut, delay .04+stagger.
- Animated List: verification queue items scale .85->1 spring-overshoot bezier, 90ms stagger.
- Marquee: aligned to source defaults repeat=4, 40s, pause-on-hover, edge fade retained.
- Bento Grid: existing simple bento retained (source auto-rows/grid pattern already matched Kole layout 5).
Attribution: apps/web/public/vendor/ATTRIBUTION.md. Reduced-motion disables beam/list/marquee/blur.

## v5 — aligned to ACTUAL Kole Jain Figma file via official Figma MCP (2026-12-12)
- Figma MCP read SUCCEEDED on user's duplicated file `sMM7HzyoyLn1lEzB9NnDYN` (copy of "Software Sections"). Evidence: /tmp/kole_frames/hero.png, frame614.png, frame923.png, /tmp/kole_frames.txt (12 top-level 1920px frames with node x/y/w/h). No extra MCP calls needed.
- Frames used: hero 1:1018 (centered headline, pill CTA row, white dashboard preview w/ sidebar rail + task cards + coral bar chart), bento 1:614 (white radius-24 cards, ~30px titles, gray subcopy, light-gray inner panels, one coral filled card, stacked/tilted visual), marquee 1:923 (gray wordmarks, blur edges).
- Measurements applied: page bg warm gray #EFEDEA, white surfaces, hairline #E6E2DC, radius 20-28px, soft shadows, coral #E4573D primary CTA/accent (forest/charcoal kept for text + dark satellite), headline clamp to ~72px tight tracking, subcopy max 560px, CTA row = site pill + coral pill + white pill, "explore the interface »" link, preview panel max 1220px grid 210/1.55fr/1fr, section padding ~104px, content max 1280px, card padding 36-38px.
- Hero preview is real Dharohar mini-dashboard (incident task cards, priority 86/78/68, Urgent chips, coral bars), top-priority card live-fed from API (ov-* ids preserved), seeded demo labelled. No Kole brand/text/logos copied; layout system only. No fake logos/stats.
- v3/v4 systems retained restyled: marquee, multi-section, straight-line grid, nav images, Magic UI border/animated beam (recolored coral/amber), spotlight, ticker, blur-fade.
- Screenshots: docs/screenshots/v5-home.png, v5-home-full.png, v5-bento.png, v5-dashboard.png, v5-mobile.png. Compared against hero.png/frame614.png composition. Known capture artifacts: number ticker + blur-fade mid-animation under headless virtual time (dashboard metrics show 0 in capture; settle ~1s in real browser).

## v6 — Kole collections patterns + Kole site type system (2026-12-12)
Research (parent agent): 35 reference images downloaded OK from kolejain.com/resources
collections (Dashboard UI, AI Startups, Kill boring designs, Weirdly Perfect UI,
Captivating Sections, Dashboard Flaws, Software colors) and viewed as contact sheets.
Kole's own site fonts found in homepage HTML preloads: DM Sans + Geist.
Layout ideas only; no Kole brand, text, or images copied.

Fonts chosen (Google Fonts, CSP already allowed fonts.googleapis.com/gstatic):
- Display/headlines: Geist 500/600/700, -0.03em; hero clamp(3.2rem,7vw,5.2rem),
  section titles clamp(2.4rem,4.5vw,3.4rem), card titles 1.5-1.85rem.
- Serif italic accent word inside sans headlines: Instrument Serif italic
  (hero "conservation sensor", coral, 1.08em optical bump).
- Body/UI: DM Sans 400/500/700, 16px/1.6. Mono labels: Geist Mono, eyebrow
  11px / .18em / uppercase. Hindi: Noto Sans Devanagari in every stack;
  html[lang=hi] headings use Noto Sans Devanagari 700 (Geist has no Devanagari).
- Fraunces/Manrope/IBM Plex Mono removed from HTML + CSS (grep = 0).

Patterns applied per section:
1. AI Startups step-timeline: "How a report is processed" pipeline card below the
   hero preview — Photo received -> Gemini analysis -> Duplicate check -> Priority
   scoring -> Grievance draft; green done dot / coral pulsing active dot, query-style
   chips (50 m, 24 h, 0-100...), collapsible rows (aria-expanded), active step cycles
   every 2.4s, pauses on hover/focus, static under prefers-reduced-motion.
   Honestly labelled "REPORT PIPELINE · ILLUSTRATIVE — not a live feed".
2. AI confidence meter (red->amber->green gradient, knob, %): labelled demo instance
   (82%) in hero preview chart column; report result panel renders the same meter
   only when the API payload carries a real confidence value (none today — the API
   has no confidence field, so nothing is fabricated).
3. Usage-breakdown rows: priority factor breakdown restyled as label/mono-value rows
   with dividers, total row (status dot + score/100), thin progress tracks.
4. Weirdly Perfect task rows (check circle, title, coloured tag chip, right-aligned
   mono label): hero preview incident cards, map incident list, dashboard queue.
   Expense-style horizontal bars with mono end values: hero preview factor bars
   (replacing vertical bars) + dashboard category chart values.
5. Segmented controls (pill container, active white segment + shadow): Street/
   History/Space quick-switch synced to the multi-section tabs, language toggle,
   dashboard settings language control. Blue-pill value chips for coordinates.
   Toggle switches on the real hotspot/lake-boundary checkboxes. Filter selects
   restyled as pills with mono eyebrow labels.
6. Kill-boring doodles: hand-drawn SVG sparkle + dashed curved arrow at the hero
   (aria-hidden), highlighted word chip ("incident", soft green, -1deg) in the
   multi-section headline.
7. Dashboard Flaws incident tracking: big Geist Mono total + thin status bar strip
   (open/review/closed, real counts) above metrics; clean table rows with status
   dot + chip. Software-colors rule: one accent (coral) + neutrals + semantic
   status colours; stray lake-blue accents audited out (kickers, badges, site mark).
8. Settings-page rows: dashboard "Console settings" panel with right-aligned real
   controls only — language segmented control and the existing admin-token input
   (moved, same id). No fake demo-data toggle added.

Fixes found via screenshots: reduced-motion marquee no longer stacks 4 duplicate
rows; number ticker settles immediately under reduced motion; pipeline initial
data-state in HTML so dots paint before JS; service-worker cache bumped to v6.
All element IDs preserved (none removed; dash-strip/pipeline/settings-h added),
Hindi i18n added EN+HI for every new string (193 data-i18n keys, 0 missing),
2600ms reveal safety timeout untouched.

Verification: node --check OK; backend booted (uvicorn :8000, / = 200);
pytest apps/api/tests -q = 14/14. Screenshots (headless Chromium, fresh profile,
--force-prefers-reduced-motion, virtual-time-budget 9000, each viewed and iterated):
docs/screenshots/v6-home.png, v6-home-full.png, v6-dashboard.png, v6-report.png
(form crop from the full-page capture; direct #report-form anchor capture renders
blank in headless virtual time), v6-mobile.png. Fonts visibly loaded in captures
(Geist headlines, Instrument Serif italic accent, Geist Mono eyebrows).
Honest gaps: confidence meter is demo-only until the API returns a confidence
field; Hindi rendering verified by i18n key audit + CSS, not a Hindi screenshot.

## v7 — AI Studio merge + complete Hindi + simple UX (2026-12-12)
User approved merging best features of his Google AI Studio Dharohar prototype
(tested live: governance/transparency, map layers/filters/GeoJSON, controlled
demo samples; its Hindi was partial and analysis took 30s+ with weak feedback).
Added to our app, all backed by real DB/API, v6 identity kept:
- Governance view (nav 06): public transparency register (real incidents,
  seeded labelled), 6-step status workflow, append-only audit trail
  (report_created/duplicate_merged/duplicate_needs_review/grievance_generated/
  status_changed; no backfill), human-review safeguards, privacy/redaction card
  (honest: auto face/plate blur not built), role model card (Citizen/Reviewer/
  Admin, X-Admin-Token behaviour stated plainly).
- Map: layer toggles (incidents, heritage sites/photo stations, approximate
  lake basin polygons labelled approx., hotspots sized by priority+reports),
  category/status/priority filters + search synced register, GeoJSON download
  (client-side filtered + GET /api/v1/incidents.geojson), jitter ring for
  co-located markers, result count, empty state with one clear action.
- Report: 3 controlled demo sample cards (credited Udaipur photos only,
  labelled illustrative; waste test photo not used - licence unclear), click
  fills photo/note/coords/site; 4-step flow progress (Photo, Note/voice,
  Location, Analyse); analysis step indicator + elapsed timer.
- Simple UX: advanced map controls behind "More options / Filters", plain-word
  explanations (priority, lake outlines), 48px+ tap targets, mobile 6-tab bar.
- Hindi complete: EN=HI=447 i18n keys audited programmatically, 0 missing;
  category/status/factor/site-name labels localized; persisted language;
  Devanagari size/leading bump. Service-worker cache v7.
Verification: pytest 18/18, node --check, live Gemini sample submit via
Playwright, screenshots v7-* viewed and iterated.
