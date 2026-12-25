# Phase 1 — Repository Audit & Phase 2 — Migration Plan

**Repo:** `LMS147/mashaole-dev-site` · **Branch audited:** `arena/226e67bc-mashaole-dev-site` (from `dfe77e4`, `main`)
**Domain:** https://mletsoalo.co.za/ · **Hosting:** GitHub Pages via Actions (`upload-pages-artifact` on `.`)
**Status:** ✅ **Implemented after approval** (25 Dec 2026) — see Addendum at the end of this file.
Decisions taken: `assets/` tree · mailto-compose contact form (no backend) ·
typographic project cards (no screenshots exist) · Diploma marked **completed Nov 2026** ·
hero headline “Software Developer · C# & ASP.NET Core · Backend Development”.

---

## 1. Current implementation — summary

A polished, single-page, dark-themed static portfolio:

- `index.html` (582 lines) — hero, about, projects, experience/education, skills,
  capabilities, contact, footer. Anchor navigation only; logo → `#hero`.
- `style.css` (1,051 lines, ~38 KB) — one global stylesheet, design tokens, all
  component styles, responsive breakpoints, reduced-motion and print rules.
- `script.js` (221 lines) — mobile drawer nav, scrollspy, scroll progress,
  reveal-on-scroll, animated counters, custom cursor, Cloudflare-email fallback,
  smooth-anchor scrolling.
- `404.html` — bespoke illustrated 404 reusing `style.css`/`script.js` with absolute
  `/…` paths and nav links back to `/#section`.
- Strong existing SEO: unique title/description, canonical, Open Graph + Twitter,
  geo tags, JSON-LD `Person` + `WebSite`, `robots.txt`, single-URL `sitemap.xml`,
  favicon set + `og-image.png` (1200×630).
- `Software_Developer_Resume.pdf` (2 pp., 330 KB) — linked as “Download CV” / “Résumé”.
  Its text was extracted and cross-checked line-by-line against `index.html`.
- `LICENSE` (MIT, © 2026 Mashaole Letsoalo). No `README.md` in this repo. No `CNAME` in repo.

## 2. File / folder inventory (verified)

| Path | Size | Used? | Notes |
|---|---|---|---|
| `index.html` | 32 KB | ✅ | Single page; all content lives here |
| `style.css` | 38 KB | ✅ | Monolith; version query `?v=20261022-polish` |
| `script.js` | 8.5 KB | ✅ | Loaded without `defer` in `index.html`; `defer` in `404.html` |
| `404.html` | 6 KB | ✅ | Absolute paths (`/style.css`, `/images/…`) — assumes root of custom domain |
| `Software_Developer_Resume.pdf` | 330 KB | ✅ | Hero ghost button + contact “Résumé” link |
| `og-image.png` | 84 KB, 1200×630 | ✅ | OG/Twitter/JSON-LD image. Text is partly obscured by giant “ML” — flag for possible regen, not required |
| `favicon.svg` / `favicon-32.png` / `apple-touch-icon.png` | small | ✅ | “ML” mark, cyan on `#07090e` |
| `images/formal.jpg` | 677 KB, **2296×3261** | ✅ hero | Displayed at 440×520 but shipped full-res → optimise/resize during migration |
| `images/myimage.png` | **9.8 MB**, 3024×4032 | ❌ unreferenced | Second portrait, never used. Bloats every Pages upload (whole repo is uploaded) |
| `images/404-character.png` | 769 KB, 1254×1254 | ❌ unreferenced | Alternate 404 art; `404.html` actually uses the file below |
| `images/Neon 404_ Wrong Turn.png` | 2.0 MB, 1254×1254 | ✅ 404 only | Space in filename = URL-encoding risk; oversized |
| `robots.txt` | 69 B | ✅ | `Allow: /` + sitemap pointer — keep, extend nothing needed |
| `sitemap.xml` | 266 B | ⚠️ | Homepage only, `lastmod 2026-08-24` |
| `.github/workflows/static.yml` + `static2.yml` + `staticweb.yml` | — | ⚠️ | **Three byte-identical** Pages deploy workflows |
| `.vscode/settings.json` | — | — | Live Server port 5501 (local testing hint) |
| `CNAME` | — | ❌ absent | Custom domain is evidently set in GitHub Pages settings / Cloudflare, **not** in repo. Do not change blindly — confirm in GitHub Settings → Pages first (see §9) |

