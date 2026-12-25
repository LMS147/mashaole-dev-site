#!/usr/bin/env python3
"""Regenerate project fragments (homepage rows, Projects cards, Experience
cards, case-study related cards and the 3 Zyma case metas) from the single
source of truth in ../project-data.json.

Output remains committed static HTML — no runtime JS rendering, so the site
stays SEO-friendly and works without JavaScript on GitHub Pages.

Usage:  python3 tools/build_project_fragments.py
Then:   python3 tools/check_project_consistency.py
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "project-data.json").read_text(encoding="utf-8"))
PROJECTS = DATA["projects"]
BY_ID = {p["id"]: p for p in PROJECTS}

def esc(s): return html.escape(str(s), quote=True)

def detail_line(p):
    """Line under the title: attribution for Zyma projects, descriptor otherwise."""
    if p.get("attribution"):
        return f'<p class="card-attribution"><strong>Attribution:</strong> {esc(p["attribution"])}</p>'
    return f'<p class="card-cat">{esc(p["detail"])}</p>'

def tags(p):
    return '<ul class="skill-tags card-tags">' + "".join(
        f'<li class="skill-tag">{esc(t)}</li>' for t in p["technologies"]) + "</ul>"

def card(p, prefix, with_filters=False, contribution=False):
    filters = f' data-categories="{esc(p["filters"])}"' if with_filters else ""
    contrib = ""
    if contribution and p.get("contribution"):
        contrib = f'<p class="card-contrib"><span>My contribution</span>{esc(p["contribution"])}</p>'
    github = ""
    if p.get("githubUrl"):
        github = (f'<a class="card-link card-link--muted" href="{esc(p["githubUrl"])}" '
                  f'target="_blank" rel="noopener">GitHub <span class="material-symbols-outlined" aria-hidden="true">open_in_new</span></a>')
    return f"""<article class="project-card"{filters}>
        <div class="card-top"><span class="card-num">{esc(p['num'])}</span><span class="card-badge">{esc(p['category'])}</span></div>
        <h3 class="card-title">{esc(p['name'])}</h3>
        {detail_line(p)}
        <p class="card-desc">{esc(p['description'])}</p>
        {contrib}
        {tags(p)}
        <div class="card-links">
          <a class="card-link" href="{prefix}{esc(p['caseStudyUrl'])}" aria-label="View the {esc(p['name'])} case study">View Case Study <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
          {github}
        </div>
      </article>"""

def row(p, prefix):
    attribution = ""
    if p.get("attribution"):
        attribution = f'\n        <span class="proj-attribution"><strong>Attribution:</strong> {esc(p["attribution"])}</span>'
    tech = "".join(f"<span>{esc(t)}</span>" for t in p["technologies"])
    return f"""<a href="{prefix}{esc(p['caseStudyUrl'])}" class="project-item" aria-label="Read the {esc(p['name'])} case study">
      <span class="proj-num">{esc(p['num'])}</span>
      <span class="proj-info">
        <span class="proj-title">{esc(p['name'])} <span class="proj-badge">{esc(p['category'])}</span></span>
        <span class="proj-desc">{esc(p['description'])}</span>{attribution}
      </span>
      <span class="proj-tech">{tech}</span>
      <span class="proj-arrow" aria-hidden="true"><span class="material-symbols-outlined">arrow_forward</span></span>
    </a>"""

# ---------- marker handling (insert once, then replace between markers) ----------
def find_container_end(text, content_start):
    """Index of the matching </div> for the <div> whose content starts at content_start-1..."""
    depth = 1
    pos = content_start
    for m in re.finditer(r"<div\b|</div>", text[pos:]):
        if m.group(0).startswith("</"):
            depth -= 1
            if depth == 0:
                return pos + m.start()
        else:
            depth += 1
    raise ValueError("unbalanced divs")

def ensure_markers(path, start_tag, marker):
    text = path.read_text(encoding="utf-8")
    if f"<!-- {marker}:START -->" in text:
        return text
    idx = text.index(start_tag) + len(start_tag)
    end = find_container_end(text, idx)
    text = text[:idx] + f"\n        <!-- {marker}:START -->\n" + text[idx:end] + f"\n        <!-- {marker}:END -->" + text[end:]
    path.write_text(text, encoding="utf-8")
    return text

def replace_region(path, marker, rendered):
    text = path.read_text(encoding="utf-8")
    pat = re.compile(rf"(<!-- {marker}:START -->).*?(<!-- {marker}:END -->)", re.S)
    new, n = pat.subn(lambda m: m.group(1) + "\n" + rendered + "\n        " + m.group(2), text, count=1)
    if n != 1:
        sys.exit(f"marker region not found in {path}: {marker}")
    path.write_text(new, encoding="utf-8")

def case_meta(p):
    items = [
        ("Category", p["category"]),
        ("Attribution", p["attribution"]),
        ("My Role", p["role"]),
        ("Key Technologies", ", ".join(p["technologies"])),
    ]
    inner = "\n      ".join(
        f'<div class="case-meta-item"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in items)
    return f'<dl class="case-meta">\n      {inner}\n    </dl>'

def main():
    # --- insert markers where missing ---
    ensure_markers(ROOT / "index.html", '<div class="projects-list reveal">', "PROJECTS:HOME")
    ensure_markers(ROOT / "pages/projects.html", '<div class="projects-grid reveal" id="projectsGrid">', "PROJECTS:GRID")
    exp = ROOT / "pages/experience.html"
    t = exp.read_text(encoding="utf-8")
    if "<!-- PROJECTS:EXPERIENCE:START -->" not in t:
        z = t.index("zyma-projects")
        start = t.index('<div class="projects-grid">', z)
        idx = start + len('<div class="projects-grid">')
        end = find_container_end(t, idx)
        t = t[:idx] + "\n        <!-- PROJECTS:EXPERIENCE:START -->\n" + t[idx:end] + "\n        <!-- PROJECTS:EXPERIENCE:END -->" + t[end:]
        exp.write_text(t, encoding="utf-8")
    for p in PROJECTS:
        f = ROOT / p["caseStudyUrl"]
        t = f.read_text(encoding="utf-8")
        if "<!-- RELATED:START -->" not in t:
            r = t.index("Related Projects")
            start = t.index('<div class="projects-grid">', r)
            idx = start + len('<div class="projects-grid">')
            end = find_container_end(t, idx)
            t = t[:idx] + "\n        <!-- RELATED:START -->\n" + t[idx:end] + "\n        <!-- RELATED:END -->" + t[end:]
            f.write_text(t, encoding="utf-8")

    # --- homepage featured rows (the 3 Zyma projects) ---
    featured = [p for p in PROJECTS if p.get("experienceAssociation")]
    replace_region(ROOT / "index.html", "PROJECTS:HOME",
                   "\n".join(row(p, "") for p in featured))

    # --- Projects page cards (all, in JSON order) ---
    replace_region(ROOT / "pages/projects.html", "PROJECTS:GRID",
                   "\n".join(card(p, "../", with_filters=True) for p in PROJECTS))

    # --- Experience highlights ---
    replace_region(exp, "PROJECTS:EXPERIENCE",
                   "\n".join(card(p, "../", contribution=True) for p in featured))

    # --- Related cards on every case page + category/attribution meta on Zyma cases ---
    for p in PROJECTS:
        f = ROOT / p["caseStudyUrl"]
        replace_region(f, "RELATED",
                       "\n".join(card(BY_ID[r], "../") for r in p["related"]))
        if p.get("attribution"):
            text = f.read_text(encoding="utf-8")
            text, n1 = re.subn(r'<p class="card-cat" style="margin-bottom:\.75rem">.*?</p>',
                               f'<p class="card-cat" style="margin-bottom:.75rem">{esc(p["category"])}</p>',
                               text, count=1, flags=re.S)
            text, n2 = re.subn(r'<dl class="case-meta">.*?</dl>', lambda m: case_meta(p), text, count=1, flags=re.S)
            if n1 != 1 or n2 != 1:
                sys.exit(f"case hero/meta not found in {f} ({n1}/{n2})")
            f.write_text(text, encoding="utf-8")
    print(f"Regenerated project fragments for {len(PROJECTS)} projects from project-data.json")

if __name__ == "__main__":
    main()
