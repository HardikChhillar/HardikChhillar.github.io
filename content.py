"""All case-study text. status: Built, Prototype, Experimental. Change words here, then run: python3 build.py"""
import json, pathlib
from html import escape as e
import components as C

DATA = pathlib.Path(__file__).parent / "data"
MATCH, HEAT, TRAFFIC, RUNS = (json.loads((DATA / f"{n}.json").read_text()) for n in ("match", "heat", "traffic", "training"))
GH = "https://github.com/HardikChhillar/"
SOLO = "My project. The repository commits are mine."

def table(rows, head):
    return '<div class="scroll"><table><tr>' + "".join(f"<th scope='col'>{e(h)}</th>" for h in head) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(str(c))}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>"

def blend_table():
    rows = ""
    for text, sim, fuz, total in MATCH["rows"]:
        rows += f'<tr><td>{e(text)}</td><td>{sim:.3f}</td><td>{fuz:.3f}</td><td><b>{total:.3f}</b>' + C.bar([(0.7 * sim, "a", "meaning"), (0.3 * fuz, "b", "wording"), (1 - total, "off", "")], f"score {total}") + "</td></tr>"
    return f'<p>Query: <code>{e(MATCH["query"])}</code></p><div class="scroll"><table><tr><th scope="col">Candidate (written for this example)</th><th scope="col">Meaning ×0.7</th><th scope="col">Wording ×0.3</th><th scope="col">Blend</th></tr>{rows}</table></div>' \
        '<p class="callout">Computed with the repository\'s own normalising and fuzzy functions and all-MiniLM-L6-v2. The blend puts <b>slabs and beams</b> above the correct <b>columns</b> item, by a small margin. This is why the top candidates go to a language model for the final choice. That last step was not run for this example.</p>'

def traffic_block():
    f = C.bar([(TRAFFIC["records"], "a", f'{TRAFFIC["records"]:,} clean records'), (TRAFFIC["lines"] - TRAFFIC["records"], "off", f'{TRAFFIC["lines"] - TRAFFIC["records"]:,} other log lines removed')], "Data cleaning funnel")
    return ('<h3>Cleaning funnel</h3><p class="big">' + f'{TRAFFIC["lines"]:,} log lines → {TRAFFIC["records"]:,} records</p>' + f
            + '<h3>Across the day, all five routes</h3>' + C.hour_chart(TRAFFIC["hours"], 1, "Mean delay over normal travel time, minutes", "min") + C.hour_chart(TRAFFIC["hours"], 2, "Mean speed, km/h", "km/h")
            + '<p class="note">Computed from the parsed dataset: 21 August to 12 September 2025, grouped by hour of day. Negative delay means faster than the normal time.</p>'
            + C.before_after("As on my résumé", "<p>Peak delay about +23 minutes.</p><p>Speed drop from 32 to 17 km/h.</p>",
                             "What the data shows", "<p>23.4 minutes is the worst single day's average (21 August, a part day). By hour of day the peak is 26.4 minutes at 08:00.</p><p>31.9 km/h is the overall mean. The slowest hour of day averages 23.9 km/h. <b>I could not reproduce 17 km/h.</b></p>"))

ROUTES = [("Western Express Highway", "35.2 km"), ("Eastern Express Highway", "31.0 km"), ("LBS Marg", "28.3 km"), ("SV Road", "26.6 km"), ("Jogeshwari–Vikhroli Link Road", "12.5 km")]