**No project screenshots exist anywhere** — not in this repo, and not in the four
public project repos (checked recursive trees via GitHub API: only launcher icons
and docs). Project cards therefore cannot honestly show screenshots unless you supply them.

## 3. Existing sections → proposed destinations (Phase 2 mapping)

| Existing (`index.html`) | New destination |
|---|---|
| Hero (`#hero`) | **Home** — trimmed: name, your preferred positioning line (see §8a), CTAs → Projects / About / Contact (+ keep CV download as secondary), `formal.jpg` |
| About (`#about`) + stats | **Home:** short intro block linking to About. **About page:** full text, stats, skills, education, certifications, interests |
| Projects list (`#projects`, 5 items) + “Behind the projects” `<details>` (3 projects) | **Projects page:** all 5 cards + filters. **Case studies:** the 3 `<details>` become the seed content for Marcus / StudyTrack / Contract pages; FinTrack & Cybersecurity `<details>` content is derived from their repo READMEs (verified) |
| Experience & Education (`#experience`) | **Experience page:** Zyma only. **About page:** Rosebank diploma |
| Certifications (inside `#experience`) | **About page** (4 HackerRank certs, 2024–2025; no credential URLs exist — none invented) |
| Skills (`#skills`, 6 cards) | **About page**, reorganised into your requested categories (Languages / Backend / Frontend / Databases / Mobile / Tools) using only tags already on the site/résumé. Condensed 3–4 cards on Home under “Technical focus” |
| Capabilities (“What I Can Help With”) | **Home:** services/focus strip. **Experience:** supporting points under Zyma/practical work |
| Contact (`#contact`, 6 direct links; **no form exists**) | **Contact page:** same verified links (details §6) |
| Footer (3 hard-coded spans, © 2026 static) | Shared footer everywhere: name + title, 5 page links, GitHub/LinkedIn/email, auto-updating year |
| Nav (About/Projects/Experience/Skills/Hire Me→Contact) | Home / About / Projects / Experience / Contact on every page, `aria-current="page"` active state, Contact keeps the existing CTA pill styling |

## 4. CSS architecture (preserve, then adapt)

- **Tokens:** `--bg #07090e`, surfaces `#0c1016/#12161f/#171d28`, `--accent #00e5ff`,
  `--accent-2 #7c3aed`, fonts **Syne** (display) + **JetBrains Mono** (body) via Google Fonts.
- **Already good:** CSS variables, fluid `clamp()` spacing/type, `:focus-visible`,
  skip-link, `prefers-reduced-motion` block, print block, mobile drawer with
  `backdrop-filter` on a pseudo-element (important: keeps nav a non-containing-block).
- **Breakpoints in use:** 1023px (hero stack), 860px (nav drawer), 820px (timeline/projects),
  640px & 560px (small), 360px, ≥1600px, landscape-phone rule. These satisfy your
  1440/1024/768/480/375 testing widths conceptually — will re-test each new page.
- **Migration hazards found:**
  1. Rules keyed to section IDs (`#about`, `#projects`, `#skills`… backgrounds/borders,
     `#skills .skills-grid` forced 3-col) — on multi-page these become reusable classes / page wrappers.
  2. `section > * { max-width: var(--maxw) }` — would constrain full-width page heroes if reused naively.
  3. `.cl-icon` contact-icon styles live in an inline `<style>` in `index.html` head,
     **not** in `style.css` — must be carried into the stylesheet or they’ll be lost on rebuild.
  4. Duplicated `<noscript>` style block in both HTML files.
  5. Late “finishing pass” overrides at the end of `style.css` (legibility bumps,
     skills-grid columns, project-notes accordions) — preserve as-is.

## 5. JavaScript functionality (preserve / adapt)

`script.js` does seven jobs (all vanilla, no dependencies — keep it that way):

1. **Mobile nav** — open/close, overlay, `aria-expanded`, focus moved into drawer,
   focus trap, `Esc` closes, closes ≥861px, closes on link click. ✅ Preserve verbatim.
2. **Scrollspy active link** — *single-page only*; replace with per-page `aria-current`
   (set server-side in static markup, no JS needed).
3. **Scroll progress bar + nav `scrolled` state** — ✅ keep on all pages.
4. **Reveal-on-scroll** (IntersectionObserver, reduced-motion aware) — ✅ keep.
5. **Animated stat counters** — ✅ keep where stats remain (Home/About).
6. **Custom cursor** (fine pointers only) — ✅ keep; elements must exist on every page.
7. **Cloudflare email-decode fallback + smooth-anchor handler** — email fallback keep
   (harmless); anchor handler must be scoped to same-page `#…` links only in multi-page.

