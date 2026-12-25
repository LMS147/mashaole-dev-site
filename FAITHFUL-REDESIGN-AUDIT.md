# Faithful Reference Redesign — Phase 1 Analysis & Phase 2 Plan

**Revised instruction (supersedes the previous layout-only pass, PR #9 `2c6e738`, now merged):**
reproduce the supplied reference design as closely as possible — layout, components, typography,
spacing, responsive behaviour, animations **and** colour scheme — **retaining the existing primary
brand colour** as the foundation. All written content, links, images and functionality preserved.
Static HTML/CSS/JS on GitHub Pages; no backend. **Status: plan only — no site files modified.**

Baseline: branch `arena/226e67bc-mashaole-dev-site` @ `2c6e738` (fully merged to `main` via PR #9, `f6e9df0`).

---

## Phase 1 — Analysis

### 1.1 Reference design system (extracted from the supplied desktop + mobile code)

- **Container/spacing:** `max-w-6xl` (1152px), page padding 24px (16px mobile); section padding
  64px (32px mobile); spacing scale 4/8/16/24/32; radius 4/8/12/999px.
- **Type scale:** display 56/60 → 32/36 mobile (Syne 800); headline 36/42 → 28/32 (Syne 700);
  title-lg 20/26, title-md 16; body-lg 16/26, body 14/20⁻²²; labels 13px / 12px uppercase.
  Families: Syne (display/headline), Montserrat (titles/body), Source Code Pro (labels).
- **Breakpoints:** `md`=768px (nav shows links, 2-col grids), `lg`=1024px (hero 7/5, timeline
  4/8, contact 5/7, about 7/5). Mobile files repeat the same layouts stacked, single-column,
  hamburger + dropdown drawer (`hidden` toggle), 2-col hero CTA grid, `aspect-[4/3]` portrait.
- **Components:** flat cards (8px radius, 1px `#2C303D` border, container-lowest/low/standard
  surface fills, hover: border→primary + fill→next surface); pills (secondary-container fill);
  chips (container-high fill); primary button (solid primary, white text, hover→secondary),
  secondary button (container-low fill + outline-variant border, hover→primary border/text);
  inputs (lowest fill, outline-variant border, focus primary border+ring); status pill with dot;
  metadata `dl` strips; check-circle timeline bullets; Material Symbols icons throughout.
- **Chrome/UX:** sticky solid header (no blur/glow), standard cursor, **no** hero glows/grid,
  **no** scroll-reveal/counters/custom cursor, transitions 150ms (state) / 250ms (surface),
  cubic-bezier(0.2,0,0,1); hover arrow slide on interactive cards.
- **Reference JS behaviours:** menu toggle (`hidden` + aria-expanded), project filters
  (`hidden` attribute + `aria-pressed` + live status text), contact form validation →
  mailto-compose with error/status regions (ours already matches this behaviour; wording of the
  filter status in the reference differs — existing wording is preserved per content rule).

### 1.2 Existing site inventory (what changes / what carries over)

- **Primary brand colour:** `--accent: #00e5ff` (token in `style.css`; hard-coded companions
  `#52f0ff` gradient end, `#04070c` text-on-cyan). **Retained exactly** — see §2 mapping.
- Tokens today: bg `#07090e`, surfaces `#0c1016/#12161f/#171d28`, ink `#eef1f7`, ink-2 `#a8b0c0`,
  muted `#9aa6b9`, accent-2 `#7c3aed`, translucent white lines. Fonts Syne + JetBrains Mono.
  PR #9 already adopted reference container (1152px), grids (hero 7/5, about 7/5, contact 5/7,
  timeline 1fr/2fr, footer 6/3/3), dropdown mobile nav, rectangular portrait, large featured cards.
- **Non-reference chrome present today** (presentation only): hero glow/grid layers, outlined +
  blinking name treatments, scroll cue, custom cursor + cursor:none, scroll-reveal animations,
  animated counters, blurred/shrinking fixed header, purple gradients. Faithful pass removes/
  restyles these to the reference's flat treatment (see §2.3). The scroll-cue link text (“scroll”)
  is the single intentional text removal — flagged for your approval in Q1.
- **No reference supplied for:** case-study pages and 404 — the same design system (tokens,
  header/footer, headings, meta grid, buttons, cards) will be applied to them for consistency.
  (404 keeps its own illustration/content; its inline styles move to the token system.)

### 1.3 Files requiring modification (Phase 3)

`assets/css/style.css` (tokens + all components), `assets/css/pages.css` (page heroes, cards,
filters, case meta, form, footer), `assets/js/main.js` (remove cursor/reveal/counters; keep
filters/form/year), `assets/js/navigation.js` (keep logic; header becomes sticky, `scrolled`
class becomes visually inert), all 13 HTML files (font links if approved, icon spans if approved,
decor-layer removal, cache-version bump; **no text-node changes** except the flagged scroll cue),
generator/checker only if featured-card markup must change for icons (text/classes preserved).

---

## Phase 2 — Implementation plan

**Confirmations:** (1) Existing written content remains unchanged — verified by before/after
visible-text diff per page (sole exception: scroll-cue removal if you approve Q1 as planned).
(2) Primary brand colour `#00e5ff` retained as `--accent` and substituted wherever the reference
uses its primary `#2563EB`. (3) Supplied code followed as closely as the static stack allows —
exact tokens/spacing/type/component styles, not an interpretation. (4) Functionality preserved:
real links/URLs/assets, filters, mailto form, menu focus-trap/Escape/aria, SEO meta/JSON-LD.

### 2.1 Colour mapping (reference → this site)

| Role | Reference | New value |
|---|---|---|
| `--bg` / page | `#07090E` | `#07090E` (already identical) |
| `--surface` (low) | `#10131C` | `#10131C` |
| `--surface-2` (standard) | `#171B28` | `#171B28` |
| `--surface-3` (high/chips) | `#222634` | `#222634` |
| `--ink` / `--ink-2` / `--muted` | `#E2E2EA` / `#C3C6D7` / `#8D90A0` | reference values |
| `--line` / `--line-2` | `#2C303D` / `#434655` | reference values (solid borders) |
| `--accent` (primary roles) | `#2563EB` | **`#00E5FF` — existing brand, unchanged** |
| Pill fill/text | `#182D63` / `#DBE1FF` | reference values (dot → `#00E5FF`) |
| Error | `#93000A` fill, `#FFB4AB` text/border | reference values |
| `--accent-2` | secondary `#618BFF` / tertiary `#8CA8FF` | **Q4 decision** (default: `#618BFF`, purple retired) |

Button contrast note: white on `#2563EB` (reference) becomes near-black `#04070C` on brand cyan
(white on `#00E5FF` fails contrast) — the existing text-on-cyan value is reused; hover = existing
`#52F0FF`. Focus outlines, link hovers, active states, icon accents → `--accent`.

### 2.2 Approach & components

Translate the reference system into the existing CSS architecture (same class names/content
hooks): sticky solid header with container inner; reference hero (badge, name, role, intro,
buttons, meta strip — flat, no decor layers); large featured cards, project cards, skill/fact/
cert/feature cards, timeline check-bullets, contact channel rows + composer, footer — all with
reference fills/borders/radius/padding/hover (150/250ms ease-out). Breakpoints harmonised to
768/1024 (existing 820/860 rules folded in; drawer ≤767…). Case pages + 404 inherit the system.
`project-data.json` rendering unchanged, so classification consistency checker must still pass.

### 2.3 Chrome/JS alignment to reference

Remove: hero glow/grid layers, text-stroke/blink name effects (text unchanged), custom cursor,
reveal-on-scroll, animated counters, header blur/shrink styling. Keep: menu logic (+focus trap),
filters, form validation/mailto, auto-year, dropdown behaviour. Scroll-cue anchor removed
(flagged above). Fonts/icons per Q2/Q3.

### 2.4 Verification (Phase 4)

Visible-text diff (identical except approved scroll-cue), `--accent` value check + no `#2563EB`
anywhere, consistency checker, link/asset crawl, JS syntax + jsdom runtime tests, HTTP 200s,
overflow/layout eyeball in preview at 360/768/1024/1440px, console-error check. Commit locally;
**push/PR only after your review**; nothing to `main` until you approve merging.

### Decisions needed
- **Q1 Approach:** CSS-translation of the reference system (recommended; visually faithful,
  stack preserved) vs literal Tailwind-CDN copy of the supplied HTML.
- **Q2 Fonts:** adopt Montserrat + Source Code Pro (reference) vs keep JetBrains Mono body/labels.
- **Q3 Icons:** adopt Material Symbols font (reference) vs keep existing inline-SVG/icon equivalents.
- **Q4 Secondary accent:** reference `#618BFF` replaces purple `#7C3AED` (recommended) vs keep purple.
