#!/usr/bin/env python3
"""Writes index.html and work/*.html. Text: content.py and home.py. Code evidence: problems.py. Parts: components.py."""
import pathlib
from html import escape as e
import components as C
import problems
from content import PROJECTS, GH
from flows import FLOWS
from home import render

ROOT = pathlib.Path(__file__).parent
SITE = "https://hardikchhillar.github.io/"
RESUME = "assets/Hardik_Chhillar_Resume.pdf"
NAV = [("matrix", "Matrix"), ("dashboard", "Evidence"), ("work", "Projects"), ("capabilities", "Capabilities"), ("path", "Timeline"), ("contact", "Contact")]

def page(path, title, description, body):
    up = "../" if "/" in path else ""
    nav = "".join(f'<a href="{up}index.html#{i}">{n}</a>' for i, n in NAV)
    (ROOT / path).write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(description)}">
<link rel="canonical" href="{SITE}{"" if path == "index.html" else path}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{SITE}{"" if path == "index.html" else path}"><meta property="og:image" content="{SITE}assets/og.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1114">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' rx='3' fill='%230e1114'/%3E%3Cpath d='M4 4l4 4-4 4' stroke='%235fd4e6' stroke-width='2' fill='none'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;700&family=Space+Grotesk:wght@500;700&display=swap">
<link rel="stylesheet" href="{up}css/site.css"></head>
<body data-level="plain"><a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="home" href="{up}index.html">hardik@chhillar:~$</a><nav aria-label="Main">{nav}</nav>
<div class="level" role="group" aria-label="Reading mode"><button type="button" value="plain" aria-pressed="true">Plain English</button><button type="button" value="eng" aria-pressed="false">Engineer mode</button></div>
<a class="resume" href="{up}{RESUME}" download>Résumé ↓</a></header>
<main id="main">{body}</main>
<footer id="contact"><h2>Hardik Chhillar</h2><p>Applied AI Engineer · AI Engineer · Forward Deployed Engineer</p><p class="lead">I am interested in building reliable AI applications, solving difficult real-world problems and working with engineering teams that ship practical products.</p>
<p class="cta"><a class="btn solid" href="mailto:hardik@ar.iitr.ac.in">hardik@ar.iitr.ac.in</a><a class="btn" href="{GH.rstrip("/")}">GitHub</a><a class="btn" href="https://www.linkedin.com/in/hardik-chhillar-a5b552251">LinkedIn</a><a class="btn" href="{up}{RESUME}" download>Download résumé</a></p></footer>
<script src="{up}js/site.js"></script><script src="{up}js/live.js"></script><script src="{up}js/fx.js"></script></body></html>
''')

def case_study(p):
    repo = f'<a class="btn" href="{p["repo"]}">GitHub repository ↗</a>' if p["repo"] else '<span class="note">No public repository.</span>'
    cards = "".join(C.decision_card(*d) for d in p["decisions"])
    code = f'<h2>Code evidence</h2>{problems.section(p["slug"], GH)}' if p["slug"] in problems.ALL else ""
    body = f'''<p class="crumb"><a href="../index.html#work">← All projects</a></p>
<p class="eyebrow">{e(p["kind"])}</p><h1>{e(p["name"])}</h1><p><span class="status {p["status"].lower()}">{p["status"]}</span></p>
<p class="lead">{e(p["line"])}</p><div class="plain"><p>{e(p["plain"])}</p></div><div class="eng"><p>{e(p["eng"])}</p></div>{repo}
<div class="brief"><section><h2>Problem</h2><p>{e(p["problem"])}</p></section><section><h2>Why existing approaches fell short</h2><p>{e(p["gap"])}</p></section><section><h2>My role</h2><p>{e(p["role"])}</p></section></div>
<h2>Architecture</h2>{C.live_map([p["slug"]], FLOWS)}<details><summary>Every stage explained</summary>{C.architecture_flow(p["arch"], p["name"] + " architecture")}</details>
<h2>Data flow</h2>{C.data_pipeline(p["data"])}
<h2>Stack</h2><p>{"".join(f'<span class="tag">{e(s)}</span>' for s in p["stack"])}</p>
{p["extra"]()}
<h2>Engineering decisions</h2><div class="cards">{cards}</div>
<div class="eng-only">{code}</div><p class="plain callout">Switch to <b>Engineer mode</b> above to see the code and line references.</p>
<h2>Results</h2>{p["results"]()}
<h2>Testing and evaluation</h2><p>{e(p["tests"])}</p>
<h2>Limitations and status</h2><p><span class="status {p["status"].lower()}">{p["status"]}</span> {e(p["limits"])}</p>
<h2>Demo and screenshots</h2>{C.preview(p["slug"], "../") or '<p class="note">No screenshot. ' + ("The charts and map above are drawn from the project data." if p["slug"] in ("heat", "traffic") else "There is none to show yet.") + "</p>"}'''
    page(f'work/{p["slug"]}.html', f'{p["name"]} — Hardik Chhillar, Applied AI Engineer', p["line"], body)

page("index.html", "Hardik Chhillar — Applied AI Engineer", "I build AI systems that turn complex, unstructured real-world workflows into reliable software.", render(PROJECTS, GH, RESUME))
for p in PROJECTS:
    case_study(p)