def blueprint():
    buttons = [("base", "Saved plan", "The plan as it was saved."), ("wide", "Make living bigger", "One wall moves right. The bedrooms get narrower: space has to come from somewhere."),
               ("win", "Add a window", "A window is placed in an outside wall of bedroom 1."), ("swap", "Swap rooms", "Kitchen and bedroom 2 exchange places.")]
    b = "".join(f'<button type="button" value="{v}" data-say="{s}" aria-pressed="{str(v == "base").lower()}">{n}</button>' for v, n, s in buttons)
    return f'''<figure class="blueprint" data-view="base"><div class="tabs">{b}</div><svg viewBox="0 0 360 200" role="img" aria-label="Illustrative floor plan that changes with the buttons"><g class="wall"><rect x="10" y="10" width="340" height="180"/><path d="M190 100H350 M10 130H190"/><path class="mid" d="M190 10V190"/></g>
<g class="thin"><path d="M190 60a26 26 0 0 1 26 26M190 150a26 26 0 0 0 26 -26M70 130a24 24 0 0 1 24 -24"/><rect x="290" y="22" width="46" height="60" rx="4"/><rect x="290" y="112" width="46" height="60" rx="4"/><rect x="22" y="168" width="100" height="14"/></g>
<path class="window" d="M250 10H300"/><text class="t-living" x="95" y="75">LIVING</text><text class="t-kitchen" x="95" y="165">KITCHEN</text><text x="248" y="60">BEDROOM 1</text><text class="t-bed2" x="248" y="150">BEDROOM 2</text></svg>
<figcaption class="bp-say" aria-live="polite">The plan as it was saved.</figcaption><figcaption>Illustrative drawing, not a screenshot of the editor.</figcaption></figure>'''

