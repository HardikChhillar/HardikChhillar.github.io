#!/usr/bin/env python3
"""Writes index.html and work/*.html. Edit the text here, then run: python3 build.py
Code excerpts are read once from the source repos into snippets.json, so the site builds without them."""
import html, json, pathlib
ROOT = pathlib.Path(__file__).parent
DOCS = pathlib.Path.home() / "Documents"
e = html.escape

def lines(rel, start, end=None, count=None):
    src = (DOCS / rel).read_text().split("\n")
    a = next(i for i, l in enumerate(src) if l.startswith(start))
    b = a + count if count else (next(i for i in range(a + 1, len(src)) if src[i].startswith(end)) if end else len(src))
    text = "\n".join(src[a:b]).rstrip()
    return text, f"lines {a + 1}-{a + text.count(chr(10)) + 1}"

def cell(rel, needle, start, end):
    nb = json.loads((DOCS / rel).read_text())
    src = next(s for s in ("".join(c["source"]) for c in nb["cells"]) if needle in s)
    a = src.index(start)
    return src[a:src.index(end, a)].rstrip(), "notebook cell"

def snippets():
    cache = ROOT / "snippets.json"
    if cache.exists():
        return json.loads(cache.read_text())
    two, items = "Desktop Itms 2", "Desktop Items"
    s = {
        "spine": lines(f"{two}/boq_engine/backend/modules/planchat.py", "def by_ai", count=14),
        "saathi": lines(f"{two}/Saathi/src/claude.ts", "export type Ask"),
        "rate-matching": lines(f"{items}/BOQ_LLM/rate-matching-system/backend/backup_main.py", "def get_similar_vectors", "def validate_and_convert_match"),
        "price": cell(f"{items}/CDC_PROJECT/src/model_training.ipynb", "class MultimodalNN", "    def forward", "\n\n# "),
        "heat": cell(f"{items}/Heat_energy_analysis/python.ipynb", "FINAL ENHANCED HEAT RISK SCORE", "grid_fsi['enhanced_heat_risk_score'] =", "print("),
        "shramsetu": lines(f"{two}/ShramSetu/app/core/redact.py", "import re"),
    }
    cache.write_text(json.dumps(s, indent=1))
    return s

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
  eng="Item descriptions are embedded and searched with a FAISS index to build a short candidate list, which the model then chooses from. Responses are cached and token use is tracked.",
  flow=["BOQ file", "Embeddings", "FAISS search", "LLM picks", "Unit conversion"],
  stack=[("Sentence Transformers", "Finds items that mean the same in different words."), ("FAISS", "Fast nearest-neighbour search, so only a few candidates reach the paid model."), ("OpenAI API", "Chooses among the close candidates."), ("FastAPI", "Upload endpoints for datasets and queries.")],
  config=None, proof=["Source is public."], repo=GH+"fastapiboqmatcher", file="rate-matching-system/backend/backup_main.py"),
 dict(slug="price", name="Multimodal Price Prediction", line="House prices from property data plus satellite images.",
  plain="A model that looks at a home's details and at a satellite picture of its surroundings to estimate the price.",
  eng="ResNet50 gives a 2048-value image embedding. Tabular and image inputs pass through separate branches and are joined before the regression layers.",
  flow=["Property table", "Satellite image", "ResNet50", "Two-branch network", "Price"],
  stack=[("PyTorch", "Makes a custom two-branch model simple to write."), ("ResNet50", "A pretrained network reads images without training one from nothing."), ("Scikit-learn", "Scaling, data splits and metrics.")],
  config=None, proof=["Repository README: R² 82.28%, MAPE 13.62%.", "Résumé: MAE 17% lower than using the table alone."], repo=GH+"SIB_Based_PropertyPricePredictor", file="src/model_training.ipynb"),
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

PIN = {"spine": "97d7260", "saathi": "de84d54", "shramsetu": "ed21e73"}

def page(path, title, body, hero=""):
    up = "../" if "/" in path else ""
    (ROOT / path).write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="Hardik Chhillar, AI engineer and Python developer.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%233dfc8f'/%3E%3C/svg%3E">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{up}css/site.css"></head>
