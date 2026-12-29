"""Home page. build.py imports render()."""
from html import escape as e
import components as C
from flows import FLOWS, BUBBLES

def render(projects, gh, resume):
    hero = f'''<section class="hero"><div class="campus" aria-hidden="true"></div><canvas id="stars" aria-hidden="true"></canvas><canvas id="rain" aria-hidden="true"></canvas><div class="pitch"><p class="eyebrow">APPLIED AI ENGINEER · IIT ROORKEE</p><h1>Turning messy real-world workflows into <em id="typed" data-words="intelligent systems.|local AI tools.|working software.">intelligent systems.</em></h1>
<p class="lead">I build practical AI systems across <mark>local LLMs</mark>, <mark>document intelligence</mark>, <mark>machine learning</mark> and <mark>geospatial analytics</mark> — combining software engineering with real-world domain understanding.</p>
<p class="cta"><a class="btn solid" href="#dashboard">Explore engineering</a><a class="btn" href="{resume}" download>Download résumé</a><a class="btn" href="{gh.rstrip("/")}">GitHub</a><a class="btn" href="https://www.linkedin.com/in/hardik-chhillar-a5b552251">LinkedIn</a></p></div>
<figure class="portrait win"><div class="winbar" aria-hidden="true"><i></i><i></i><i></i><span>hardik.py</span></div><canvas id="face" data-src="assets/hardik.jpg" role="button" tabindex="0" aria-pressed="false" aria-label="Hardik Chhillar, close-up drawn in code. Press to switch between code, pixels and photo."></canvas><figcaption><b>Hardik Chhillar</b><br>press: code, pixels, photo<br>Open to remote AI Engineer and Forward Deployed Engineer roles.</figcaption></figure></section>'''
    names = {p["slug"]: p["name"] for p in projects}
    play = f'''<h2 id="matrix">Project matrix: what calls what</h2><p class="note">Pick a project, watch the request travel, press any box or call.</p>{C.live_map([p["slug"] for p in projects], FLOWS)}
<h2>Code bubbles</h2>{C.bubbles(BUBBLES, names)}
<h2>Why architecture helps</h2><ul class="why"><li><b>Drawings and measurements</b><span>floor-plan actions, takeoff</span></li><li><b>Estimation and billing</b><span>BOQ rate matching</span></li><li><b>Site operations</b><span>planning and daily reporting software</span></li><li><b>Spatial data</b><span>urban heat analysis</span></li></ul>'''

    m = lambda **k: k
    metrics = [
      m(value="272,471", count=272471, state="ok", badge="Verified · analysis", name="Building records analysed", means="Buildings aggregated into 27,789 grid cells for a heat-risk score.", project="Urban heat risk", link="work/heat.html",
        facts=[("Source", "Output of the analysis notebook"), ("Sample", "272,471 buildings, Mumbai"), ("Type", "Analysis experiment")]),
      m(value="23,326", count=23326, state="ok", badge="Verified · dataset", name="Clean traffic records", means="Parsed from 70,401 lines of Maps API logs on five routes.", project="Traffic analysis", link="work/traffic.html",
        viz=C.bar([(23326, "a", "kept"), (47075, "off", "removed")], "23,326 of 70,401 lines kept"), facts=[("Source", "Recounted from the parsed dataset and the log"), ("Period", "21 Aug to 12 Sep 2025"), ("Type", "Internship result, IIT Bombay")]),
      m(value="16/18", state="ok", badge="Reproduced · small set", name="Local-model floor-plan evaluation", means="Unusual requests read correctly by qwen3:4b. A small smoke test, not general accuracy.", project="Spine", link="work/spine.html",
        viz=C.ring(16, 18), facts=[("Source", "tools/chat_bench.py, rerun 29 Dec 2026"), ("Sample", "18 sentences"), ("Misses", "2, both would have made a different change"), ("Type", "Experiment")]),
      m(value="455", count=455, state="ok", badge="Verified · clean clone", name="Tests passing", means="The published Spine code, with one test skipped.", project="Spine", link="work/spine.html",
        facts=[("Source", "pytest, run 29 Dec 2026"), ("Result", "455 passed, 1 skipped"), ("Type", "Test result")]),
      m(value="60%", state="reported", badge="Reported · not verified", name="Less manual BOQ and billing effort", means="From automating quantity and billing workflows.", project="BOQ automation", link="work/rate-matching.html",
        facts=[("Source", "My own figure from the internship"), ("Method", "No measurement is available here"), ("Type", "Internship result, Chaabee")]),
      m(value="0.82", struck=True, state="withdrawn", badge="Withdrawn", name="R² for house-price prediction", means="My audit found the price inside one input, so this score does not count.", project="Price prediction", link="work/price.html",
        facts=[("Source", "Training notebook output"), ("Fault", "price_per_sqft = price ÷ living area was a feature"), ("Sample", "4,912 validation rows")]),
    ]

    featured = "".join(f'''<a class="project reveal" href="work/{p["slug"]}.html"><p class="eyebrow">{i:02} · {e(p["kind"])}</p><h3>{e(p["name"])} <span class="status {p["status"].lower()}">{p["status"]}</span></h3>{C.preview(p["slug"], link=False)}
<p class="plain">{e(p["plain"])}</p><p class="eng">{e(p["eng"])}</p><ol class="mini">{"".join(f'<li class="{k}">{e(n)}</li>' for n, _, k in p["arch"])}</ol><p>{"".join(f'<span class="tag">{e(s)}</span>' for s in p["stack"])}</p><b>Open case study →</b></a>''' for i, p in enumerate(projects, 1))

    more = f'''<div class="cards"><article class="decision"><h3>AI Video Studio</h3><p>Two-person project. I built keyframe generation, Hindi, Hinglish and English voiceover, final assembly, and a cloud job queue with a GPU worker. The repository is private.</p></article>
<a class="decision" href="{gh}local-ai-studio"><h3>Local AI Studio ↗</h3><p>Local chat, document retrieval and agent tools. 66 tests pass.</p></a><a class="decision" href="{gh}terrain-simulation"><h3>Terrain simulation ↗</h3><p>Water flow and snow on contour-map terrain.</p></a></div>'''

    cols = [(p["slug"], n, f'work/{p["slug"]}.html') for p, n in zip(projects, ["Spine", "BOQ", "Price", "Heat", "Traffic", "Saathi", "Shram", "Build"])]
    cols.append(("studio", "AI Studio", gh + "local-ai-studio"))
    A, I = "Applied in projects", "Used in internship"
    S = lambda *x: x
    groups = [
      ("AI and LLM systems", [S("Ollama", "Local models for reading requests and drafting", ["spine", "saathi", "studio"], A), S("Structured outputs", "Model replies forced into schemas", ["spine", "saathi"], A), S("OpenAI API", "Final selection among candidates", ["rate-matching"], A), S("Claude Code CLI", "Schema-bound calls without a stored key", ["saathi"], A),
                              S("Retrieval (RAG)", "Chunking, embeddings and vector search over documents", ["studio"], A), S("Agent tooling", "LangChain tools and planning, tested with a scripted model", ["studio"], A), S("Sentence Transformers", "Semantic matching of descriptions", ["rate-matching"], A)]),
      ("Machine learning", [S("PyTorch", "Two-branch regression network", ["price"], A), S("scikit-learn", "Scaling, splits, similarity", ["price", "heat", "rate-matching"], A)]),
      ("Backend and API engineering", [S("FastAPI", "Services and upload endpoints", ["spine", "rate-matching", "shramsetu", "buildsight", "studio"], A), S("SQLite", "Local storage", ["spine", "saathi", "buildsight"], A), S("PostgreSQL", "Storage and advisory locks", ["shramsetu"], A), S("TypeScript / Node", "Server and browser app without a build step", ["saathi"], A)]),
      ("Data engineering", [S("Pandas", "Cleaning and aggregation", ["traffic", "heat", "rate-matching", "price"], A), S("ETL and log parsing", "Logs to structured records", ["traffic"], I), S("GeoPandas", "Location features during preprocessing", ["price"], A), S("Folium", "Interactive maps", ["heat"], A)]),
      ("Computer vision and multimodal AI", [S("ResNet50 features", "Satellite image embeddings", ["price"], A), S("Diffusion keyframes", "In the two-person AI Video Studio (private)", [], A)]),
      ("Software engineering", [S("Automated testing", "Pytest and node:test", ["spine", "saathi", "studio", "shramsetu"], A), S("Docker Compose", "One-command environment", ["shramsetu"], A), S("Security basics", "Address checks, keyed hashes, redaction, audit chain", ["spine", "shramsetu"], A)]),
    ]

    path = [("SEP–OCT 2025", "Research Assistant Intern", "IIT Bombay, Mumbai", ["Built a pipeline turning 70K+ Maps API log lines into 23K+ clean records.", "Analysed delay and speed on five Mumbai routes."]),
            ("JAN–JUL 2025", "Software Developer Intern", "Chaabee, Gurgaon", ["Automated bill-of-quantities and billing workflows (reported: 60% less manual effort).", "Built cost estimates, progress dashboards and delay forecasts."]),
            ("2021–2026", "Bachelor of Architecture and Planning", "IIT Roorkee", ["President of the Student Activity Council.", "Drawings, measurement, planning and site work: the problems I now build software for."])]

    HIDDEN = ' aria-hidden="true"'
    cards = lambda hide: "".join(f'<figure{hide}><img src="assets/previews/{n}.webp" alt="{"" if hide else C.e(a)}" width="{w}" height="{h}" loading="lazy"><figcaption>{n.replace("-", " ")}</figcaption></figure>' for n, (a, w, h) in C.PREVIEWS.items())
    wall = f'<section class="wall" aria-label="Screenshots of my projects"><div class="track">{cards("")}{cards(HIDDEN)}</div></section>'
    return f'''{hero}
{wall}
{play}
<h2 id="dashboard">Evidence dashboard</h2><p class="note">Each figure says where it comes from. One did not survive checking, and it stays visible.</p>{C.metric_dashboard(metrics)}
<h2 id="work">Engineering case studies</h2><div class="projects">{featured}</div><h3>Also built</h3>{more}<div class="split shots">{C.preview("studio")}{C.preview("terrain")}</div>
<h2 id="models">Models in my projects</h2><p class="note">What each model does, where it runs, and what has actually been measured.</p>{C.model_table()}
<h2 id="capabilities">Capability map</h2><p class="note">Dots link to evidence. Select a project name to highlight its skills. There are no percentage scores.</p>{C.skill_matrix(cols, groups)}
<h3>Retrieval in Local AI Studio</h3>{C.architecture_flow([("Documents", "PDF and text files.", ""), ("Chunking", "Split into passages.", "code"), ("Embeddings", "Passages become vectors.", "model"), ("Retrieval", "Nearest passages are found.", "code"), ("Context", "Passages are added to the prompt.", "code"), ("LLM", "A local model answers.", "model"), ("Response", "Or it says the information is not there.", "code")], "Retrieval pipeline")}
<p class="note">Tested with a stand-in embedder and a scripted model; not evaluated with a real model.</p>
<h2 id="path">Timeline</h2>{C.timeline(path)}
<h2>Off the clock</h2><div class="split"><img class="cover" src="assets/song-cover.jpg" width="480" height="480" alt="Cover art for Hoja Crazzy" loading="lazy"><div><h3>Hoja Crazzy</h3><p>A song I wrote. I also write poetry, performed with the Dramatics Society at Inter-IIT events and trek with the Himalayan Explorers Club.</p><audio controls preload="none" src="assets/hoja-crazzy.m4a"></audio></div></div>'''