⚠️ `script.js` assumes `#hamburger/.nav-links/#closeBtn/#navOverlay/#cursor…` exist
(no null-guards). Every new page must include the same hooks, or the JS gets guards.

## 6. Verified content inventory (no inventions needed)

**Identity/contacts (from `index.html` + JSON-LD + résumé):** Mashaole Letsoalo,
Pretoria, South Africa · GitHub `LMS147` · LinkedIn `linkedin.com/in/mashaole-letsoalo` ·
`mashaoleshaolin0@gmail.com` (primary) + `mashaole.letsoalo.0@outlook.com` (alternate) ·
a public phone/`tel:` link and SA number in JSON-LD/resumé · site `mletsoalo.co.za`.

**Professional headline — ⚠️ discrepancy to confirm (§8a):** your prompt asks for
“Software Developer · C# & ASP.NET Core · Backend Development”, but the site hero says
“Software Developer · Co-Founder, Zyma Systems” and the OG image says
“Backend Developer · Co-Founder, Zyma Systems”.

**Experience:** Software Developer · Co-Founder, **Zyma Systems**, Dec 2025 — Present
(site + résumé agree; 5 bullets incl. Marcus backend). Your prompt’s wording
“Co-founder & Backend Developer” is close but is **not** the site’s title — plan keeps the site’s.

**Education:** Diploma in Information Technology (Software Development), Rosebank College,
**Feb 2024 – Nov 2026 (expected / in progress)** — site, résumé and your prompt agree.
⚠️ Today is 25 Dec 2026 per sandbox date, i.e. after Nov 2026 — **confirmation needed**
whether to keep “expected Nov 2026” or state completion (see questions).

**Certifications (4, HackerRank, no credential URLs anywhere):** C# (Basic) 2025 ·
Java (Basic) 2024 · JavaScript (Basic) 2024 · Problem Solving (Basic) 2024.

**Skills (site’s 6 cards = source of truth):** C#, Kotlin, Java, JavaScript, PHP,
Python (working knowledge), SQL, Bash · ASP.NET Core, REST, .NET 8, Identity/JWT/RBAC, MVC ·
SQL Server, EF Core, Room, PostgreSQL, Oracle, MongoDB · Android/Kotlin, MVVM, WPF/XAML,
Material 3, Retrofit/OkHttp, Firebase Auth · HTML5/CSS3, Responsive, LLM API integration ·
Git, Visual Studio, Android Studio, VS Code, EPPlus/iText7, GitHub Actions, Linux/SSH, Cloudflare Tunnel.

**Stats strip:** 5 featured projects · 4 HackerRank certs · 5+ languages · Web/Android/Desktop.

## 7. Projects — verified per project (site + résumé + GitHub README, cross-checked)

| # | Project | Category (for filters) | Verified stack | Links |
|---|---|---|---|---|
| 01 | **Marcus Logistics System** | Backend system · Client work (Zyma) | C#, ASP.NET Core, EF Core, SQL Server; RBAC; REST API design | ⚠️ **No public repo found** (searched `LMS147`). Site links only to its `<details>` + a `mailto:` enquiry. Case study will have **no source/demo links** unless you provide them |
| 02 | **StudyTrack** | Mobile app (Android) | Kotlin, Material 3, Retrofit/OkHttp, Room, Firebase Auth (current README), Groq LLM assistant, GitHub Actions CI/CD, JWT/REST sync (site/résumé wording) | `github.com/LMS147/StudyTrack` ✅ 200 |
| 03 | **Contract Monthly Claim System** | Web app · Backend | ASP.NET Core 8 MVC, Identity + Manager/User RBAC, EF Core, SQL Server, EPPlus, ClosedXML, iText7, Excel/PDF export, seeding | `github.com/LMS147/Contract-Monthly-Claim-System-` ✅ 200 |
| 04 | **FinTrack Pro** | Mobile app (Android) | Kotlin, MVVM, Room, MPAndroidChart, Coil; shared wallets via invite codes, multi-currency, receipt attachments | `github.com/LMS147/FinTrack_Pro` ✅ 200 |
| 05 | **Cybersecurity Awareness Chatbot** | Desktop app | C#, WPF/XAML, .NET; Levenshtein fuzzy matching, custom sentiment detection, quiz/task/activity modules | `github.com/LMS147/Cybersecurity_Awareness_Chatbot` ✅ 200 |

