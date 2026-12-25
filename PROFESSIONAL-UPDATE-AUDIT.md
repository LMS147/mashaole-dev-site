# Phase 1 Audit — Professional Experience & Projects Update

**Portfolio repo:** `LMS147/mashaole-dev-site`, branch `arena/226e67bc-mashaole-dev-site`
(currently **PR #6 open**, not yet merged — live site still serves the old single-page version).
New work would stack onto this same branch/PR. **No files changed in this phase.**

## 1. Current portfolio state (post-PR #6 implementation)

- Multi-page: Home / About / Projects / Experience / Contact + 5 case studies
  (Marcus, StudyTrack, Contract Monthly Claim, FinTrack Pro, Cybersecurity Chatbot).
- Identity today: hero + footer say “Software Developer · C# & ASP.NET Core · **Backend Development**”
  (chosen in the previous task) — conflicts with the new instruction not to use Backend Developer as title.
- Zyma entry today: “Software Developer · Co-Founder”, **Dec 2025 – Present** (site + résumé PDF agree) — conflicts with new **January 2025 – Present**.
- Experience page: Zyma timeline entry, then separate “Practical Development” rows, capabilities, professional development.
- Home featured projects: Marcus, StudyTrack, Contract. Projects page order = 01 Marcus … 05 Cybersecurity.
- FHGM / Tholulwazi / His Grace: **not mentioned anywhere** on the current site.
- `og-image.png` artwork literally reads “Backend Developer · Co-Founder, Zyma Systems”.

## 2. Repository findings (verified via GitHub API: README, csproj, trees, contributors)

### 2.1 Marcus Logistics System — `zymasystems/Marcus-Logistics-System` (public, HTTP 200)
- Repo description: *“A web application that allows users to book rides, send parcels, and manage transportation requests…”*
- **Current HEAD is front-end only:** HTML/CSS/JS pages (`booking.html`, `courier`, `dashboard`, login/signup),
  images; booking submits a WhatsApp message (`sessionStorage` + `wa.me`), **no API fetch calls, no C# code**.
- **Git history contains a .NET API:** commit `49a5ac6f` “API” (2025-12-02, author `ST10436200 <st10436200@rcconnect.edu.za>`)
  added `MarcusLogisticsAPI/` — ASP.NET Core **.NET 8**, EF Core (**InMemory** database in `Program.cs`, not SQL Server),
  JwtBearer + Swagger packages, `Auth/Parcels/Rides/Users` controllers, DTOs, `AppDbContext`, `AuthService`.
  On 2025-12-20 Mamabolo Khutjo **deleted** the `MarcusLogisticsAPI` directory; it is not in HEAD.
- Contributors on HEAD history: `MamaboloKhutjo` 52 + `khutjomamabolo` 19, Copilot 4, `ST10436200` 1. **`LMS147` has 0 commits listed.**
- README is stale/aspirational (old `ZamaTech` org badges; claims .NET 8/EF Core/SQL Server, payments, driver
  verification, 24/7 support, fare estimation…; roadmap leaves mobile app, third-party integrations, AI routing,
  fleet module, corporate billing, external API unchecked). GitHub Pages homepage in repo metadata did not resolve.
- ⚠️ **Personal contribution is NOT established by this repo alone** — the “API” commit author is a Rosebank
  student account (`ST10436200`, whose college email pattern matches the SharePoint folder in your StudyTrack README).
  Existing site/résumé claim (“Led the backend and RESTful Web API design at Zyma Systems”) needs your confirmation (§5 Q2).

### 2.2 FHGM Administration Portal — `zymasystems/FHGM-Admin` (public, HTTP 200)
- Contributors: **`LMS147` 49 commits**, MamaboloKhutjo 6 → your contribution is well evidenced.
- Verified stack (csproj + README): **.NET 10**, ASP.NET Core **MVC frontend** (Razor, Bootstrap 5.3.8, JavaScript)
  + separate **Web API backend**, EF Core 10 + **Npgsql/PostgreSQL**, Identity, **AWSSDK.S3 → Cloudflare R2**,
  Docker Compose (frontend/backend/db, optional Uptime Kuma), Nginx, GitHub Actions CI + **manual** deploy workflow,
  Python integration tests (Moto S3 mock).
- **Implemented (README):** sign-in/logout, developer/church/specialist roles, gallery albums + direct-to-R2 uploads,
  publish/unpublish/remove, church events with automatic public expiry, scheduled popup announcements, developer
  monitoring, team account creation + activation/deactivation, blog draft→submit→review→reject/approve→publish→
  archive/restore workflow, CSRF, audit records, EF migrations, `/health/live` + `/health/ready`.
- **Still to build (do NOT present as done):** videos/YouTube, testimonials, page/settings management, role
  reassignment; password recovery needs SMTP. **Deployment:** README states no VPS deployment has been performed
  via the workflow; the separate public ministry website now consumes the published APIs. No live-demo claim.
- Images in repo: ministry logo + UI icons only — **no screenshots**.

### 2.3 Tholulwazi Tutoring Portal — `zymasystems/Tholulwazi-Portals` (public, HTTP 200)
- Contributors: **`LMS147` 90 commits**, MamaboloKhutjo 3 → your contribution is well evidenced.
- Verified stack: **.NET 10**, single ASP.NET Core **MVC** app with Areas `/superadmin /admin /parent /student`,
  Razor, plain CSS + compiled **Tailwind** admin CSS, JavaScript, Identity, EF Core + PostgreSQL (Npgsql),
  **n8n** webhook client (`Services/N8nEmailWebhookClient.cs` + workflow JSON export), GitHub Actions deploy to VPS.
- **Implemented (README):** family/learner onboarding, parent/student + SuperAdmin-provisioned admin accounts with
  24-hour activation links, role-based access, lesson scheduling/availability, learning resources + student-visible
  progress, invoice/payment workflows (manual EFT/cash records — **no payment gateway**), admin account management
  + audits, `/api/v1/admin/*` REST endpoints, migrations + `/health`, learner-scoped record access checks.
- **Not verified / limits (README explicit):** n8n workflow export is *intentionally inactive*;
  *“Live activation and delivery have not been verified”*; no persistent outbox/idempotency; resource file
  upload/storage not configured (external links/metadata; downloads only if a trusted storage root is set);
  invoice printing is browser print-to-PDF. **Do not claim email automation/deployment fully operational.**
- Images in repo: Tholulwazi logo only — **no screenshots**.

## 3. Required modifications by page (proposed, Phase 3)

| Area | Change |
|---|---|
| **Identity (all pages)** | Replace “· Backend Development” identity with **Software Developer \| C# · .NET · JavaScript · Python** (hero role, footer tagline, meta/OG descriptions, JSON-LD). `Backend Developer` removed as a title (word “backend” may remain describing skills/work). |
| **Homepage** | Hero role → identity line; intro opens with “Software Developer building practical software solutions.” + your SDLC paragraph (edited from §2 text); fact list Role → “Co-founder & Software Developer, Zyma Systems (Pty) Ltd — Jan 2025–Present”; **featured projects become the 3 Zyma projects**; links to Experience/Projects retained. |
| **About** | Lead/intro rewritten around full-lifecycle software development (your §2 text); skills already cover all §8 areas — add explicit areas line (testing/deployment/auth) and keep **Python as “working knowledge”** in skills grid to stay accurate (see Q4). |
| **Experience** | One Zyma entry: **Zyma Systems (Pty) Ltd — Co-founder & Software Developer — January 2025–Present — Pretoria**. Responsibilities rewritten and tied to the 3 projects. **New nested `.zyema-projects` block** inside/under the entry with 3 project highlights (name, short desc, contributions, tech, category, Case Study + GitHub links) visually connected (indented, accent rule). “Practical Development” rows replaced by this block; capabilities + professional development kept below. |
| **Projects page** | Add FHGM + Tholulwazi cards (Web Application · Backend System categories, filters unchanged). Proposed order/Q1. Include GitHub links (all 3 Zyma repos public, verified 200). Typographic cards (no screenshots exist; logos not used without your OK). |
| **Case studies** | New: `projects/fhgm-administration-portal.html`, `projects/tholulwazi-tutoring-portal.html`. Marcus page **updated**: add GitHub link to `zymasystems/Marcus-Logistics-System`, correct category/status to reflect front-end repo + historical Dec 2025 API (per Q2 answer), separate README-aspirational claims from evidenced functionality. New pages follow §6 structure (Overview → Problem → Solution → Contributions → Architecture → Tech → Key functionality → Challenges → Links) using existing components. |
| **SEO/meta** | Update descriptions mentioning backend identity/dates; add sitemap entries for 2 new case studies; JSON-LD `worksFor` → “Zyma Systems (Pty) Ltd”. |
| **Résumé PDF** | ⚠️ Still says Dec 2025 start. Updating the PDF itself is proposed as a follow-up (you'd supply/regenerate it) — site will link the existing file meanwhile unless you provide a new one. |

## 4. Draft content prepared (Phase 2 — for approval)

- **Professional intro (About/Home):** your §2 text, lightly edited — Co-founder & Software Developer at Zyma Systems;
  design → frontend/backend → databases/APIs/integration/auth → testing/deployment across the SDLC;
  C#, .NET, ASP.NET Core, JavaScript, SQL, PostgreSQL, Java, Kotlin per project.
- **Zyma responsibilities (Experience):** designing/developing applications; frontend + backend features; APIs &
  integrations; relational DB design/migrations; auth (Identity, roles, CSRF, session handling); business workflows
  (content publishing, tutoring operations, booking); testing (integration suites) and deployment workflows
  (Docker, GitHub Actions, Nginx/VPS) — each bullet tied to Marcus/FHGM/Tholulwazi evidence above.
- **FHGM contributions line (draft):** “Designed and developed the administration portal through Zyma Systems —
  MVC frontend and Web API architecture, PostgreSQL/EF Core data layer, Identity-based roles, gallery-to-R2 uploads,
  events/announcements and the blog editorial workflow.” (49 commits as `LMS147`.)
- **Tholulwazi contributions line (draft):** “Designed and developed the multi-role tutoring portal through Zyma
  Systems — Identity-driven SuperAdmin/Admin/Parent/Student areas, EF Core/PostgreSQL domain, admin REST API,
  lesson/invoice/payment workflows and the n8n transactional-email integration (live delivery not claimed).”
  (90 commits as `LMS147`.)
- **Marcus contributions line:** *held pending Q2* — draft-safe version: “Backend/API work at Zyma Systems as
  documented in my existing portfolio; the public repository contains the booking platform's front-end, with a
  .NET 8 API added in Dec 2025…” — final wording depends on your answer.

## 5. Questions for your confirmation (asked interactively too)

- **Q1 Approval & project order:** Approve the plan above? Proposed Projects-page/Home order: **01 Marcus
  (Zyma), 02 FHGM (Zyma), 03 Tholulwazi (Zyma)**, then existing 04 StudyTrack, 05 Contract, 06 FinTrack,
  07 Cybersecurity. Home featured = the 3 Zyma projects (per §7). Alternative: append FHGM/Tholulwazi as 06/07.
- **Q2 Marcus contribution (critical):** Is `ST10436200` you, and is the 2025-12-02 “API” commit your backend work?
  What exactly is your role/contribution, does a current backend live in a private repo (link to include?), and may
  the case study describe that API (EF Core **InMemory**, JWT packages present) honestly, including its later
  removal from the public repo on 2025-12-20?
- **Q3 Zyma start date:** Use **January 2025** everywhere (overriding Dec 2025 on site + résumé), or keep Dec 2025?
- **Q4 Python + OG image:** Identity line lists Python as a main language, while About currently (accurately?)
  says “working knowledge”. Keep that nuance in the skills grid? And may I regenerate `og-image.png` text
  (currently “Backend Developer…”) to the new identity, or leave the image and only fix meta text?

## 6. Risks / integrity notes
- Do not claim FHGM VPS deployment, Tholulwazi live email delivery, Marcus payments/real-time tracking/SQL Server
  production backend — none are evidenced as operational. README roadmap/planned items stay labelled planned.
- Commit counts (`LMS147` 49 / 90) evidence contribution internally; portfolio prose will say “developed through
  Zyma Systems” without publishing commit-count boasts.
- Client logos (FHGM ministry / Tholulwazi) exist in repos but will **not** be used on cards unless you approve.
- This stacks onto PR #6's branch; pushing after approval updates PR #6 only — `main`/live site untouched until you merge.

---

## Addendum — Implementation (Phase 2–5, completed 25 Dec 2026)

**Decisions confirmed by user:** Zyma projects ordered first (01 Marcus, 02 FHGM, 03 Tholulwazi,
then StudyTrack/Contract/FinTrack/Cybersecurity renumbered 04–07) · `ST10436200` confirmed as
Mashaole and the Dec 2025 Marcus API commit as his work · Zyma start kept as **Dec 2025 – Present**
(site + résumé consistency; Jan 2025 wording in the task brief was overridden by the user) ·
Python kept as "working knowledge" in the About skills grid while the identity line reads
**Software Developer | C# · .NET · JavaScript · Python** · `og-image.png` regenerated with the
new identity (first attempt's watermark obscured text and was regenerated clean).

**Created:** `projects/fhgm-administration-portal.html`, `projects/tholulwazi-tutoring-portal.html`.
**Modified:** `index.html` (hero identity/description, featured = 3 Zyma projects, intro, facts,
technical focus), `pages/about.html` (lifecycle intro), `pages/experience.html` (rewritten Zyma entry
Dec 2025–Present, Pty Ltd, nested `.zyma-projects` block with the 3 project highlights incl.
contributions/tech/GitHub links), `pages/projects.html` (7 cards in new order, Marcus GitHub link),
`projects/marcus-logistics.html` (rewritten: front-end repo today + Dec 2025 API from git history,
EF Core InMemory/JWT-wiring caveats, README-vision vs implemented separation),
`assets/css/pages.css` (`.zyma-projects`, `.card-contrib`, `.case-h3`), `og-image.png`,
`sitemap.xml` (+2 URLs), `README.md`. Global: identity line in hero/footer/meta/JSON-LD,
"Zyma Systems (Pty) Ltd" throughout, existing project numbers renumbered 04–07.

**Testing:** internal link/asset/anchor crawl over 13 HTML files (all OK); JSON-LD parse;
unique titles; single-h1/alt/duplicate-ID sweeps; `node --check`; jsdom runtime tests
(menu, filters — mobile shows 2 of 7, backend shows 4 — form, auto-year, active nav);
HTTP 200 for all pages/assets; external GitHub links (3 Zyma repos + LMS147) return 200.
No screenshot pass was possible in the sandbox — responsive rules reuse existing breakpoints
plus new nested-block rules; please eyeball phone width in the preview.

**Not pushed:** committed locally on `arena/226e67bc-mashaole-dev-site` only. PR #6 and the live
site are untouched until the user approves pushing/merging.

**Still outstanding (user-confirmation items):** résumé PDF still states the old summary/start date
content (Dec 2025 kept, so no date conflict); Marcus production backend location if one exists
privately; client logos/screenshots if ever supplied; FHGM production deployment and Tholulwazi
live email delivery remain unverified in their repos and are described as such on the site.
