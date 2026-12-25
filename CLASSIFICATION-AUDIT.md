# Audit — Project Classification & Content Consistency

**Scope:** Homepage, Projects page, Experience page, and all case-study/related cards for
Marcus Logistics System, FHGM Administration Portal and Tholulwazi Tutoring Portal.
**Status:** Audit only — nothing modified. Base: branch `arena/226e67bc-mashaole-dev-site`
at `cc303ea` (PR #7 open; `main` currently has PR #6 merged without this update).

## 1. Every inconsistency found (evidence extracted from the HTML)

### Marcus Logistics System
| Location | Badge shown | Category shown | Attribution shown |
|---|---|---|---|
| Homepage row | `Client work` | *(none displayed)* | in desc: “at Zyma Systems (Pty) Ltd (Dec 2025)” |
| Projects page card | `Client work` | `Backend System · Transportation` | in desc: “at Zyma Systems (Pty) Ltd…” |
| Experience card | `Client work` | `Web Application · Transportation` | contrib: “at Zyma Systems (Dec 2025)” |
| Own case page hero/meta | — | `Web Application · Transportation` | Status: “**Client work** at Zyma Systems (Pty) Ltd — public front-end repository” |
| Related cards (Contract, FinTrack pages) | `Client work` | `Backend System · Transportation` | desc as above **plus stale note “Client work — source not public”** |
| Related cards (FHGM, Tholulwazi pages) | `Client work` | `Web Application · Transportation` | shorter desc variant |

Problems: (a) category is **Backend System** in 3 places, **Web Application** in 3 others, **absent** on the homepage;
(b) badge `Client work` mixes attribution into the badge slot and is asserted as fact on the case page while the
same page's introduction only says “at Zyma Systems” — an internal contradiction; (c) related cards on the
Contract/FinTrack pages still claim **“source not public”** although the repo is public and linked elsewhere;
(d) short descriptions exist in two different wordings.

**Verification status:** association with Zyma is well evidenced (repo under the `zymasystems` org; your confirmed
Dec 2025 ST10436200 API commit; résumé/site statements). A **client relationship is not evidenced in the repo**
(the README describes a generic platform for users/businesses and names no client; the original portfolio's
“Client work” badge is the only source). → **Needs your confirmation (Q2).**

### FHGM Administration Portal
| Location | Badge shown | Category shown | Attribution shown |
|---|---|---|---|
| Homepage row | `Zyma Systems` ❌ company used as badge/category | *(none)* | “for His Grace Ministries” in desc |
| Projects page card | `Web Application` | `Web Application · Content Management` | “developed through Zyma Systems (Pty) Ltd” in desc |
| Experience card | `Zyma Systems` ❌ | `Web Application · Content Management` | contrib: “at Zyma Systems” (His Grace Ministries omitted) |
| Own case page | — | meta Category: `Web Application · Content Management` | Status: “Developed through Zyma Systems (Pty) Ltd — deployment…” (client omitted from meta) |
| Related cards (Marcus, Tholulwazi pages) | `Zyma Systems` ❌ | `Web Application · Content Management` | shorter desc variant |

Problems: badge flips between **company name** and **category** by page — the core confusion; attribution is
complete only in prose, missing from Experience card and case meta; three different short descriptions.

### Tholulwazi Tutoring Portal
Same pattern as FHGM: badge is `Zyma Systems` on Homepage/Experience/related cards but `Web Application` on the
Projects page; category line `Web Application · Education Platform` is otherwise consistent; attribution is
“through Zyma Systems” everywhere (no client claim made — correct until verified; **Q3** asks whether it was
commissioned client work). Tech lists also drift: case meta lists 5 items (incl. EF Core), cards list 4 (no EF Core).

### Cross-cutting
- The **badge slot has no consistent meaning**: for StudyTrack/Contract/FinTrack/Cybersecurity it shows a
  category; for Marcus an attribution (“Client work”); for FHGM/Tholulwazi sometimes a company, sometimes a category.
- **No single source of truth:** the same project's number/badge/category/description/tech/attribution are
  hand-duplicated in ≥6 places (homepage rows, Projects cards, Experience cards, related cards ×6 case pages,
  case-page hero + meta). The stale “source not public” note is direct evidence of drift.
- Experience date note: this brief states **January 2025**, but your previous explicit decision kept
  **December 2025** (consistent with site + résumé). Flagged for confirmation inside Q1 rather than silently switched.

## 2. Proposed canonical classification (one category + one attribution per project)

| Project | Category (what it is) | Attribution (who for / through whom) | Experience association | Technologies (everywhere) |
|---|---|---|---|---|
| **Marcus Logistics System** | **Logistics Management System** | *Pending Q2* — either “Client work — developed through Zyma Systems (Pty) Ltd” **or** “Developed through Zyma Systems (Pty) Ltd” | Zyma Systems (Pty) Ltd experience (pending Q2) | C#, ASP.NET Core, EF Core, JavaScript |
| **FHGM Administration Portal** | **Web Application** | **Developed for His Grace Ministries through Zyma Systems (Pty) Ltd** | Zyma Systems (Pty) Ltd experience | C# / .NET 10, ASP.NET Core MVC & Web API, PostgreSQL, Cloudflare R2 |
| **Tholulwazi Tutoring Portal** | **Web Application** | **Developed through Zyma Systems (Pty) Ltd** *(pending Q3 client check)* | Zyma Systems (Pty) Ltd experience | C# / .NET 10, ASP.NET Core MVC, EF Core, PostgreSQL, n8n |

Display schema (all placements identical): **badge = category** · line under the title = **attribution** ·
one canonical short description (attribution clause removed from the description text, since it now has its own
line) · one canonical technology list · GitHub + Case Study links from the same record.
Case-study meta becomes: **Category | Attribution | My Role | Key Technologies** (the old mixed “Status” field
is dropped; deployment/status detail stays in the intro and “Please Note” sections).
Homepage rows gain the attribution as a separate line under the description (new `.proj-attribution` style).

Canonical short descriptions proposed (Phase 3, after Q2/Q3 answers adjust attribution clauses):
- Marcus: “Transportation management platform supporting ride booking, parcel delivery, real-time tracking and multi-user role-based access. I designed and developed the ASP.NET Core REST API (Dec 2025); the public repository contains the platform front-end.”
- FHGM: “Administration and content platform — ASP.NET Core MVC frontend and Web API backend, PostgreSQL, role-based access, gallery uploads to Cloudflare R2, church events, scheduled announcements and a blog editorial workflow.”
- Tholulwazi: “Multi-role tutoring platform for SuperAdmins, Administrators, Parents and Students — onboarding and activation, lesson scheduling, learning resources and progress, invoicing and payments, and n8n email-workflow integration.”

## 3. Single-source-of-truth options for a static site

**A. Canonical data + build-time fragment generation (recommended).**
`project-data.json` (all 7 projects: id, name, number, category, attribution, description, technologies,
githubUrl, caseStudyUrl, filters, experienceAssociation, contribution-for-Experience) +
`tools/build_project_fragments.py` that rewrites marked regions (homepage rows, Projects cards, Experience
cards, related cards, case hero/meta for the 3) from that one file, outputting committed static HTML +
`tools/check_project_consistency.py` that parses every page and fails on any drift from the JSON.
Pros: one source at authoring time; output stays SEO-friendly, no-JS-safe, GitHub-Pages-native.
Cons: editors must run the generator after changing project data (documented in README).

**B. Runtime rendering from `assets/js/project-data.js`.**
Cards/rows rendered by JS from one array. Pros: true runtime single source. Cons: homepage/Projects content
absent without JS (bad for SEO/crawlers and no-JS), flash of empty sections, more restructuring risk —
against the reliability principles already approved for this site.

**C. Canonical JSON + consistency checker only (manual HTML edits).**
Least change now; checker prevents future drift but edits still happen in multiple files.

## 4. Phase 3 plan after approval
1. Add `project-data.json` (+ generator/checker per chosen option) with the canonical records above.
2. Regenerate/update: homepage rows, Projects cards, Experience nested cards (+ timeline attribution phrasing),
   related cards on all case pages, case-page category/attribution meta for the 3 projects.
3. Remove stale “source not public” notes; ensure every Marcus/FHGM/Tholulwazi placement links GitHub + case study.
4. Re-run full link/JS/responsive checks + the new consistency checker; commit to this branch;
   **push only after your review** (updates PR #7; `main` untouched until you merge).

## 5. Questions (also asked interactively)
- **Q1 Classification:** approve the table in §2 (categories per your §1: Marcus = Logistics Management System;
  FHGM/Tholulwazi = Web Application; badge = category; attribution as its own line; keep **Dec 2025** start)?
- **Q2 Marcus relationship:** client work through Zyma, Zyma-only (no client claim), or not part of Zyma
  experience at all? (Repo evidences Zyma association; it does not evidence an external client.)
- **Q3 Tholulwazi:** was it commissioned client work (if so, exact client name for attribution), or
  “developed through Zyma Systems” only?
- **Q4 Single source:** option A (generator + checker, recommended), B (JS runtime rendering), or C (checker only)?

---

## Addendum — Implementation (completed 25 Dec 2026, awaiting push approval)

**Decisions applied:** categories per §2 (Marcus = Logistics Management System; FHGM/Tholulwazi =
Web Application) · Marcus attribution = “Developed through Zyma Systems (Pty) Ltd” (no client claim;
Zyma association retained) · Tholulwazi attribution = “Developed through Zyma Systems (Pty) Ltd”
(client relationship unverified → no client claim) · FHGM attribution = “Developed for His Grace
Ministries through Zyma Systems (Pty) Ltd” · Experience start date kept at Dec 2025 (previous explicit
decision) · single-source Option A (generator + checker).

**Created:** `project-data.json` (canonical records for all 7 projects),
`tools/build_project_fragments.py`, `tools/check_project_consistency.py`.
**Modified:** homepage rows, Projects cards, Experience cards + timeline/professional-development phrasing,
related cards on all 7 case pages, Category/Attribution/Key-Technologies meta + hero category on the
3 Zyma case pages, `assets/css/pages.css` (`.card-attribution`, `.proj-attribution`), `README.md`.
Stale “Client work — source not public” notes and all badge-as-category/company labels removed.

**Testing:** consistency checker found 98 drifts before regeneration and passes after
(`Project consistency OK — 7 projects match project-data.json in every placement`);
generator is idempotent; full link/asset/anchor/JSON-LD crawl over 13 HTML files OK;
JS syntax + jsdom runtime tests pass (filters: mobile 2/7, backend 4); HTTP 200 for all
pages and `project-data.json`. No screenshot pass available in sandbox — please eyeball
the long “Logistics Management System” badge at phone width in the preview.

**Not pushed:** committed locally on `arena/226e67bc-mashaole-dev-site` only, pending user review.
