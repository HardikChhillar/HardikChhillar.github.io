"""Project maps: nodes and the calls between them. Route, function and table names are copied from each repository.
node: (id, column, row, title, subtitle, kind, explanation)   kinds: you, api, code, model, data, out
call: (from, to, name of the call, what travels)"""

FLOWS = {
 "spine": ("Spine", [
   ("you", 0, 1, "You", "type a request", "you", "A sentence in English, Hindi or Hinglish."),
   ("api", 1, 1, "Design API", "FastAPI", "api", "Receives the chat request for one project."),
   ("rules", 2, 0, "Rules", "planchat.read", "code", "Common phrasings are read by plain code."),
   ("llm", 3, 0, "Local model", "Ollama :11434", "model", "Asked only when the rules cannot read the sentence."),
   ("check", 3, 1, "Schema check", "enum actions", "code", "Anything outside the allowed actions is dropped."),
   ("geo", 4, 1, "Geometry", "planchat.to_ops", "code", "Deterministic operations move walls and rooms."),
   ("view", 5, 1, "Preview", "you decide", "out", "The changed plan is shown. Nothing is kept until you save."),
   ("db", 5, 2, "SQLite", "BOQ lines", "data", "The accepted plan can be turned into quantities.")],
  [("you", "api", "POST /api/projects/{pid}/design/chat", '{"text": "bedroom 1 feels too small"}'), ("api", "rules", "planchat.read(plan, text)", "Returns nothing: no rule matches."),
   ("rules", "llm", "planchat.by_ai → POST /api/chat", "Sentence + room names + JSON schema."), ("llm", "check", "structured reply", '{"do": "larger", "room": "Bedroom 1"}'),
   ("check", "geo", "planchat.to_ops(plan, action)", "Typed, validated operations."), ("geo", "view", "response", "What changed, plus the new plan."),
   ("view", "db", "POST /api/projects/{pid}/design/to-boq", "After you accept, quantities are written.")]),

 "rate-matching": ("AI Rate Matching", [
   ("you", 0, 1, "Your Excel", "BOQ file", "you", "Lines with description, quantity and unit."),
   ("api", 1, 1, "FastAPI", "/query-rate/", "api", "Reads the workbook line by line."),
   ("norm", 2, 1, "Normalise", "synonyms, units", "code", "P/F becomes providing and fixing."),
   ("emb", 3, 0, "MiniLM", "embeddings", "model", "all-MiniLM-L6-v2 turns text into vectors."),
   ("blend", 3, 1, "Blend", "0.7 + 0.3", "code", "Meaning score and wording score become one."),
   ("data", 2, 0, "Rate set", "your dataset", "data", "The priced items to match against."),
   ("gpt", 4, 1, "OpenAI", "gpt-3.5-turbo", "model", "Picks one of the top candidates, or none."),
   ("unit", 5, 1, "Units", "convert", "code", "A fixed table converts the rate."),
   ("cache", 4, 2, "Cache", "md5 key", "data", "The same line is not paid for twice."),
   ("out", 6, 1, "Excel out", "rates filled", "out", "The file is returned with rates.")],
  [("you", "data", "POST /update-dataset/", "The rate dataset is loaded once."), ("you", "api", "POST /query-rate/", "The BOQ to be priced."), ("api", "norm", "normalize_description()", "Comparable wording."),
   ("norm", "emb", "get_embeddings()", "Text to vectors."), ("data", "emb", "dataset descriptions", "Candidates as vectors."), ("emb", "blend", "cosine_similarity()", "0.7 × meaning + 0.3 × wording."),
   ("blend", "cache", "get md5(description:unit)", "A saved answer skips the model."), ("blend", "gpt", "chat.completions.create()", "Top candidates only."),
   ("gpt", "unit", "chosen row", "A number, or 0 for no match."), ("unit", "out", "function2_convert_rate_by_unit()", "350 / m² → 32.53 / ft²")]),

 "price": ("Price Prediction", [
   ("img", 0, 0, "Satellite", "image per home", "data", "One picture for each property."),
   ("tab", 0, 2, "Table", "31 features", "data", "Rooms, area, location and engineered columns."),
   ("res", 1, 0, "ResNet50", "2048 values", "model", "A pretrained network describes the image."),
   ("leak", 1, 2, "LEAK", "price / area", "out", "price_per_sqft carries the answer into the inputs."),
   ("ib", 2, 0, "Image branch", "2048 → 128", "model", "Its own layers."),
   ("tb", 2, 2, "Table branch", "31 → 64", "model", "Its own layers."),
   ("fuse", 3, 1, "Fusion", "192 values", "model", "Both branches joined."),
   ("out", 4, 1, "log price", "expm1 → price", "out", "The score measured here is not valid.")],
  [("img", "res", "ResNet50 features", "Image to 2048 numbers."), ("res", "ib", "forward()", "Image branch."), ("tab", "leak", "feature engineering", "Fault: the price is divided by area."),
   ("leak", "tb", "StandardScaler", "Fitted on training rows."), ("ib", "fuse", "concat", "128 values."), ("tb", "fuse", "concat", "64 values."), ("fuse", "out", "regression head", "One number.")]),

 "heat": ("Urban Heat", [
   ("raw", 0, 1, "Buildings", "272,471 rows", "data", "Footprint, height, floors, land use."),
   ("bin", 1, 1, "Grid ids", "spatial bins", "code", "Each building gets a square."),
   ("agg", 2, 1, "Aggregate", "27,789 cells", "code", "Totals and means per square."),
   ("fsi", 3, 0, "Density", "FSI 30 + 25%", "code", "Floor space and building density."),
   ("mor", 3, 1, "Shape", "morph. 20%", "code", "Morphology and sky-view proxies."),
   ("use", 3, 2, "Use", "15 + 10%", "code", "Land use and exposure."),
   ("sum", 4, 1, "Score", "weighted sum", "code", "Weights are assumptions."),
   ("map", 5, 1, "Map", "Folium", "out", "A relative risk score, not temperature.")],
  [("raw", "bin", "pandas", "Rows in."), ("bin", "agg", "groupby(grid_id)", "Per square."), ("agg", "fsi", "components", "Density part."), ("agg", "mor", "components", "Shape part."), ("agg", "use", "components", "Use part."),
   ("fsi", "sum", "× 0.30, × 0.25", "Weighted."), ("mor", "sum", "× 0.20", "Weighted."), ("use", "sum", "× 0.15, × 0.10", "Weighted."), ("sum", "map", "min–max, folium", "Coloured by band.")]),

 "traffic": ("Traffic Analysis", [
   ("maps", 0, 1, "Maps API", "five routes", "api", "Travel times requested at intervals."),
   ("log", 1, 1, "log.txt", "70,401 lines", "data", "Good responses and errors together."),
   ("par", 2, 1, "Parser", "regex", "code", "Error lines are skipped."),
   ("csv", 3, 1, "Dataset", "23,326 rows", "data", "Route, time, distance, delay inputs, speed."),
   ("agg", 4, 1, "pandas", "group + mean", "code", "By route, day and hour."),
   ("out", 5, 1, "Findings", "delay, speed", "out", "Peaks and quiet windows.")],
  [("maps", "log", "travel-time responses", "Appended as text."), ("log", "par", "parse_log.py", "Line by line."), ("par", "csv", "traffic_dataset.csv", "Six clean columns."),
   ("csv", "agg", "delay = real − normal", "Per observation."), ("agg", "out", "charts", "Hourly and daily patterns.")]),

 "saathi": ("Saathi", [
   ("src", 0, 0, "Job sources", "public feeds", "api", "Company boards and job sites."),
   ("you", 0, 2, "You", "browser", "you", "A local page on port 4310."),
   ("wrk", 1, 0, "Collectors", "in parallel", "code", "One source failing does not stop the rest."),
   ("srv", 1, 2, "Local API", "Node server", "api", "Only answers on this computer."),
   ("db", 2, 1, "SQLite", "jobs, applications", "data", "Everything stays in one local file."),
   ("wr", 3, 1, "Writer", "Ollama / Claude", "model", "Local by default; Claude if you choose."),
   ("chk", 4, 1, "Fact check", "resume.ts", "code", "New numbers and unknown tools are rejected."),
   ("pdf", 5, 1, "PDF", "you send it", "out", "Nothing is sent automatically.")],
  [("you", "srv", "POST /api/refresh", "Collect new postings."), ("srv", "wrk", "update()", "Workers start."), ("src", "wrk", "fetch", "Postings come in."), ("wrk", "db", "INSERT jobs", "Deduplicated."),
   ("srv", "db", "GET /api/jobs", "Ranked list."), ("db", "wr", "POST /api/applications/:id/prepare", "Job + your résumé."), ("wr", "chk", "JSON draft", "Checked against your facts."), ("chk", "pdf", "GET /api/applications/:id/resume.pdf", "You review and send.")]),

 "shramsetu": ("ShramSetu", [
   ("sup", 0, 0, "Supervisor", "attendance", "you", "Uploads a shift sheet."),
   ("wk", 0, 2, "Worker", "grievance", "you", "Raises a complaint."),
   ("api", 1, 1, "FastAPI", "modules", "api", "One module per area of work."),
   ("perm", 2, 1, "Permissions", "actor role", "code", "The role limits what is visible."),
   ("lock", 3, 0, "Punch lock", "advisory", "code", "One punch is not counted twice."),
   ("red", 3, 2, "Redaction", "ID numbers", "code", "Identity numbers are removed from text."),
   ("db", 4, 1, "PostgreSQL", "audit_log", "data", "Versioned schema with an audit table."),
   ("view", 5, 1, "Registers", "CSV, pages", "out", "Shown according to role.")],
  [("sup", "api", "POST /attendance/upload", "Synthetic sheet."), ("wk", "api", "POST /tickets/new", "Complaint text."), ("api", "perm", "actor", "Who is asking."), ("perm", "lock", "attendance", "Serialised per worker."),
   ("perm", "red", "ticket text", "Cleaned before saving."), ("lock", "db", "INSERT attendance", "Stored."), ("red", "db", "INSERT ticket", "Stored."), ("db", "view", "GET /attendance", "Role-filtered.")]),

 "buildsight": ("BuildSight", [
   ("you", 0, 1, "You", "drawing PDF", "you", "Uploads and measures."),
   ("api", 1, 1, "FastAPI", "projects, docs", "api", "One service."),
   ("pdf", 2, 0, "PyMuPDF", "render pages", "code", "Pages become images."),
   ("sug", 2, 2, "Suggestions", "text patterns", "code", "Finds dimensions and words such as door in the PDF text."),
   ("mea", 3, 1, "Takeoff", "measurements", "you", "A person calibrates and measures."),
   ("db", 4, 1, "SQLite", "project data", "data", "Measurements stay traceable."),
   ("out", 5, 1, "BOQ + BOM", "draft", "out", "Quantities and materials to review.")],
  [("you", "api", "POST /projects/{project_id}/documents", "The drawing."), ("api", "pdf", "/documents/{document_id}/pages", "Page images."), ("api", "sug", "POST /documents/{document_id}/drawing-candidates", "Suggestions to review."),
   ("pdf", "mea", "calibrate + measure", "Real lengths."), ("mea", "db", "/documents/{document_id}/measurements", "Saved."), ("db", "out", "POST /projects/{project_id}/boq/drafts", "Draft quantities.")]),
}

