"""The technical problems shown on each project page. Every `how` must match the excerpt next to it.
signal = (name, what happens) steps; `fix` is the step where the problem is solved."""
import json, pathlib
from html import escape as e

DOCS = pathlib.Path.home() / "Documents"
CACHE = pathlib.Path(__file__).parent / "problems.json"
T, I = "Desktop Itms 2", "Desktop Items"
# slug: (local repo folder, GitHub repo, commit)
REPO = {"spine": (f"{T}/boq_engine", "project_spine", "97d7260"), "saathi": (f"{T}/Saathi", "Saathi", "de84d54"),
        "shramsetu": (f"{T}/ShramSetu", "ShramSetu", "ed21e73"), "rate-matching": (f"{I}/BOQ_LLM", "fastapiboqmatcher", "2b9d97c"),
        "price": (f"{I}/CDC_PROJECT", "SIB_Based_PropertyPricePredictor", None), "heat": (f"{I}/Heat_energy_analysis", "mumbai-heat-risk", "HEAD")}
RM = "rate-matching-system/backend/backup_main.py"

def P(title, problem, how, file, start, count, example, signal, fix):
    return dict(title=title, problem=problem, how=how, file=file, start=start, count=count, example=example, signal=signal, fix=fix)

ALL = {
 "spine": [
  P("A small model invents actions", "A local model asked to edit a floor plan can name rooms that do not exist or changes the app cannot make.",
    "The reply must fit a JSON schema: room names and actions are fixed lists, at most four actions.", "backend/modules/planchat.py", "def by_ai", 14,
    "“hall thoda bada karo”", [("Message", "Free text in English, Hindi or Hinglish."), ("Local model", "The model reads it. Its output is not trusted yet."), ("Fixed lists", "Only known rooms and actions fit the schema."), ("Drawing code", "Code, not the model, changes the plan.")], 2),
  P("A pasted link can reach private machines", "If the server opens any link, a link can point back at this computer or the home network.",
    "Only https is allowed, every resolved address must be public, and the chosen address is then fixed.", "backend/core/web.py", "def public(url", 18,
    "a product link that resolves to 192.168.x.x", [("Link", "A person pastes a product page."), ("Resolve", "The name is looked up."), ("Public only", "A private or multicast address is refused."), ("Fetch", "The request goes to the checked address.")], 2),
  P("Someone edits history afterwards", "Approvals and orders matter only if the record of them cannot be quietly changed.",
    "Each event is hashed together with the previous hash, so any later edit breaks the chain. It proves the record was not edited, not who a person is.", "backend/core/audit.py", "def record(", 22,
    "an old order total changed in the database", [("Action", "An order is approved."), ("Hash", "The event is hashed with the one before."), ("Verify", "A changed row no longer matches, and its number is reported."), ("Trust", "An unchanged log verifies.")], 2)],
 "saathi": [
  P("A rewrite adds facts that are not true", "A model improving a resume line can add a number or a tool to please the job post.",
    "Code rejects any new number, and any tool named in the job post that the resume never mentions.", "src/resume.ts", "/** Why a rewrite", 14,
    "“…cut costs 40% using Kubernetes”", [("Resume line", "The true sentence."), ("Rewrite", "A model reworks it."), ("Fact check", "A new number or unknown tool rejects it."), ("PDF", "Only supported text is used.")], 2),
  P("Too many model calls at once", "Preparing several jobs could flood the computer and use up the plan's limits.",
    "A small queue lets three calls run; the rest wait their turn.", "src/claude.ts", "let busy = 0", 8,
    "ten drafts requested together", [("Requests", "Many drafts start."), ("Queue", "Extra calls wait."), ("Three slots", "No more than three run."), ("Answers", "A finished call hands its slot on.")], 2),
  P("One broken job board spoils the refresh", "Job sources fail on their own schedule.",
    "Six workers take sources from a queue. Each is saved in its own transaction, and a failure is recorded without touching its saved jobs.", "src/db.ts", "  const save = (name", 22,
    "one board returns an error", [("Sources", "Many job boards."), ("Workers", "Six load in parallel."), ("Isolate", "A failed source is noted; its old jobs stay."), ("Job list", "Everything else updates.")], 2)],
 "rate-matching": [
  P("The same work is worded differently", "Exact text matching misses items, while meaning alone can blur important details.",
    "Each candidate gets 70% embedding similarity plus 30% fuzzy text score, and only the best go to the model.", RM, "        # Get embeddings and similarities", 17,
    "“P/F” against “Providing and Fixing”", [("Item", "A line from the client's file."), ("Embed", "Meaning is compared."), ("Blend scores", "70% meaning, 30% spelling."), ("Model picks", "It chooses from a short list.")], 2),
  P("Paying twice for the same question", "BOQ files repeat lines, and every model call costs money.",
    "The description and unit are hashed, and a saved answer is reused until it expires.", RM, "        # Generate cache key", 9,
    "the same line appearing in two files", [("Line", "A description and unit."), ("Hash", "A key is built."), ("Cache", "A fresh saved answer is returned at once."), ("Result", "No second paid call.")], 2),
  P("Rates are in different units", "A rate per square metre is wrong if the request is per square foot.",
    "Units are normalised. If they differ, the rate is converted and the conversion is logged.", RM, "                        query_unit_norm = normalize", 21,
    "dataset in Sqmtr, request in sft", [("Match", "A priced item is found."), ("Compare units", "Names are normalised."), ("Convert", "The rate is converted and logged."), ("Filled file", "The rate matches the unit asked for.")], 2)],
 "price": [
  P("A few expensive homes dominate training", "House prices are very uneven, so large values swamp the error.",
    "The model learns the logarithm of price.", "model_training.ipynb", "y_train_log = np.log1p", 2,
    "one mansion among ordinary homes", [("Prices", "A long tail of high values."), ("log1p", "The scale is compressed."), ("Train", "Errors are more even."), ("expm1", "Predictions return to currency.")], 1),
  P("Validation data leaking into scaling", "Fitting the scaler on all rows lets the model see hints about validation data.",
    "The scaler is fitted on the training split only, then applied to validation.", "model_training.ipynb", "X_train_scaled = scaler.fit_transform", 2,
    "validation rows with unusual values", [("Split", "Train and validation are separated."), ("Fit on train", "Only training rows set the scale."), ("Apply", "Validation is transformed, not fitted."), ("Score", "The number is fairer.")], 1),
  P("Training runs past its best point", "After a while the network memorises the training rows.",
    "Training stops after 15 epochs without a better validation loss, and the best weights are kept.", "model_training.ipynb", "if avg_val_loss < best_val_loss", 12,
    "validation loss stops falling", [("Epoch", "One pass over the data."), ("Validate", "Loss is measured."), ("Patience", "Fifteen poor epochs stop training."), ("Best model", "The best checkpoint is used.")], 2)],
 "heat": [
  P("Too many buildings to compare", "272,471 separate records do not show where risk gathers.",
    "Buildings are grouped into grid cells and summarised.", "python.ipynb", "df['grid_id']", 12,
    "a dense cluster of towers", [("Buildings", "One row each."), ("Grid id", "Each gets a map square."), ("Aggregate", "Totals per square."), ("Map", "Areas can be compared.")], 2),
  P("Risk has more than one cause", "Density alone does not describe heat risk.",
    "Five components are combined with stated weights. The weights are a choice and are not validated against temperature.", "python.ipynb", "grid_fsi['enhanced_heat_risk_score'] =", 7,
    "high floor area but low activity", [("Components", "Five measures per cell."), ("Weights", "30, 25, 20, 15 and 10 percent."), ("Sum", "One score."), ("Bands", "Low to very high.")], 1),
  P("Tiny volumes break the ratios", "Dividing by a near-zero volume gives absurd shape values.",
    "The divisor is clipped to at least 1.", "python.ipynb", "df['shape_coefficient'] =", 2,
    "a record with almost no volume", [("Surface and volume", "Computed per building."), ("Clip", "Volume is at least 1."), ("Ratio", "A bounded divisor."), ("Cooling factor", "Used further on.")], 1)],
 "shramsetu": [
  P("The same punch counted twice", "Two gates, or a resent message, can record one worker twice at the same moment.",
    "A database lock per worker makes punches for that person happen one at a time.", "app/modules/attendance/repository.py", "def lock_worker", 3,
    "a device resends after a network drop", [("Punch", "A gate sends it."), ("Lock worker", "A second copy has to wait."), ("Count", "State is read safely."), ("Attendance", "One result.")], 1),
  P("ID numbers typed into free text", "People paste 12-digit identity numbers into notes and complaints.",
    "Anything shaped like a 12-digit number is removed before saving.", "app/core/redact.py", "import re", 8,
    "“my number is 1234 5678 9012”", [("Text", "A note or complaint."), ("Pattern", "Twelve digits are detected."), ("Remove", "Replaced with a marker."), ("Database", "The number is not stored.")], 2),
  P("Short codes can be guessed from a database copy", "A plain hash of a 6-digit code can be reversed by trying every code.",
    "Codes are signed with a secret key that is not in the database.", "app/core/crypto.py", "def digest", 14,
    "a leaked database backup", [("OTP", "A short code is sent."), ("Keyed HMAC", "A secret key signs it."), ("Store", "Only the signature is saved."), ("Compare", "Checked in constant time.")], 1)],
}

