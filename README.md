# Mashaole Letsoalo — Software Developer Portfolio

A multi-page static portfolio for [mletsoalo.co.za](https://mletsoalo.co.za/), built with
plain HTML, CSS and vanilla JavaScript and deployed to **GitHub Pages** via GitHub Actions.
No backend, database or build step is required at runtime.

**Positioning:** Software Developer · C# & ASP.NET Core · Backend Development

## Structure

```
index.html                  Home (hero, featured projects, intro, focus, contact CTA)
pages/
  about.html                Biography, technical skills, education, certifications, interests
  projects.html             All projects with working category filters
  experience.html           Zyma Systems experience, practical work, capabilities
  contact.html              Verified contact links + email compose form (opens your mail app)
projects/
  marcus-logistics.html     Case study — transportation platform (front-end + Dec 2025 REST API)
  fhgm-administration-portal.html Case study — FHGM church administration & content portal
  tholulwazi-tutoring-portal.html Case study — Tholulwazi multi-role tutoring platform
  studytrack.html           Case study — Android study planner with LLM assistant
  contract-claim-system.html Case study — ASP.NET Core MVC claims system
  fintrack-pro.html         Case study — Android finance tracker
  cybersecurity-chatbot.html Case study — WPF cybersecurity chatbot
assets/
  css/style.css             Design system (tokens, components, animations, responsive rules)
  css/pages.css             Multi-page additions (page heroes, cards, filters, case studies, footer, form)
  js/navigation.js          Mobile drawer nav (focus trap), nav state, scroll progress
  js/main.js                Reveal animations, counters, custom cursor, filters, form helper, auto-year
  images/profile/           Portrait used on the homepage (plus an unused alternate portrait, kept)
  images/backgrounds/       404 illustrations
  documents/Software_Developer_Resume.pdf
404.html                    Custom not-found page (absolute paths; served at any depth)
favicon.svg / favicon-32.png / apple-touch-icon.png / og-image.png   (kept at root for SEO)
robots.txt / sitemap.xml / CNAME (mletsoalo.co.za)
MIGRATION-AUDIT.md          Phase 1 audit & migration plan that produced this structure
```

Shared header/footer markup is duplicated as static HTML on each page (with the correct
relative path prefix per depth and `aria-current="page"` on the active nav item) — the most
reliable approach on GitHub Pages: no JavaScript injection, no flash of missing navigation,
and every page works when opened or refreshed directly.

## Run locally

Any static server works, e.g.:

```bash
python3 -m http.server 5501 --bind 0.0.0.0
# then open http://localhost:5501/
```

(VS Code Live Server is also configured on port 5501 in `.vscode/settings.json`.)

## Deploy

Pushing to `main` triggers `.github/workflows/static.yml`, which uploads the repository
as the GitHub Pages artifact. The custom domain is `mletsoalo.co.za` (see `CNAME` and
GitHub repo Settings → Pages — keep the two in sync).

## Project information — single source of truth

All project names, categories, attributions, descriptions, technology lists and GitHub/case-study
links live in **`project-data.json`** (badge = category; the line under each title = attribution).
After editing it, regenerate the static HTML fragments and verify consistency:

```bash
python3 tools/build_project_fragments.py
python3 tools/check_project_consistency.py
```

The generator writes marked regions in `index.html`, `pages/projects.html`,
`pages/experience.html` and every case page's Related Projects grid, plus the
Category/Attribution/Key Technologies meta on the three Zyma case studies.
Output stays plain static HTML (SEO-friendly, works without JavaScript).

## Notes

- **Contact form:** GitHub Pages cannot process submissions, so the form on the Contact
  page is a truthful *compose* helper — it opens the visitor's own email app with the
  message prefilled. Nothing is sent or stored by this website.
- **Project imagery:** cards are typographic (title, description, tech tags) because no
  project screenshots exist in this repo or the project repos. No fake screenshots or
  demo links are published; Marcus Logistics is private client work and says so.
- **Accessibility:** semantic landmarks, skip link, visible focus, keyboard-operable
  mobile menu with focus trap, labelled form fields, `prefers-reduced-motion` support.