# Code bubbles: (text, colour, project, what it does)
BUBBLES = [
 ("(0.7 * similarities) + (0.3 * fuzzy_scores)", "cyan", "rate-matching", "Blends meaning and wording into one score."),
 ('{"do": "larger", "room": "Bedroom 1"}', "violet", "spine", "All the model is allowed to say: an action from a fixed list."),
 ("POST /api/…/design/chat", "green", "spine", "The floor-plan chat endpoint."),
 ("pg_advisory_xact_lock", "amber", "shramsetu", "Makes two punches for one worker wait in line."),
 ("price / sqft_living", "pink", "price", "The leak: this input carried the answer."),
 ("const queue = [...sources]", "blue", "saathi", "Workers take job sources from one queue."),
 ("groupby('grid_id')", "green", "heat", "272,471 buildings become 27,789 squares."),
 ("Real_traffic_time - Normal_time", "amber", "traffic", "Delay, the number everything else is built on."),
 (r"(\d+(?:\.\d+)?)\s*(mm|cm|m|ft|in)", "pink", "buildsight", "Picks dimension text out of a drawing PDF."),
 ("md5(description:unit)", "cyan", "rate-matching", "The cache key that stops a second paid call."),
 ("all-MiniLM-L6-v2", "violet", "rate-matching", "The small embedding model that compares meaning."),
 ("pytest → 455 passed, 1 skipped", "blue", "spine", "The published code's test result from a clean clone."),
]
