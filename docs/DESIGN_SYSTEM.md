# Design System

Identity: Rajasthan sandstone + Udaipur lakes + cartography + conservation field journal. References for principles only (Google Earth, ArcGIS dashboards, NASA Earthdata, editorial typography, Linear precision) — no cloned branding/layouts.

## Tokens
| Token | Hex | Use |
|---|---|---|
| Forest green | `#173D32` | Primary, header, primary actions |
| Deep charcoal | `#17201D` | Body text |
| Sandstone | `#D9C5A5` | Accents, heritage markers, dividers |
| Warm ivory | `#F7F4ED` | Page background |
| Lake blue | `#347D91` | Water/satellite, links, info |
| Muted gray | `#68736D` | Secondary text |
| Critical red | `#B63E38` | High priority (always with text label) |
| Warning amber | `#B78129` | Medium priority / caution (with label) |

Severity is never colour-only: every priority marker/badge carries Low/Medium/High text. Check contrast pairs before use (charcoal on ivory; ivory on forest green).

## Typography
- Display/editorial serif with heritage character: **Fraunces** (headings, site names).
- Interface sans: **Manrope**.
- Hindi: **Noto Sans Devanagari** (fallback stack must include it so Hindi never renders in a mismatched default).
- Data/coordinates/scores: tabular numerals (`font-variant-numeric: tabular-nums`).

## Layout rules
- Citizen: mobile-first, 4 steps — photograph, speak, confirm location, review/submit. ≥44px touch targets, minimal typing, works for low digital literacy.
- Admin: map is the central surface; compact nav; incident list + detail panel; progressive disclosure over card grids.
- Heritage comparison: slider + zoom + diff overlay + timestamps + alignment quality + limitations, styled as an inspection tool.
- Satellite: map-centred, date controls, source + limitation captions attached to every number.

## Anti-generic rules (mandatory)
No purple-blue gradients, neon glows, glassmorphism, floating glass cards, pill-everything, repetitive 3-column feature cards, chatbot UI, giant marketing headlines, animated blobs, emoji UI, stock/AI decorative imagery, placeholder charts as analytics, "AI-powered seamless experience" copy, fake testimonials/counts, dead links, toast-only fake buttons, gratuitous animation. Animation only communicates state (panel transitions, marker selection, upload progress, comparison drag, skeletons); respect `prefers-reduced-motion`.

## Audit
Every screen: real-browser screenshot (desktop + mobile), typography/hierarchy/spacing check, contrast, Hindi rendering, every control does a real thing. Findings in DESIGN_AUDIT (to be created during Phase 7) and `docs/screenshots/`. If it looks like a generic AI template, redesign before shipping.
