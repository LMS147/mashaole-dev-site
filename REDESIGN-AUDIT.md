# Layout Redesign — Phase 1 Audit & Phase 2 Design Plan

**Scope (user instruction):** layout, structure and responsiveness ONLY, modelled on the supplied
reference code (desktop + mobile variants for Home, About, Projects, Experience, Contact).
**Frozen:** all content verbatim, all existing colour values, branding/professional identity,
existing functionality, static HTML/CSS/JS stack on GitHub Pages.
**Status:** audit + plan only. **No portfolio files modified.** Implementation waits for approval.
Baseline: branch `arena/226e67bc-mashaole-dev-site` @ `9ee0ac8` (PR #8 open; `main` live at `bc202f8`).

---

## Phase 1 — Audit

### 1.1 Existing site (what must be preserved)

**Colour tokens — `assets/css/style.css` `:root` (exact values, will not change):**

| Token | Value | | Token | Value |
|---|---|---|---|---|
| `--bg` | `#07090e` | | `--ink-2` | `#a8b0c0` |
| `--surface` | `#0c1016` | | `--muted` | `#9aa6b9` |
| `--surface-2` | `#12161f` | | `--accent` | `#00e5ff` |
| `--surface-3` | `#171d28` | | `--accent-2` | `#7c3aed` |
| `--ink` | `#eef1f7` | | `--line` / `--line-2` | `rgba(255,255,255,.08/.14)` |

Fonts: Syne (display) + JetBrains Mono (body/labels). Radius 14px/6px. `--maxw: 1280px`,
fluid gutter `clamp(1.25rem,5vw,4rem)`, section padding `clamp(4.5rem,10vw,8rem)`.
Breakpoints in use: 1023 / 860 (nav drawer) / 820 / 640 / 560 / 360, plus reduced-motion/print.
JS: `assets/js/navigation.js` (drawer, focus trap, scroll state), `assets/js/main.js`
(reveal, counters, filters, contact mailto-compose, year). Project fragments are generated
from `project-data.json` by `tools/build_project_fragments.py` and verified by
`tools/check_project_consistency.py` — any markup change to cards must update both.

Pages: Home, About, Projects, Experience, Contact + 7 case studies + 404.

### 1.2 Supplied reference — structural patterns extracted (layout only)

Tokens (Tailwind config): container `max-w-6xl` (1152px) with 24px side padding; spacing
scale 4/8/16/24/32px; section padding 64px; type scale display 56/60 (mobile 32/36), headline
36/42 (28/32), title-lg 20, body 14–16, labels 12–13; card radius 8px; breakpoints
`md`=768px, `lg`=1024px. Page patterns:

- **Header:** full-width bar, container inside; logo left, links right, Contact as filled
  button; hamburger ≤768px toggling a full-width dropdown panel under the header.
- **Hero (desktop):** 12-col grid — text column 7 / portrait column 5; status badge, huge
  name, role line, intro, primary+secondary buttons, then a 3-item metadata strip (`dl`)
  under a top border. **Mobile:** single column; buttons in a 2-col grid; portrait
  (rectangular, aspect 3/4) after buttons; metadata as stacked label/value rows.
- **Featured projects:** full-width stacked large cards (title + category pill + attribution
  line, description, tech chips + “Read Case Study” footer row). Mobile: same cards stacked,
  attribution under title.
- **Projects page:** heading block, then filter bar (status text right-aligned on desktop)
  above a 2-col card grid (`md`), 1-col mobile; cards equal-height, footer row splits
  Case Study / GitHub links.
- **About:** 7/5 two-column (narrative / 2×2 metric tiles + note bar); skills grid
  1-col → 2-col (`md`) → 3-col (`lg`); education/certifications side-by-side (`lg`) → stacked.
- **Experience:** timeline card as 4/8 grid (status/date/place rail left, role + check-list
  right) → stacked mobile; “Projects at Zyma” cards 3-col (`lg`) → stacked mobile.
- **Contact:** 5/7 split (direct-channel cards left, composer form right) → stacked mobile.
- **Footer:** 6/3/3 columns (`md`) + bottom status bar; mobile stacked with 2-col link groups.

### 1.3 What will deliberately NOT be adopted from the reference

Per your instructions and the existing-architecture constraint:

1. **Reference colours** (`#2563EB`, `#618BFF`, surface blues…) — ignored entirely; your tokens above stay.
2. **Tailwind CDN + inline per-page scripts** — not introduced. Principles are translated into
   the existing `style.css`/`pages.css` + `navigation.js`/`main.js`. (CDN Tailwind also risks
   FOUC/offline breakage and contradicts “no unnecessary change to technology stack”.)
3. **Separate mobile HTML files** (e.g. `PortfolioHomeMobile.html`) — not adopted; one responsive
   HTML file per page, mobile layout via CSS. (Duplicated pages would double maintenance and
   would break the `project-data.json` single-source generation.)
4. **Reference fonts/icons** (Montserrat, Source Code Pro, Material Symbols) — recommended to
   keep Syne + JetBrains Mono + existing inline SVG icons; only the *hierarchy scale/spacing*
   is adopted. (Decision point Q4 below if you want otherwise.)
5. **Placeholder/broken reference links** — cards’ `href="#projects"`, `../portfolio-home/…`
   paths, résumé button pointing at `#contact`, and the external `lh3.googleusercontent.com`
   portrait URL are **not** copied. All existing real links, case-study URLs and the existing
   portrait asset (`assets/images/profile/formal.jpg`) stay exactly as they are.

### 1.4 Reference content deviations — reported, left untouched (your §2 rule)

The supplied code’s *wording* differs from the live site in places. None of it will be copied;
flagged here for your separate review only:

- Headings/phrasing: “Featured Production Systems”, “Production systems built and deployed for
  operational teams…”, “I architect and deliver… built for reliability”, shortened Experience
  timeline bullets (“Delivered the Marcus Logistics REST API, FHGM…”), shortened contribution texts.
- Classification drift vs canonical (`project-data.json`): badge “Logistics Management /
  Logistics System” vs canonical **Logistics Management System**; FHGM tech “.NET 10 · MVC &
  Web API” / “ASP.NET Core” variants vs canonical list; Tholulwazi tech omitting ASP.NET Core MVC
  in some cards; attribution shortened to “Zyma Systems (Pty) Ltd” / “His Grace Ministries ·
  Zyma Systems” vs canonical “Developed through/for … through Zyma Systems (Pty) Ltd”.

---

## Phase 2 — Design plan (layout/structure/responsiveness only)

**Confirmation:** No content will be changed (headings, paragraphs, names, categories,
attributions, skills, links, button labels — verbatim, verified by before/after text-diff).
No colour values will be changed (`:root` tokens byte-identical). Only layout, structure and
responsive presentation change. No new sections/features/content, no backend, no new frameworks.

**Translation method:** reference spacing/type-scale/grid principles → existing CSS custom
properties and classes; existing HTML wrappers adjusted only where structure requires
(e.g. grid containers); generator templates + consistency checker updated in lockstep if
card markup changes; existing JS behaviour/accessibility (focus trap, aria, filters, form)
preserved.

Per page:
- **Global:** container → 1152px max-width, 24px gutters, 64px section rhythm (fluid-clamped);
  type hierarchy adopts reference sizes/line-heights in existing fonts; sticky header bar with
  container inner, Contact as filled button (existing colours); footer 6/3/3 → stacked/2-col mobile.
- **Mobile nav:** full-width dropdown panel under header (reference pattern) ≤768–860px,
  keeping existing focus-trap/Escape/aria behaviour. *(Alt: keep current side drawer — Q2.)*
- **Home hero:** 7/5 grid ≥1024px; mobile stacked with 2-col CTA row, portrait, then metadata
  rows; metadata strip becomes 3-col `dl` ≥1024px. Portrait: existing image file, rectangular
  4:3/3:4 frame per reference (no new caption text added). *(Circular frame alternative — Q3.)*
- **Home featured:** large stacked cards per reference (title+pill, attribution line, description,
  tech + case-study footer) generated from `project-data.json` as today. *(Alt: restyle existing
  compact rows only — Q1.)*
- **Projects:** filter bar + status row; explicit 2-col grid ≥768px, 1-col below; equal-height
  cards; button labels stay full-length on mobile too (no shortening — content rule).
- **About:** 7/5 ≥1024px with 2×2 metrics; skills 1→2→3 cols; education/certs 2-col ≥1024px.
- **Experience:** timeline 4/8 ≥1024px → stacked; Zyma cards 3-col ≥1024px → stacked.
- **Contact:** 5/7 ≥1024px (channels | form) → stacked, form last on mobile as in reference.
- **Case studies:** no reference supplied — inherit only global container/header/footer/type
  rhythm; content, metas and generated related-cards unchanged.

**Verification (Phase 4, after approval):** visible-text diff per page (must be identical);
`:root` colour-token diff (must be identical); link/asset crawl; `check_project_consistency.py`;
JS syntax + runtime tests; HTTP 200s; overflow checks at 360/768/820/1024/1280px; console-error
check. Commit on this branch only; **no push to `main`/live until you review and approve**
(note PR #8 classification fix is still open separately).

### Decisions needed from you
- **Q1 Home featured:** large stacked cards (reference) vs keep compact rows, restyled.
- **Q2 Mobile nav:** dropdown panel (reference) vs keep side drawer.
- **Q3 Portrait:** rectangular frame (reference) vs keep current circular frame.
- **Q4 Container+fonts package:** 1152px container + reference type scale in existing fonts
  (recommended) vs keep 1280px container (fonts unchanged either way unless you ask).

---

## Addendum — Implementation & Verification (Phase 3–5, 25 Dec 2026)

**Approved decisions applied:** large stacked featured cards · dropdown mobile nav ·
rectangular portrait + 1152px container · reference type scale in existing fonts
(Syne + JetBrains Mono kept; no Tailwind, no Material Symbols, no separate mobile pages).

**Files modified:** `assets/css/style.css`, `assets/css/pages.css`,
`pages/projects.html` (filter-status element moved inside the filter bar — same text/order),
all 13 HTML files (CSS cache-version bump `?v=20261225-layout`; no-JS nav fallback opacity).
`project-data.json`, generator and checker unchanged (featured markup classes preserved).

**Layout changes:** container 1280→1152px, gutter/section rhythm to reference scale;
header content aligned to container (full-bleed blurred bar kept); mobile nav = dropdown
panel under header (same JS toggle/focus-trap/Escape/overlay); hero 7fr/5fr ≥1024px,
text-first left-aligned stacking ≤1023px, rectangular portrait (3/4, 4/3 ≤640px), 3-col
meta strip → stacked rows, mobile CTA grid (primary full-width + 2 ghost side-by-side);
home featured rows → large stacked cards; projects grid explicit 2-col ≥768px / 1-col below;
about & intro 7fr/5fr ≥1024px; skills 3/2/1-col for every `.skills-grid`; timeline rail
200px→1fr/2fr; Zyma cards 3-col ≥1024px; contact 5fr/7fr ≥1024px; footer 2fr/1fr/1fr (6/3/3);
type scale adopted (display 56px, headlines 36px, titles 20px) in existing fonts.
Deviations from reference (content/architecture rules): full-length filter labels kept on
mobile; hero portrait follows the text block on mobile (DOM order preserved); 3 hero CTAs kept.

**Preservation proof (Phase 4):** visible-text extraction diff vs pre-change snapshot —
**identical on all 13 pages**; `:root` colour-token lines — **identical**;
`check_project_consistency.py` passes; link/asset/anchor/JSON-LD crawl OK (13 files, 1×h1 each);
CSS braces balanced; `node --check` OK; jsdom runtime tests pass (menu toggle/close-on-link,
filters 2/7 + backend 4, aria-pressed, truthful form status, auto-year, active nav);
HTTP 200 for all pages/assets on local preview server. No headless-browser screenshot pass is
available in the sandbox — responsive appearance should be eyeballed in the live preview
(360 / 768 / 1024px widths), particularly the dropdown panel and featured cards.

**GitHub status:** committed locally on `arena/226e67bc-mashaole-dev-site` only.
PR #8 (classification fix) is still open and unmerged; this redesign commit sits on top of it
on the same branch and has **not** been pushed — `main`/live site untouched pending review.
