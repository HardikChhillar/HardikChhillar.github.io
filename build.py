#!/usr/bin/env python3
"""Writes index.html and work/*.html. Edit the text here, then run: python3 build.py
Problems and code excerpts live in problems.py (cached in problems.json)."""
import html, json, pathlib
ROOT = pathlib.Path(__file__).parent
DOCS = pathlib.Path.home() / "Documents"
e = html.escape

GH = "https://github.com/HardikChhillar/"
P = [
 dict(slug="spine", name="Spine", line="Construction planning, from design to site report, in one local app.",
  plain="You describe a change to a floor plan in everyday English, Hindi or Hinglish. A small AI on your own computer picks from a fixed menu of changes, and ordinary code does the drawing. Nothing leaves the machine.",
  eng="The local model fills a JSON schema whose room names and actions are enums, at most four actions per message. Unknown values are dropped, then code turns actions into replayable drawing operations.",
  flow=["Message", "Local model (Ollama)", "Fixed action list", "Geometry engine", "Person saves"],
  stack=[("Python + FastAPI", "One process serves the calculation engines and the browser app."), ("SQLite", "A single-user local app needs a file to back up, not a database server."), ("Ollama", "Client drawings and costs stay on the computer."), ("Plain JavaScript", "No build step.")],
  config=".venv/bin/python run.py          # http://127.0.0.1:8100\n.venv/bin/python -m pytest -q    # tests\n# SPINE_MODEL picks the local model (default qwen3:4b)",
  proof=["Test run on 29 December 2026: 472 passed, 2 failed.", "Model benchmark of 23 December, from the project README: qwen3:4b 16 of 18 unseen sentences, qwen2.5:3b 10 of 18.", "Catalog rates and rule checks are unverified samples. The app certifies nothing."],
  repo=GH+"project_spine", file="backend/modules/planchat.py"),
 dict(slug="saathi", name="Saathi", line="A private job-search helper. It finds jobs; you apply yourself.",
  plain="It collects job listings, tracks applications and drafts documents. You check and send everything. Claude is used only if you choose it.",
  eng="Claude is called through the local Claude Code login, so no API key is stored. Output must match a JSON schema, at most three calls run at once, and each call times out after five minutes.",
  flow=["Job boards", "Scoring", "Draft (local or Claude)", "You review", "You send"],
  stack=[("Node 24 + TypeScript", "Runs .ts files directly, so there is no build step."), ("SQLite", "Data stays in one local file."), ("Claude Code CLI", "Uses the existing login, so there is no key to leak."), ("Ollama", "Optional local model for practice questions.")],
  config="npm start   # http://127.0.0.1:4310\nnpm test\n# SAATHI_MODEL picks the Claude model (default sonnet)",
  proof=["Test run on 29 December 2026: 36 passed, 0 failed."], repo=GH+"Saathi", file="src/claude.ts"),
 dict(slug="rate-matching", name="AI Rate Matching", line="Matches bill-of-quantities items to a rate dataset.",
  plain="Construction items are described in many different ways. This finds the closest priced items and converts units.",
  eng="Each candidate is scored on embedding similarity (70%) and fuzzy text match (30%), and the model chooses from the best few. Answers are cached and units are converted.",
  flow=["BOQ file", "Embeddings", "Blended score", "LLM picks", "Unit conversion"],
  stack=[("Sentence Transformers", "Finds items that mean the same in different words."), ("Fuzzy matching", "Catches shared wording that embeddings can blur."), ("OpenAI API", "Chooses among the close candidates."), ("FastAPI", "Upload endpoints for datasets and queries.")],
  config=None, proof=["Source is public."], repo=GH+"fastapiboqmatcher", file="rate-matching-system/backend/backup_main.py"),
 dict(slug="price", name="Multimodal Price Prediction", line="House prices from property data plus satellite images.",
  plain="A model that looks at a home's details and at a satellite picture of its surroundings to estimate the price.",
  eng="ResNet50 gives a 2048-value image embedding. Tabular and image inputs pass through separate branches and are joined before the regression layers.",
  flow=["Property table", "Satellite image", "ResNet50", "Two-branch network", "Price"],
  stack=[("PyTorch", "Makes a custom two-branch model simple to write."), ("ResNet50", "A pretrained network reads images without training one from nothing."), ("Scikit-learn", "Scaling, data splits and metrics.")],
  config=None, proof=["Repository README: R² 82.28%, MAPE 13.62%.", "Résumé: MAE 17% lower than using the table alone.", "Data and satellite images are not in the repository, so the notebooks need your own copy to run."], repo=GH+"SIB_Based_PropertyPricePredictor", file="src/model_training.ipynb"),
 dict(slug="heat", name="Urban Heat and Energy Risk, Mumbai", line="Where dense building form raises heat risk.",
  plain="Building records are grouped into map squares, and each square gets a heat-risk score.",
  eng="272,471 buildings are aggregated into 27,789 grid cells. The score is a weighted sum of five components, min-max normalised into four bands. The weights are a modelling choice and are not validated against measured temperatures.",
  flow=["Building records", "Grid cells", "Five components", "Weighted score", "Folium map"],
  stack=[("Pandas", "Cleans and aggregates the building table."), ("Weighted scoring", "Every weight can be read and argued with."), ("Folium", "Interactive maps that open in a browser.")],
  config=None, proof=["Counts come from the project README and output files."], repo=GH+"mumbai-heat-risk", file="python.ipynb"),
 dict(slug="shramsetu", name="ShramSetu", line="Workforce, grievance and housing platform.",
  plain="Tracks industrial workers' shifts, complaints and housing. The demo runs on invented data.",
  eng="The excerpt removes 12-digit numbers, probably Aadhaar, from text before it is stored.",
  flow=["Web request", "FastAPI module", "Redaction", "Database"],
  stack=[("Python + FastAPI", "Each area of work is its own module."), ("Alembic", "Database changes are versioned."), ("Docker Compose", "One command starts the whole system.")],
  config="cp .env.example .env              # set the password and SECRET_KEY\ndocker compose up -d --build      # http://localhost:8000",
  proof=["The repository has a test file for each major module. They were not run for this page."], repo=GH+"ShramSetu", file="app/core/redact.py"),
]