PROJECTS = [
 dict(slug="spine", name="Spine", status="Built", kind="Construction planning platform",
  line="A local-first app that turns plain-language floor-plan requests into controlled, reversible actions.",
  plain="You say “make the hall bigger” in English, Hindi or Hinglish. The app works out what you mean, changes the drawing with ordinary code, and waits for you to save. It runs on your own computer.",
  eng="Rules parse the sentence first. Only if they cannot, a local Ollama model fills a JSON schema with enum actions and room names. Code converts actions to typed operations, validates them, and replays them on the saved plan until a person saves.",
  problem="Planning a building means many small changes to drawings, quantities and schedules, often described in mixed Hindi and English.",
  gap="A language model asked to edit a plan directly can invent rooms, change numbers or produce impossible geometry. Keyword matching alone misses indirect requests such as “our cook complains there is no space to work”.",
  role=SOLO,
  arch=[("User input", "A sentence in English, Hindi or Hinglish.", "human"), ("Fixed rules", "Common phrasings are read by code. No model is needed for them.", "code"), ("Local LLM", "Only when the rules cannot read it: Ollama on this computer.", "model"), ("Structured JSON", "The reply must follow a schema, at most four actions.", "model"), ("Schema and enums", "Unknown rooms and actions are dropped before anything runs.", "code"), ("Geometry engine", "Deterministic operations change walls, rooms and openings.", "code"), ("Updated plan", "A preview, replayed on the saved version.", "code"), ("Human review", "Nothing is kept until the person saves.", "human")],
  data=[("“bedroom 1 feels too small”", "Free text."), ('{"do": "larger", "room": "Bedroom 1"}', "A typed action. This is the only thing the model may influence."), ("plan operations", "Validated against the operation types."), ("preview", "Drawn for the person to accept or discard.")],
  stack=["Python", "FastAPI", "SQLite", "Ollama", "Pytest", "JavaScript"],
  decisions=[("Rules before the model", "Predictable requests stay fast and repeatable.", "Every new phrasing the rules miss depends on the model."), ("Actions are enums", "The model can choose, but cannot invent.", "Anything outside the list becomes “something else” and is not done."), ("Geometry is code", "Areas and walls must be exact.", "New kinds of change need new code."), ("Model on this computer", "Drawings and costs do not leave it.", "A small model reads some sentences wrongly.")],
  extra=lambda: '<h2>Blueprint view</h2>' + blueprint() + C.before_after("Model interpretation", "<p>Reads intent from messy language. May be wrong. Produces only a list of allowed action names.</p>", "Deterministic execution", "<p>Checks the list, computes geometry, records changes and can be replayed. Never guesses.</p>"),
  results=lambda: '<div class="split">' + C.ring(16, 18) + '<div><p class="big">16 of 18</p><p>Unusual sentences understood by qwen3:4b, rerun from a clean clone on 29 December 2026. The two misses would have made a different change. qwen2.5:3b scored 10 of 18 in the project README. A set of 18 is a smoke test, not a measure of general accuracy.</p></div></div>',
  tests="pytest from a clean clone of the published code, 29 December 2026: 455 passed, 1 skipped.",
  limits="Catalog rates, material amounts and rule checks are unverified samples. Only Maharashtra's building rules are loaded. The app certifies nothing and is not deployed.", repo=GH + "project_spine"),

 dict(slug="rate-matching", name="AI Rate Matching", status="Built", kind="BOQ automation",
  line="Reads a bill of quantities in Excel, matches each line to a priced item, converts units and writes rates back.",
  plain="Construction items are written in many ways. This tool finds the priced item that means the same thing, fixes the units and remembers answers so it does not pay for them twice.",
  eng="Normalised descriptions are embedded with all-MiniLM-L6-v2. Candidates are ranked by 0.7 × cosine similarity + 0.3 × token-sort ratio, the top few go to gpt-3.5-turbo, and the result is cached by description and unit.",
  problem="Pricing a BOQ means finding, for every line, the matching item in a rate dataset. The wording and the units rarely agree.",
  gap="Spreadsheet lookups need near-identical text. Meaning-only search can confuse items that share materials but differ in where they are used, as the example below shows.",
  role=SOLO,
  arch=[("BOQ Excel input", "Lines with description, quantity and unit.", "human"), ("Text normalisation", "Synonyms such as P/F are expanded, spacing and units cleaned.", "code"), ("Embeddings", "all-MiniLM-L6-v2 turns each description into a vector.", "model"), ("Semantic similarity", "Cosine similarity compares meaning.", "code"), ("Fuzzy matching", "Token-sort ratio compares wording.", "code"), ("70% + 30% blend", "One score from both.", "code"), ("Top candidates", "Only the best few continue.", "code"), ("LLM selection", "gpt-3.5-turbo picks one, or none.", "model"), ("Unit conversion", "For example, per square metre to per square foot.", "code"), ("Cache and output", "The answer is saved and the rate written to the file.", "code")],
  data=[(".xlsx / .csv", "Client lines."), ("normalised text", "Comparable wording."), ("vectors + scores", "Ranked candidates."), ("one dataset row, or none", "The match."), ("rate in the requested unit", "Written back.")],
  stack=["Python", "FastAPI", "Sentence Transformers", "scikit-learn", "RapidFuzz", "OpenAI API", "Pandas"],
  decisions=[("Blend meaning with wording", "Each catches what the other blurs.", "The weights are chosen by hand and were not tuned on a labelled set."), ("The model only chooses", "It picks among real dataset rows, so it cannot make up a rate.", "If the right row is not among the candidates, it cannot be chosen."), ("Cache by description and unit", "Repeated lines cost nothing the second time.", "A changed dataset needs the cache cleared."), ("Convert units in code", "Arithmetic is exact and logged.", "Only unit pairs in the table are handled.")],
  extra=lambda: '<h2>How the two scores work together</h2>' + blend_table() + '<h2>What caching and conversion save</h2>' + C.before_after("Without", "<p>The same line in two files means two paid calls.</p><p>350 per m² copied into a per ft² column is about ten times too high.</p>", "With", "<p>The second time, the saved answer is returned.</p><p>350 per m² ÷ 10.76 = 32.53 per ft².</p>"),
  results=lambda: '<p>No matching-accuracy evaluation exists in the repository. The 60% reduction in manual BOQ and billing effort on my résumé is from my Chaabee internship. It is my own reported figure, and nothing in this repository measures it.</p>',
  tests="15 tests with the OpenAI call stubbed: unit conversion, errors and the upload flow. They do not measure matching accuracy.",
  limits="No labelled evaluation set, so accuracy is unknown, and matching was not run against the paid API. A December 2026 audit found that square metre to square foot had never converted; it is fixed. Not deployed.", repo=GH + "fastapiboqmatcher"),

 dict(slug="price", name="Multimodal Price Prediction", status="Experimental", kind="Machine learning",
  line="A two-branch neural network over property data and satellite images. Its reported score is withdrawn after my own audit.",
  plain="The idea: estimate a house price from its details and a satellite picture of the area. A check of my code showed one input secretly contained the price, so the accuracy I first reported does not count.",
  eng="ResNet50 embeddings (2048) and 31 tabular features feed separate MLP branches, fused to a regression head on log price. price_per_sqft = price / sqft_living is among the features (target leakage), and the training-time validation loader holds raw prices.",
  problem="Location matters to price, and a table of rooms and area does not describe surroundings.",
  gap="Tabular models see coordinates and a postcode, not what is actually around the house.",
  role=SOLO,
  arch=[("Satellite image", "One image per property.", ""), ("ResNet50", "A pretrained network extracts features.", "model"), ("2048-D embedding", "The image as numbers.", "model"), ("Property features", "31 columns, including a leaking one.", "code"), ("Feature fusion", "Both branches joined as 192 values.", "model"), ("Regression network", "Predicts log price.", "model"), ("House price", "Converted back with expm1.", "code")],
  data=[("16,373 training rows", "2,079 columns: 31 tabular and 2,048 image."), ("70 / 30 split", "11,461 train, 4,912 validation."), ("scaler fitted on train", "Then applied to validation."), ("log price", "Training target.")],
  stack=["Python", "PyTorch", "ResNet50", "scikit-learn", "GeoPandas", "Pandas"],
  decisions=[("Separate branches", "Images and table columns have very different sizes and scales.", "More weights to train."), ("Reuse ResNet50", "No need to learn vision from 16,000 images.", "Features were not learned for satellite views."), ("Predict log price", "Expensive homes no longer dominate the error.", "Every target, including validation, must be on the same scale.")],
  extra=lambda: '<h2>Network</h2>' + C.neural_net("includes price_per_sqft") + '<h2>Experiment station</h2>' + C.training_station(RUNS) + C.model_eval_card("Numbers in the notebook. Invalid because of leakage.", [("", ["Image + table", "Table only"]), ("R²", ["0.8228", "0.8163"]), ("RMSE", ["$148,859", "$151,547"]), ("MAE", ["$82,682", "$100,346"])], "Both models were given the leaking column, so neither row shows real accuracy, and the gap between them cannot be trusted either. The same validation split was also used during training.", warn=True),
  results=lambda: '<p><b>No valid result yet.</b> Next: drop price-derived columns, fix the validation loader, hold out a test set that training never sees, and report again.</p>',
  tests="No automated tests. The faults above were found by reading the notebook and its saved output.",
  limits="The data and images are not in the repository. The test rows had price_per_sqft set to 0, so test predictions are unreliable too. The data is not available, so it has not been retrained.", repo=GH + "SIB_Based_PropertyPricePredictor"),

 dict(slug="heat", name="Urban Heat and Energy Risk", status="Experimental", kind="Geospatial analysis, Mumbai",
  line="Scores where dense building form is likely to raise heat risk, from 272,471 building records.",
  plain="The city is cut into small squares. Each square gets a score from how much is built there, how it is shaped and what it is used for.",
  eng="Buildings are binned to a grid (27,789 cells), aggregated, and scored as a weighted sum: FSI 30%, density 25%, morphology 20%, land use 15%, exposure 10%. Min–max normalised into four bands.",
  problem="Planners need to know where to look first. A quarter of a million building records do not show that.",
  gap="A single density figure ignores shape and use. Satellite temperature was not part of this analysis.",
  role=SOLO,
  arch=[("272K+ building records", "Footprint, height, floors, land use.", ""), ("Spatial processing", "Each building gets a grid id.", "code"), ("Grid aggregation", "Totals and means per cell.", "code"), ("Morphological features", "Shape and sky-view proxies.", "code"), ("Weighted risk components", "Five parts with stated weights.", "code"), ("Urban heat-risk map", "Scores drawn on a map.", "human")],
  data=[("272,471 rows", "One per building."), ("27,789 cells", "One per grid square."), ("5 components", "Per cell."), ("1 score", "0 to 1 before banding.")],
  stack=["Python", "Pandas", "scikit-learn", "Folium", "Matplotlib"],
  decisions=[("Grid instead of wards", "Even squares compare like with like.", "Squares cut across real neighbourhoods."), ("Readable weighted score", "Each weight can be questioned and changed.", "The weights are my assumptions."), ("Clip tiny divisors", "Near-zero volumes cannot produce absurd ratios.", "Those records are treated as if larger.")],
  extra=lambda: '<h2>Map</h2>' + C.heat_grid(HEAT) + '<h2>Weights (assumptions)</h2>' + C.bar([(30, "a", "FSI 30%"), (25, "b", "Density 25%"), (20, "c", "Morphology 20%"), (15, "d", "Land use 15%"), (10, "off", "Exposure 10%")], "Component weights"),
  results=lambda: '<p>272,471 buildings and 27,789 grid cells, as printed by the notebook. The score ranks places relative to each other.</p>',
  tests="No automated tests.",
  limits="Not validated against measured temperature or energy use. A risk score is not a temperature. The building data is not in the repository.", repo=GH + "mumbai-heat-risk"),

 dict(slug="traffic", name="Mumbai Traffic Analysis", status="Built", kind="Research internship, IIT Bombay",
  line="Turned 70,401 lines of Maps API logs into 23,326 records and measured delay on five routes.",
  plain="Every few minutes, travel times on five main roads were logged. I cleaned the logs and showed when the roads are slow.",
  eng="A regex parser drops error lines and yields route, timestamp, distance, normal time, live time and speed. Delay = live − normal, aggregated by day, hour and route with pandas.",
  problem="Raw API logs mix good responses with errors and cannot be read as they are.",
  gap="A single map lookup shows now. It does not show the pattern over weeks.",
  role="Research Assistant Intern. I built the parsing pipeline and the delay and speed analysis.",
  arch=[("Maps API logs", "Collected every few minutes.", ""), ("Parser", "Error lines are skipped.", "code"), ("Clean records", "Six columns per observation.", "code"), ("Aggregation", "By route, day and hour.", "code"), ("Findings", "Delay and speed patterns.", "human")],
  data=[("70,401 log lines", "Text."), ("23,326 rows", "Structured."), ("hour, day, route", "Grouped."), ("charts", "Readable.")],
  stack=["Python", "Pandas", "Regular expressions", "Jupyter"],
  decisions=[("Parse to CSV first", "Analysis can be rerun without reading logs again.", "A second copy of the data."), ("Delay against normal time", "Compares long and short routes fairly.", "Depends on the API's idea of normal.")],
  extra=lambda: '<h2>Data and findings</h2>' + traffic_block() + '<h2>Routes studied</h2>' + table(ROUTES, ["Route", "Logged distance"]) + '<p class="note">No route coordinates are in the data, so no map is drawn.</p>',
  results=lambda: '<p>Two figures reproduce exactly: 70,401 log lines and 23,326 records. The delay and speed headlines are explained above.</p>',
  tests="No automated tests.",
  limits="Three weeks of data, so no seasonal claim. The logs and code are from a research internship and are not published.", repo=None),

 dict(slug="saathi", name="Saathi", status="Built", kind="Private job-search utility",
  line="Collects job posts, tracks applications and drafts documents. I review and send every one.",
  plain="A helper on my own computer. It gathers jobs and prepares drafts, and checks the drafts do not claim anything untrue. I send applications myself.",
  eng="Six workers refresh sources into SQLite. Scoring uses title, location and experience asked. Drafting is local by default or Claude via the Claude Code CLI with a JSON schema, at most three calls at once, and rewrites are fact-checked.",
  problem="A job search repeats the same collecting and tailoring many times.",
  gap="General chat tools happily add skills and numbers a person does not have.",
  role="My application. The LinkedIn writing skills it can call are by Jake Schincariol (MIT licence).",
  arch=[("Job sources", "Company boards and job sites.", ""), ("Collection workers", "Six run in parallel; one failing does not stop the rest.", "code"), ("Scoring", "Title, location and experience asked. It does not read the résumé.", "code"), ("Local database", "SQLite on this computer.", "code"), ("AI-assisted drafting", "Local templates and model, or Claude if chosen.", "model"), ("Fact validation", "New numbers and unknown tools are rejected.", "code"), ("Human approval", "The person checks and sends.", "human")],
  data=[("public job posts", "Input."), ("jobs table", "Deduplicated by link."), ("draft + checks", "Only supported text."), ("PDF / CSV", "For the person to send.")],
  stack=["TypeScript", "Node 24", "SQLite", "Claude Code CLI", "Ollama"],
  decisions=[("Local by default", "Personal data stays on the computer.", "Local writing is simpler."), ("Claude through its CLI", "No API key is stored.", "Needs Claude Code installed and signed in."), ("Check rewrites in code", "A rule is predictable where a model is not.", "It checks numbers and names, not meaning.")],
  extra=lambda: "",
  results=lambda: '<p>36 of 36 tests passed from a clean clone on 29 December 2026. No measure of job-search outcomes.</p>',
  tests="node --test: 36 passed, 0 failed.",
  limits="Personal tool, not deployed. LinkedIn jobs are added by hand because scraping is not allowed.", repo=GH + "Saathi"),

 dict(slug="shramsetu", name="ShramSetu", status="Built", kind="Workforce and housing software",
  line="Attendance, grievances and housing for industrial workers. All demo data is synthetic.",
  plain="Software to track shifts, complaints and housing for factory workers. The demo uses invented companies and people.",
  eng="FastAPI modules over PostgreSQL with Alembic migrations, role-based actors, keyed OTP hashes and per-worker advisory locks. SMS is faked in development.",
  problem="Attendance, complaints and housing for many workers are tracked in disconnected lists.",
  gap="Spreadsheets cannot enforce who may see what, or stop one punch being counted twice.",
  role=SOLO,
  arch=[("Worker or gate", "A person or a device sends a request.", "human"), ("FastAPI module", "Each area of work is separate.", "code"), ("Permissions", "The actor's role limits what is returned.", "code"), ("Redaction and locks", "ID numbers removed; punches serialised.", "code"), ("PostgreSQL", "Stored, with versioned schema.", "code")],
  data=[("request", "From web or device."), ("Actor + input", "Who and what."), ("checked record", "Cleaned and locked."), ("audit and views", "Shown by role.")],
  stack=["Python", "FastAPI", "PostgreSQL", "Alembic", "Docker Compose"],
  decisions=[("Actor passed to services", "Permission checks live in one place.", "Every service must take it."), ("Database advisory lock", "Works across several app processes.", "Ties this code to PostgreSQL.")],
  extra=lambda: "", results=lambda: '<p>The sample data is 1 area, 12 invented industries and 1,200 invented workers. There are no real users.</p>',
  tests="pytest against a fresh PostgreSQL and Redis, 29 December 2026: 356 passed, 1 skipped.",
  limits="Not deployed. A real SMS provider is needed before production.", repo=GH + "ShramSetu"),

 dict(slug="buildsight", name="BuildSight", status="Prototype", kind="Drawing takeoff",
  line="Upload a drawing, set the scale, measure, and build a draft BOQ and materials list.",
  plain="An early tool for measuring from building drawings and turning the measurements into a list of work and materials.",
  eng="A FastAPI service with SQLite and file storage: documents, PDF page rendering, scale calibration, manual takeoff, catalog, BOQ drafts and BOM. Two earlier prototypes are kept beside it.",
  problem="Measuring from drawings by hand is slow and hard to trace.",
  gap="Measurements scribbled on paper are not linked to the quantities they produce.",
  role=SOLO,
  arch=[("Drawing PDF", "Uploaded to a project.", "human"), ("Page rendering", "Pages become images.", "code"), ("Scale calibration", "A known length sets the scale.", "human"), ("Manual takeoff", "The person measures.", "human"), ("BOQ and BOM draft", "Quantities and materials, editable.", "code")],
  data=[("PDF", "Input."), ("scaled coordinates", "Real lengths."), ("measurements", "Saved."), ("draft BOQ", "For review.")],
  stack=["Python", "FastAPI", "SQLite", "PyMuPDF"],
  decisions=[("Manual measurement first", "A person's measurement can be trusted and traced.", "Slower than recognising the drawing automatically, which is not built.")],
  extra=lambda: "", results=lambda: "<p>No measured results.</p>", tests="22 tests passed on 29 December 2026.",
  limits="Prototype. Its suggestions are simple pattern matching on the PDF text, for a person to review; nothing is recognised from the drawn lines.", repo=GH + "buildsight"),
]