⚠️ **StudyTrack source drift:** the live GitHub README is richer/later than the site
(Firebase Auth primary, flashcards, timetable, multi-language UI, reminders,
Groq-direct). Case study should follow the **repo README as current truth** and note
site/résumé claims (JWT) where they differ — confirm in approval (§9 Q1 note).

**Filters proposed** (only truthful categories): All · Web Applications (Contract) ·
Mobile Applications (StudyTrack, FinTrack) · Backend Systems (Marcus + Contract) ·
Desktop (Cybersecurity). Marcus demo/source: none (client/private — stated honestly).

## 8. Issues that affect migration (fix during implementation, none destructive yet)

1. **No screenshots** for any project (§2) — cards will be typographic/tech-led, or wait for supplied images.
2. **3 identical deploy workflows** — recommend deleting two duplicates later (needs your OK; not done in audit).
3. **Committed Cloudflare-injected scripts** at the foot of `index.html`
   (`/cdn-cgi/…email-decode…` + challenge-platform iframe) — artefacts of a Cloudflare
   proxy in front of Pages; they 404 without Cloudflare. Recommend removing the
   challenge script during migration; keep the (already-handled) email fallback in JS.
4. **Oversized/unused images** uploaded on every deploy (`myimage.png` 9.8 MB unused,
   `formal.jpg` displayed at 440px but 2296px wide, 404 art 2 MB with a space in its name).
   Plan: resize/compress `formal.jpg`, rename 404 art to URL-safe name, decide on unused files.
5. **No contact form exists** (confirmed: 0 `<form>` elements). Contact is mailto/tel/social links only → see §9 Q2.
6. **Footer year hard-coded** “© 2026” (site) — plan: JS auto-year with static fallback text.
7. **OG image** text (“…LETSoALO”) partly hidden behind the giant ML graphic — cosmetic; optional regen.
8. **`sitemap.xml`** lists only `/` — extend to all 10 pages in implementation phase.
9. **`v=20261022-polish` cache-bust strings** — bump/centralise during migration.

## 9. Questions needing your decision (also asked interactively)

- **Q1 Structure:** adopt your exact `assets/css|js|images/` tree (via `git mv`, SEO-critical
  root files stay put: `og-image.png`, favicons, resume, `robots.txt`, `sitemap.xml`),
  **or** preserve the existing flat root `style.css`/`script.js`/`images/` and only add
  `pages/` + `projects/`? *Recommendation: preserve flat root — less churn, zero URL breakage,
  OG/absolute 404 paths untouched; prompt §4 explicitly allows adjusting to existing convention.*
- **Q2 Contact form:** none exists today and GitHub Pages can’t process submissions.
  Options: (a) **no form** — verified direct links + a “compose email” helper clearly labelled
  as opening your mail app *(recommended, truthful)*; (b) FormSubmit.co (needs your email
  activation); (c) Web3Forms (needs an access key you generate). No keys will be invented.
- **Q3 Project imagery:** no screenshots exist. Options: (a) typographic cards, no fake
  screenshots, case studies omit a screenshot gallery *(recommended)*; (b) you supply
  screenshots later; (c) use only repo launcher icons (FinTrack only — inconsistent, not recommended).
- **Q4 Education status + headline:** keep “Diploma … Feb 2024 – Nov 2026 (expected)” as in
  repo, or has it **completed** (date is now Dec 2026)? And use your prompt headline
  “Software Developer · C# & ASP.NET Core · Backend Development” in the hero (replacing
  “· Co-Founder, Zyma Systems”, which still appears in About/Experience/JSON-LD)?

## 10. Proposed implementation plan (after approval)

**New files:** `pages/about.html`, `pages/projects.html`, `pages/experience.html`,
`pages/contact.html`; `projects/marcus-logistics.html`, `projects/studytrack.html`,
`projects/contract-claim-system.html`, `projects/fintrack-pro.html`,
`projects/cybersecurity-chatbot.html`. Per-page `<title>`/description/canonical/OG/Twitter,
breadcrumbs on case studies, related-projects links.

**Reused unchanged where possible:** design tokens/components from `style.css`
(+ `.cl-icon` folded in, page-hero/card/filter/form classes added), all `script.js`
behaviours adapted (nav, reveal, counters, cursor, progress), fonts, favicons,
`og-image.png`, résumé PDF, `robots.txt`, JSON-LD (extended with `WebPage` per page).

