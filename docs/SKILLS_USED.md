# Skills Used

Honest record. A skill search was performed at project start against the installed skill catalog.

- **No directly applicable installed skill** was found for: Google ADK development, Gemini API integration, Supabase/PostGIS, computer vision, geospatial/satellite analysis, or Next.js/React frontend work. Those parts were built from PRD + repository documentation knowledge (see REPOSITORY_RESEARCH.md), not from a skill playbook.
- Noted as adjacent (inspected descriptions, not a fit for core build): **form-design** (citizen report form ergonomics) and **place-discovery** (Udaipur site data patterns). Neither was applied as a governing workflow; claiming otherwise would be inaccurate.
- External skill repositories named in the master prompt (anthropics/skills, vercel-labs/agent-skills, agent-browser) were assessed as references only; no external SKILL.md instructions were executed, and none override this project's security rules.

If a relevant skill is installed later (e.g. Playwright testing, security audit), record here: name, path, date inspected, what it changed.

## v2 redesign (2026-12-12)
- anthropics/skills frontend-design SKILL.md — cloned sparse, read in full, applied (anti-template
  process, one bold moment, motion restraint). See docs/DESIGN_AUDIT.md.
- shadcn-ui/ui (MIT) and motiondivision/motion (MIT) — cloned sparse, principles inspected only.
- YouTube GSAP tutorial techniques via transcript/summary pages (videos not watched).
- GSAP 3.12.5 + ScrollTrigger self-hosted in vendor/.

## Developer skills installed and applied (2026-12-12, v8 audit)
Installed into `~/workspace/custom-skills/` with licences kept in each folder:
- **webapp-testing** — anthropics/skills (official), Apache License 2.0. Applied: Playwright
  reconnaissance-then-action audit (console errors, failed requests, a11y scan, mobile overflow,
  form validation, screenshots) against the running app.
- **frontend-design** — anthropics/skills (official), Apache License 2.0. Already applied in v2;
  now installed permanently.
- **systematic-debugging** — obra/superpowers, MIT License. Applied: root-cause-first diagnosis
  of blank OSM tiles (sandbox proxy `ERR_TUNNEL_CONNECTION_FAILED`, not an app bug; tile URL/CSP
  verified correct, curl returns 200) and of hash-routing failure.
- **test-driven-development** — obra/superpowers, MIT. Applied: new frontend contract regression
  tests (`apps/api/tests/test_frontend_contract.py`).
- **verification-before-completion** — obra/superpowers, MIT. Applied: fresh pytest + browser
  re-verification of every fix before claiming it.
- **requesting-code-review** — obra/superpowers, MIT. Installed for pre-submission review.
- web-artifacts-builder (anthropics/skills) was evaluated and not installed: it targets
  React/shadcn artifacts, not this vanilla PWA.

### v8 audit fixes (evidence in QA_REPORT.md)
1. Hash routing: changing `#/map` etc. after load did nothing (no `hashchange` listener) — fixed;
   browser back/deep links now switch views.
2. Map tile failure was silent: added `tileerror` fallback notice (EN+HI) on main/satellite maps
   so users are told markers/list still work when tiles cannot load.
3. Form validation message was not announced/visible: `role="alert"`, error styling, scrolls
   into view. Plain English copy verified, no Hinglish in UI or docs.
4. Contrast: muted text `#68736D` (4.49:1 on ivory) darkened to `#57625B` (~5.4:1).
5. Decorative images marked `aria-hidden`; English confirmed as first-load default
   (Hindi toggle complete, choice persists).
