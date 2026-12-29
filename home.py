"""Home page markup. build.py imports render()."""
from html import escape as e
from problems import board

def render(projects, gh):
    hero = '''<section class="stage" id="top"><canvas id="rain" aria-hidden="true"></canvas><canvas id="globe" aria-hidden="true"></canvas>
<p class="kicker">AI ENGINEER · PYTHON DEVELOPER · IIT ROORKEE</p>
<h1 class="name"><span>HARDIK</span></h1>
<p class="tagline">I build AI that holds up in <em>messy, real-world work.</em></p>
<a class="btn solid" href="#work">Explore my work »</a>
<aside class="now"><img src="assets/hardik.jpg" width="800" height="1000" alt="Hardik Chhillar"><div><small>// CURRENTLY</small><p>Looking for remote <b>Forward Deployed</b> or <b>AI Engineer</b> roles.</p></div></aside>
<aside class="caps">
<div><b>LOCAL LLM APPS</b><span>Private. Structured. Tested.</span></div>
<div><b>CONSTRUCTION AI</b><span>Drawings to BOQ to site.</span></div>
<div><b>DATA AND ML</b><span>Maps, images, predictions.</span></div></aside>
<p class="boot" aria-hidden="true">&gt; initializing portfolio<br>&gt; loading work .................... ok</p></section>'''

    stats = [
      (472, "", "Spine tests passing", "2 more fail. My run, 29 Dec 2026.", gh+"project_spine", "repo"),
      (16, "/18", "Local model accuracy", "qwen3:4b on unseen floor-plan requests.", gh+"project_spine#readme", "benchmark note"),
      (272471, "", "Buildings analysed", "Mumbai heat-risk study.", gh+"mumbai-heat-risk", "notebooks"),
      (0.82, "", "R² on house prices", "Property data plus satellite images.", gh+"SIB_Based_PropertyPricePredictor", "repo"),
      (36, "", "Saathi tests passing", "0 failed. My run, 29 Dec 2026.", gh+"Saathi", "repo"),
      (23, "K+", "Clean traffic records", "From 70K+ map API logs, IIT Bombay.", None, "from my résumé"),
    ]
    tiles = "".join(f'<article class="tile reveal"><b data-to="{n}" data-suffix="{s}">{n:,}{s}</b><h3>{e(t)}</h3><p>{e(d)}</p>' + (f'<a href="{u}">Source: {l} ↗</a>' if u else f'<small>{l}</small>') + '</article>' for n, s, t, d, u, l in stats)

    pillars = [
      ("01", "BUILD<br>INTELLIGENCE", "Construction planning software that goes from a floor plan to quantities, schedule and site report.", "PYTHON · FASTAPI · SQLITE · GEOMETRY ENGINE · BOQ", "work/spine.html"),
      ("02", "LOCAL<br>MINDS", "Language models kept on a short leash: fixed actions, JSON schemas, and code that does the real work.", "OLLAMA · CLAUDE · OPENAI API · STRUCTURED OUTPUTS · EVALUATION", "work/saathi.html"),
      ("03", "SIGNAL<br>FROM NOISE", "Raw logs, building records and satellite images turned into numbers people can act on.", "PANDAS · GEOPANDAS · FOLIUM · PYTORCH · SCIKIT-LEARN", "work/heat.html"),
    ]
    pill = "".join(f'<a class="pillar reveal" href="{u}"><span class="num">{n}</span><h3>{t}</h3><p>{e(d)}</p><small>{e(s)}</small></a>' for n, t, d, s, u in pillars)

    cards = "".join(f'<a class="project reveal" href="work/{p["slug"]}.html"><span class="idx">{i:02}</span><div><h3>{e(p["name"])}</h3><p class="pitch">{e(p["line"])}</p><p>{e(p["plain"])}</p>' + "".join(f'<span class="tag">{e(k)}</span>' for k, _ in p["stack"]) + '</div><span class="go">↗</span></a>' for i, p in enumerate(projects, 1))
    more = [("local-ai-studio", "Local AI Studio", "Local-first chat, document search and BOQ assistant."), ("buildsight", "BuildSight", "Takeoff from drawings to a draft BOQ."), ("terrain-simulation", "Terrain simulation", "Water flow and snow on contour-map terrain.")]
    mini = "".join(f'<a class="card reveal" href="{gh}{r}"><h3>{e(n)}</h3><p>{e(d)}</p></a>' for r, n, d in more)

    words = "LOCAL LLM APPS — CONSTRUCTION AI — STRUCTURED OUTPUTS — GEOSPATIAL ANALYSIS — COMPUTER VISION — FASTAPI — "
    career = [
      ("SEP — OCT 2025", "Research Assistant Intern", "IIT Bombay · Mumbai", "Built pipelines from Google Maps API logs and measured peak delays of +23 minutes across 5 routes."),
      ("JAN — JUL 2025", "Software Developer Intern", "Chaabee · Gurgaon", "Automated bill-of-quantities and billing work, cutting manual effort by 60%."),
      ("2021 — 2026", "IIT Roorkee", "Bachelor of Architecture and Planning", "President of the Student Activity Council."),
    ]
    line = "".join(f'<li class="reveal"><small>{d}</small><h3>{e(t)}</h3><b>{e(o)}</b><p>{e(x)}</p></li>' for d, t, o, x in career)

    body = f'''<h2 id="stats">By the numbers</h2><div class="tiles">{tiles}</div>
<div class="marquee" aria-hidden="true"><div><span>{words}</span><span>{words}</span></div></div>
<h2 id="pillars">What I build</h2><div class="pillars">{pill}</div>
{board()}
<h2 id="work">Selected projects</h2>{cards}
<div class="card reveal"><h3>AI Video Studio</h3><p>Two-person project. I built keyframe generation, Hindi, Hinglish and English voiceover, final assembly, and a cloud job queue with a GPU worker.</p></div>
<h2>More on GitHub</h2><div class="grid">{mini}</div>
<h2 id="path">Career log</h2><div class="career"><ol class="time">{line}</ol><figure><canvas id="face" data-src="assets/hardik.jpg" role="img" aria-label="Portrait of Hardik drawn in text characters"></canvas><figcaption>HARDIK.EXE // IDENTITY</figcaption></figure></div>
<p class="note">Internship figures are as reported on my résumé.</p>
<h2>Skills</h2><table><tr><td>Languages</td><td>Python, SQL, JavaScript, HTML/CSS, R</td></tr><tr><td>AI and LLMs</td><td>OpenAI API, Claude API, Ollama, structured outputs, evaluation, embedding search</td></tr><tr><td>Machine learning</td><td>PyTorch, TensorFlow, Keras, Scikit-learn, OpenCV, NLTK</td></tr><tr><td>Apps and data</td><td>FastAPI, Flask, React, Node.js, SQLite, Docker, Google Cloud, Pandas, GeoPandas</td></tr></table>
<h2 id="song">Off the clock</h2><div class="song reveal"><img src="assets/song-cover.jpg" width="480" height="480" alt="Cover art for Hoja Crazzy" loading="lazy"><div><h3>Hoja Crazzy</h3><p>A song I wrote. I also write poetry, performed with the Dramatics Society at Inter-IIT events and trek with the Himalayan Explorers Club.</p><audio controls preload="none" src="assets/hoja-crazzy.m4a"></audio></div></div>
<section class="finale reveal"><p>GOT A MESSY WORKFLOW?</p><p><em>LET'S FIX IT.</em></p><a class="btn solid" href="mailto:hardik@ar.iitr.ac.in">Hire me</a><a class="btn" href="{gh.rstrip('/')}">View GitHub</a></section>'''
    return hero, body