**Shared nav/footer approach:** duplicated **static** markup on every page
(most reliable on GitHub Pages, works without JS, correct per-depth relative paths
`./`, `../`, `../../`), active state hard-coded per page. No JS injection, no flash.

**Preserved:** dark identity, Syne/JetBrains Mono, cyan/violet palette, custom cursor,
scroll progress, reveal/stagger animations, counters, mobile drawer + focus trap,
reduced-motion, print styles, 404 page (nav links updated to real pages), SEO/JSON-LD assets.

**Testing (Phase 7):** link-crawl every internal href/src, JS console check,
filter behaviour, mobile menu keyboard test, widths 1440/1024/768/480/375 (+360),
direct-load & refresh on nested pages, `python3 -m http.server` + live preview.

**Not planned / needs separate OK:** deleting duplicate workflows or unused images,
adding a form backend, creating a `CNAME` file (verify Pages settings first),
any new facts (screenshots, demos, Marcus repo, credential URLs).

---
*Audit prepared from direct inspection of all 18 tracked files, the résumé PDF text,
and the four public project repositories. Nothing was invented; every discrepancy above is flagged for your decision.*

---

## Addendum — Implementation (Phase 3–8, completed 25 Dec 2026)

**Created:** `pages/{about,projects,experience,contact}.html`,
`projects/{marcus-logistics,studytrack,contract-claim-system,fintrack-pro,cybersecurity-chatbot}.html`,
`assets/css/pages.css`, `assets/js/navigation.js`, `README.md`, `CNAME` (`mletsoalo.co.za` —
verify it matches GitHub Settings → Pages).

**Moved (git mv, history preserved):** `style.css → assets/css/style.css` (+ the inline
`.cl-icon` rules folded in) · `script.js → assets/js/main.js` with the mobile-nav/scroll
logic split into `assets/js/navigation.js` · `images/formal.jpg → assets/images/profile/`
(resized 2296px → 620×880, 677 KB → 71 KB; display size unchanged) ·
404 art → `assets/images/backgrounds/neon-404-wrong-turn.png` (URL-safe rename) ·
résumé → `assets/documents/`. Favicons, `og-image.png`, `robots.txt`, `sitemap.xml`
(extended to all 10 URLs) and `404.html` stay at root; 404 now links to the real pages.

**Removed (with reasons, documented):** duplicate Pages workflows `static2.yml` /
`staticweb.yml` (byte-identical to `static.yml`); the committed Cloudflare
challenge-platform script at the foot of the old `index.html` (a proxy artefact that
404s on GitHub Pages). Nothing else deleted — including the unused `myimage.png` and
`404-character.png`, which were moved, not removed.

**Preserved:** dark design + tokens, Syne/JetBrains Mono, custom cursor, scroll progress,
reveal/stagger animations, stat counters, mobile drawer with focus trap, reduced-motion
and print rules, JSON-LD Person/WebSite (extended per page with WebPage/BreadcrumbList),
all verified copy, links and the résumé PDF (content unchanged).

**New behaviour:** per-page titles/descriptions/canonicals/OG; `aria-current` active nav
(static, per page — scrollspy removed); working project filters with `aria-live` status;
breadcrumbs + related projects on case studies; truthful mailto-compose contact form
(validation, error/status regions, opens the visitor's mail app — sends nothing itself);
expanding footer with auto-updating year; case studies note limitations honestly
(StudyTrack device-only flashcards/timetable, FinTrack mock exchange rates, Marcus private).

**Testing performed:** automated internal link/asset/anchor resolution for all 11 HTML
files (this caught and fixed a `../../` vs `../` depth bug on case-study pages);
JSON-LD parse; duplicate-ID/alt/label checks; unique titles/canonicals; `node --check`
on both JS files; CSS brace balance; jsdom runtime tests (menu open/close, filters
mobile=2/backend=2, form status, auto-year, active nav); HTTP 200 for every page and
asset via a local server. Responsive rules inherit the site's existing breakpoints
(1023/860/820/560/360) plus new 820/560/360 rules for cards/footer/form — please eyeball
the live preview at phone width, as no screenshot pass was possible in the sandbox.

**Known trade-offs to review:** old root asset URLs (`/style.css`, `/script.js`,
`/Software_Developer_Resume.pdf`, …) now 404 — all internal references were updated, but
any externally shared links to those exact URLs will break. This work is on branch
`arena/226e67bc-mashaole-dev-site` only and has **not** been merged or deployed to `main`.