<body data-level="plain"><a class="skip" href="#main">Skip to content</a>
<header><a href="{up}index.html">hardik@chhillar:~$</a><nav><a href="{up}index.html#work">Work</a><a href="{up}index.html#path">Experience</a><a href="{up}index.html#song">Music</a><a href="{up}index.html#contact">Contact</a></nav></header>
{hero}<main id="main">{body}</main>
<footer id="contact"><a href="mailto:hardik@ar.iitr.ac.in">hardik@ar.iitr.ac.in</a><a href="https://github.com/HardikChhillar">GitHub</a><a href="https://www.linkedin.com/in/hardik-chhillar-a5b552251">LinkedIn</a></footer>
<script src="{up}js/site.js"></script></body></html>
''')

code = snippets()
cards = "".join(f'<a class="card" href="work/{p["slug"]}.html"><h3>{e(p["name"])}</h3><p>{e(p["line"])}</p>' + "".join(f'<span class="tag">{e(k)}</span>' for k, _ in p["stack"][:3]) + "</a>" for p in P)
hero = '''<div class="hero"><canvas aria-hidden="true"></canvas><div class="hero-in"><div><h1>Hardik<br>Chhillar</h1>
<p>Python developer building AI applications for messy real-world work, from construction estimation to video production. I studied architecture and planning at IIT Roorkee.</p>
<a class="btn" href="#work">See my work</a><a class="btn" href="mailto:hardik@ar.iitr.ac.in">Email me</a></div>
<img src="assets/hardik.jpg" width="800" height="1000" alt="Hardik Chhillar standing outdoors at night near a temple"></div></div>'''
MORE = [('local-ai-studio','Local AI Studio','Local-first chat, document search and BOQ assistant.'), ('buildsight','BuildSight','Takeoff from drawings to a draft BOQ.'), ('terrain-simulation','Terrain simulation','Water flow and snow on contour-map terrain.'), ('mumbai-heat-risk','Mumbai heat risk code','Notebooks behind the heat-risk project.')]
more = ''.join(f'<a class="card" href="{GH}{r}"><h3>{e(n)}</h3><p>{e(d)}</p></a>' for r, n, d in MORE)
body = f'''<h2 id="work">Selected work</h2><div class="grid">{cards}
<div class="card"><h3>AI Video Studio</h3><p>Two-person project. I built keyframe generation, Hindi, Hinglish and English voiceover, final assembly, and a cloud job queue with a GPU worker.</p><span class="tag">FastAPI</span><span class="tag">Diffusion</span><span class="tag">FFmpeg</span></div></div>
<h2>More on GitHub</h2><div class="grid">{more}</div>
<h2 id="path">Experience and education</h2><ol class="time">
<li><h3>Research Assistant Intern · IIT Bombay</h3><p class="note">Sep – Oct 2025</p><ul><li>Built pipelines turning 70K+ Google Maps API logs into 23K+ clean records.</li><li>Measured peak delays of +23 minutes and speed drops from 32 to 17 km/h on 5 routes.</li></ul></li>
<li><h3>Software Developer Intern · Chaabee, Gurgaon</h3><p class="note">Jan – Jul 2025</p><ul><li>Automated bill-of-quantities and billing workflows, cutting manual effort by 60%.</li><li>Built cost estimates, dashboards and delay forecasts.</li></ul></li>
<li><h3>IIT Roorkee · Bachelor of Architecture and Planning</h3><p class="note">2021 – 2026 · Student Activity Council President</p></li></ol>
<p class="note">Internship figures are as reported on my résumé.</p>
<h2>Skills</h2><table><tr><td>Languages</td><td>Python, SQL, JavaScript, HTML/CSS, R</td></tr><tr><td>AI and LLMs</td><td>OpenAI API, Claude API, Ollama, structured outputs, evaluation, embedding search</td></tr><tr><td>Machine learning</td><td>PyTorch, TensorFlow, Keras, Scikit-learn, OpenCV, NLTK</td></tr><tr><td>Apps and data</td><td>FastAPI, Flask, React, Node.js, SQLite, Docker, Google Cloud, Pandas, GeoPandas</td></tr></table>
<h2 id="song">Off the clock</h2><div class="song"><img src="assets/song-cover.jpg" width="480" height="480" alt="Cover art for Hoja Crazzy" loading="lazy"><div><h3>Hoja Crazzy</h3><p>A song I wrote. I also write poetry, performed with the Dramatics Society at Inter-IIT events and trek with the Himalayan Explorers Club.</p><audio controls preload="none" src="assets/hoja-crazzy.m4a"></audio></div></div>'''
page("index.html", "Hardik Chhillar — AI engineer", body, hero)

for p in P:
    text, where = code[p["slug"]]
    link = f'<a href="{p["repo"]}">View the repository</a>' if p["repo"] else "Private code: no public link."
    if p["slug"] in PIN:
        commit, (a, b) = PIN[p["slug"]], where.split()[1].split("-")
        link += f' · <a href="{p["repo"]}/blob/{commit}/{p["file"]}#L{a}-L{b}">These exact lines</a>'
    body = f'''<h1 style="margin-top:48px">{e(p["name"])}</h1><p>{e(p["line"])}</p>
<div class="level" role="group" aria-label="Reading level"><button value="plain" aria-pressed="true">Plain English</button><button value="eng" aria-pressed="false">Engineer</button></div>
<h2>What it does</h2><p class="plain">{e(p["plain"])}</p><p class="eng">{e(p["eng"])}</p>
<h2>How it fits together</h2><ol class="flow">{"".join(f"<li>{e(x)}</li>" for x in p["flow"])}</ol>
<h2>Code</h2><div class="term"><div class="term-bar"><span>From my repo · {e(p["file"])} · {where}</span><span><button class="skip-type">Skip</button> <button class="copy">Copy</button></span></div><pre tabindex="0"><code>{e(text)}</code></pre></div><p class="note">{link}</p>
<h2>Why this stack</h2><table>{"".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in p["stack"])}</table>'''
    if p["config"]:
        body += f'<h2>Run and configure</h2><pre class="cfg">{e(p["config"])}</pre>'
    body += f'<h2>Proof and limits</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in p["proof"])}</ul>'
    page(f'work/{p["slug"]}.html', f'{p["name"]} — Hardik Chhillar', body)
