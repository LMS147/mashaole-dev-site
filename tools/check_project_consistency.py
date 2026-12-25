#!/usr/bin/env python3
"""Verify every project placement on the site matches project-data.json:
badge == category, attribution/detail line, description, technologies and
GitHub link — on the homepage, Projects page, Experience page, related
cards and the Zyma case-study metas.

Usage: python3 tools/check_project_consistency.py   (exit 1 on any drift)
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECTS = json.loads((ROOT / "project-data.json").read_text(encoding="utf-8"))["projects"]
BY_ID = {p["id"]: p for p in PROJECTS}
fails = []

def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def check(label, actual, expected):
    if actual != expected:
        fails.append(f"{label}\n    expected: {expected!r}\n    actual:   {actual!r}")

def expected_detail(p):
    return p["attribution"] if p.get("attribution") else p["detail"]

def check_card(label, block, p, expect_contribution=False):
    badge = re.search(r'card-badge">([^<]+)', block)
    check(f"{label}: badge", clean(badge.group(1)) if badge else None, p["category"])
    attr = re.search(r'card-attribution">(.*?)</p>', block, re.S)
    cat = re.search(r'card-cat">([^<]+)', block)
    line = clean(attr.group(1)).replace("Attribution:", "").strip() if attr else (clean(cat.group(1)) if cat else None)
    check(f"{label}: attribution/detail line", line, expected_detail(p))
    desc = re.search(r'card-desc">(.*?)</p>', block, re.S)
    check(f"{label}: description", clean(desc.group(1)) if desc else None, p["description"])
    tech = [clean(x) for x in re.findall(r'skill-tag">([^<]+)', block)]
    check(f"{label}: technologies", tech, p["technologies"])
    gh = re.search(r'href="([^"]+)"[^>]*>GitHub', block)
    check(f"{label}: github link", gh.group(1) if gh else None, p["githubUrl"])
    if expect_contribution and p.get("contribution"):
        contrib = re.search(r'card-contrib">(.*?)</p>', block, re.S)
        got = clean(contrib.group(1)).replace("My contribution", "").strip() if contrib else None
        check(f"{label}: contribution", got, p["contribution"])

def cards_in(text):
    return re.finditer(r'<article class="project-card".*?</article>', text, re.S)

def slug_of_case_href(href):
    m = re.search(r"projects/([a-z0-9-]+)\.html", href or "")
    return m.group(1) if m else None

# --- Homepage featured rows ---
home = (ROOT / "index.html").read_text(encoding="utf-8")
for m in re.finditer(r'<a href="([^"]+)" class="project-item".*?</a>', home, re.S):
    pid = slug_of_case_href(m.group(1))
    if pid not in BY_ID:
        continue
    p, block = BY_ID[pid], m.group(0)
    badge = re.search(r'proj-badge">([^<]+)', block)
    check(f"home/{pid}: badge(category)", clean(badge.group(1)) if badge else None, p["category"])
    desc = re.search(r'proj-desc">(.*?)</span>', block, re.S)
    check(f"home/{pid}: description", clean(desc.group(1)) if desc else None, p["description"])
    attr = re.search(r'proj-attribution">(.*?)</span>', block, re.S)
    got = clean(attr.group(1)).replace("Attribution:", "").strip() if attr else None
    check(f"home/{pid}: attribution", got, p.get("attribution"))
    tech_span = re.search(r'proj-tech">(.*?)</span>\s*<span class="proj-arrow"', block, re.S)
    tech = [clean(x) for x in re.findall(r"<span>([^<]+)</span>", tech_span.group(1))] if tech_span else []
    check(f"home/{pid}: technologies", tech, p["technologies"])

# --- Projects page + Experience page cards ---
for rel in ["pages/projects.html", "pages/experience.html"]:
    text = (ROOT / rel).read_text(encoding="utf-8")
    for m in cards_in(text):
        block = m.group(0)
        title = clean(re.search(r'card-title">(.*?)</h3>', block, re.S).group(1))
        p = next((x for x in PROJECTS if clean(x["name"]) == title), None)
        if not p:
            fails.append(f"{rel}: unknown card title {title!r}")
            continue
        check_card(f"{rel}/{p['id']}", block, p, expect_contribution=(rel == "pages/experience.html"))

# --- Related cards on every case page ---
for p in PROJECTS:
    text = (ROOT / p["caseStudyUrl"]).read_text(encoding="utf-8")
    for m in cards_in(text):
        block = m.group(0)
        title = clean(re.search(r'card-title">(.*?)</h3>', block, re.S).group(1))
        rp = next((x for x in PROJECTS if clean(x["name"]) == title), None)
        if not rp:
            fails.append(f"{p['caseStudyUrl']}: unknown related card {title!r}")
            continue
        check_card(f"related-in-{p['id']}/{rp['id']}", block, rp)

# --- Zyma case metas: Category / Attribution / Key Technologies ---
for p in PROJECTS:
    if not p.get("attribution"):
        continue
    text = (ROOT / p["caseStudyUrl"]).read_text(encoding="utf-8")
    meta = re.search(r'<dl class="case-meta">(.*?)</dl>', text, re.S)
    if not meta:
        fails.append(f"{p['id']}: no case meta")
        continue
    items = {clean(k): clean(v) for k, v in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", meta.group(1), re.S)}
    check(f"{p['id']}: meta Category", items.get("Category"), p["category"])
    check(f"{p['id']}: meta Attribution", items.get("Attribution"), p["attribution"])
    check(f"{p['id']}: meta Key Technologies", items.get("Key Technologies"), ", ".join(p["technologies"]))
    # stale-label guards anywhere on the case page
    for stale in ["Client work", '>Zyma Systems</span>', "source not public"]:
        if stale in text:
            fails.append(f"{p['id']}: stale label still present: {stale!r}")

if fails:
    print(f"CONSISTENCY CHECK FAILED ({len(fails)}):")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"Project consistency OK — {len(PROJECTS)} projects match project-data.json in every placement.")