def excerpt(slug, p):
    path = DOCS / REPO[slug][0] / p["file"]
    if not path.exists() and slug == "price":
        path = path.parent / "src" / p["file"]
    if path.suffix == ".ipynb":
        for n, c in enumerate(json.loads(path.read_text())["cells"], 1):
            src = "".join(c["source"]).split("\n")
            for i, line in enumerate(src):
                if line.strip().startswith(p["start"]):
                    return "\n".join(src[i:i + p["count"]]), f"cell {n}", ""
    else:
        src = path.read_text().split("\n")
        for i, line in enumerate(src):
            if line.startswith(p["start"]):
                return "\n".join(src[i:i + p["count"]]).rstrip(), f"lines {i + 1}-{i + p['count']}", f"#L{i + 1}-L{i + p['count']}"
    raise SystemExit(f"excerpt not found: {slug} {p['start']!r}")

def data():
    if not CACHE.exists():
        CACHE.write_text(json.dumps({s: [excerpt(s, p) for p in ps] for s, ps in ALL.items()}, indent=1))
    return json.loads(CACHE.read_text())

def section(slug, gh):
    _, repo, commit = REPO[slug]
    out = '<h2>Problems solved</h2><ol class="jump">' + "".join(f'<li><a href="#p{i}">{e(p["title"])}</a></li>' for i, p in enumerate(ALL[slug], 1)) + "</ol>"
    for i, (p, (code, where, anchor)) in enumerate(zip(ALL[slug], data()[slug]), 1):
        steps = "".join(f'<li class="{"fix" if n == p["fix"] else "after" if n > p["fix"] else "before"}"><button type="button" data-say="{e(say)}"><b>{e(name)}</b><span>{e(say)}</span></button></li>' for n, (name, say) in enumerate(p["signal"]))
        link = f'<a href="{gh}{repo}/blob/{commit}/{p["file"]}{anchor}">{e(p["file"])}</a>' if commit else f'{e(p["file"])}<br>on my Mac, not yet on GitHub'
        source = "From my repo" if commit else "From my local notebook"
        out += f'''<article class="problem" id="p{i}"><h3><em>{i:02}</em> {e(p["title"])}</h3>
<dl><div class="bad"><dt>Problem</dt><dd>{e(p["problem"])}</dd></div><div><dt>Where</dt><dd>{link}<br>{where}</dd></div><div class="good"><dt>How</dt><dd>{e(p["how"])}</dd></div></dl>
<div class="signal"><p class="note">Signal path · example input (illustrative): {e(p["example"])}</p><ol>{steps}</ol><p class="say" aria-hidden="true"></p><button type="button" class="play">Pause</button></div>
<div class="term"><div class="term-bar"><span>{source} · {e(p["file"])} · {where}</span><span><button class="skip-type">Skip</button> <button class="copy">Copy</button></span></div><pre tabindex="0"><code>{e(code)}</code></pre></div></article>'''
    return out

def board():
    return '<h2 id="problems">Technical problems solved</h2><div class="board">' + "".join(
        f'<a class="reveal" href="work/{s}.html#p{i}"><small>{e(s.replace("-", " "))}</small><b>{e(p["title"])}</b><span>{e(p["how"])}</span></a>'
        for s, ps in ALL.items() for i, p in enumerate(ps, 1)) + "</div>"