def page(path, title, body, hero=""):
    up = "../" if "/" in path else ""
    (ROOT / path).write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="Hardik Chhillar, AI engineer and Python developer.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%233dfc8f'/%3E%3C/svg%3E">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;500;700&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&display=swap">
<link rel="stylesheet" href="{up}css/site.css"><link rel="stylesheet" href="{up}css/home.css"></head>
<body data-level="plain"><a class="skip" href="#main">Skip to content</a>
<header><a href="{up}index.html">hardik@chhillar:~$</a><nav><a href="{up}index.html#stats">Stats</a><a href="{up}index.html#pillars">Pillars</a><a href="{up}index.html#work">Projects</a><a href="{up}index.html#path">Career</a><a href="{up}index.html#contact">Contact</a></nav><span class="open">OPEN TO WORK</span></header>
{hero}<main id="main">{body}</main>
<footer id="contact"><a href="mailto:hardik@ar.iitr.ac.in">hardik@ar.iitr.ac.in</a><a href="https://github.com/HardikChhillar">GitHub</a><a href="https://www.linkedin.com/in/hardik-chhillar-a5b552251">LinkedIn</a></footer>
<script src="{up}js/site.js"></script><script src="{up}js/home.js"></script></body></html>
''')

import problems
from home import render
hero, body = render(P, GH)
page("index.html", "Hardik Chhillar — AI engineer", body, hero)

for p in P:
    link = f'<a href="{p["repo"]}">View the repository</a>' if p["repo"] else "Private code: no public link."
    body = f'''<h1 style="margin-top:48px">{e(p["name"])}</h1><p>{e(p["line"])}</p>
<div class="level" role="group" aria-label="Reading level"><button value="plain" aria-pressed="true">Plain English</button><button value="eng" aria-pressed="false">Engineer</button></div>
<p class="note"><a href="{p["repo"]}">View the repository ↗</a></p>
<h2>What it does</h2><p class="plain">{e(p["plain"])}</p><p class="eng">{e(p["eng"])}</p>
<h2>How it fits together</h2><ol class="flow">{"".join(f"<li>{e(x)}</li>" for x in p["flow"])}</ol>
{problems.section(p["slug"], GH)}
<h2>Why this stack</h2><table>{"".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in p["stack"])}</table>'''
    if p["config"]:
        body += f'<h2>Run and configure</h2><pre class="cfg">{e(p["config"])}</pre>'
    body += f'<h2>Proof and limits</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in p["proof"])}</ul>'
    page(f'work/{p["slug"]}.html', f'{p["name"]} — Hardik Chhillar', body)
