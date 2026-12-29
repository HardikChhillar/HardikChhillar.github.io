"""Reusable page components. Each returns HTML; every number passed in must come from data/ or content.py."""
import json
from html import escape as e

def architecture_flow(steps, label):
    """steps: (name, explanation, kind) where kind is 'model', 'code', 'human' or ''."""
    items = "".join(f'<li class="{k}"><button type="button" data-say="{e(d)}" aria-pressed="false"><i>{i:02}</i><b>{e(n)}</b><span>{e(d)}</span></button></li>' for i, (n, d, k) in enumerate(steps, 1))
    return f'<div class="flow" role="group" aria-label="{e(label)}"><ol>{items}</ol><p class="flow-say" aria-live="polite">Hover, focus or tap a stage to see what happens.</p></div>'

def data_pipeline(stages):
    """stages: (what the data is, what happens to it)."""
    return '<ol class="pipe">' + "".join(f"<li><code>{e(a)}</code><span>{e(b)}</span></li>" for a, b in stages) + "</ol>"

def decision_card(choice, why, cost):
    return f'<article class="decision"><h3>{e(choice)}</h3><p>{e(why)}</p><p class="cost"><b>Trade-off</b> {e(cost)}</p></article>'

def before_after(left_title, left, right_title, right):
    return f'<div class="versus"><div class="before"><h3>{e(left_title)}</h3>{left}</div><div class="after"><h3>{e(right_title)}</h3>{right}</div></div>'

def model_eval_card(title, rows, verdict, warn=False):
    body = "".join(f"<tr><th scope='row'>{e(a)}</th>" + "".join(f"<td>{e(x)}</td>" for x in b) + "</tr>" for a, b in rows[1:])
    head = "<tr><td></td>" + "".join(f"<th scope='col'>{e(x)}</th>" for x in rows[0][1]) + "</tr>"
    return f'<article class="eval{" warn" if warn else ""}"><h3>{e(title)}</h3><div class="scroll"><table>{head}{body}</table></div><p>{e(verdict)}</p></article>'

def ring(right, total):
    seg = 100 / total
    arcs = "".join(f'<circle r="42" cx="50" cy="50" pathLength="100" class="{"hit" if i < right else "miss"}" stroke-dasharray="{seg - 1.4:.2f} {100 - seg + 1.4:.2f}" stroke-dashoffset="{-i * seg:.2f}"/>' for i in range(total))
    return f'<svg class="ring" viewBox="0 0 100 100" role="img" aria-label="{right} of {total} right"><g transform="rotate(-90 50 50)">{arcs}</g></svg>'

def bar(parts, label):
    """parts: (value, css class, text)"""
    total = sum(v for v, _, _ in parts)
    return f'<div class="stack" role="img" aria-label="{e(label)}">' + "".join(f'<span class="{c}" style="flex:{v / total:.4f}" title="{e(t)}"></span>' for v, c, t in parts) + "</div>" \
        + '<p class="legend">' + "".join(f'<span class="{c}">{e(t)}</span>' for _, c, t in parts) + "</p>"

def metric_dashboard(metrics):
    out = []
    for m in metrics:
        num = f'<b class="num{" struck" if m.get("struck") else ""}"' + (f' data-to="{m["count"]}"' if "count" in m else "") + f'>{e(m["value"])}</b>'
        facts = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in m["facts"])
        out.append(f'<article class="metric {m["state"]} reveal"><p class="status {m["state"]}">{e(m["badge"])}</p>{num}<h3>{e(m["name"])}</h3><p>{e(m["means"])}</p>{m.get("viz", "")}'
                   f'<details><summary>Source and method</summary><dl>{facts}</dl></details><a href="{m["link"]}">{e(m["project"])} →</a></article>')
    return '<div class="metrics">' + "".join(out) + "</div>"

def timeline(entries):
    out = "".join(f'<li class="reveal"><time>{e(d)}</time><div><h3>{e(t)}</h3><p class="org">{e(o)}</p><details><summary>What I did</summary><ul>'
                  + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul></details></div></li>" for d, t, o, xs in entries)
    return f'<ol class="timeline">{out}</ol>'

def skill_matrix(projects, groups):
    """projects: (slug, short name, url). groups: (category, [(technology, how, {slug}, evidence)])."""
    head = "".join(f'<th scope="col"><button type="button" data-project="{s}">{e(n)}</button></th>' for s, n, _ in projects)
    urls = {s: (n, u) for s, n, u in projects}
    body = ""
    for cat, skills in groups:
        body += f'<tbody><tr class="cat"><th colspan="{len(projects) + 2}" scope="colgroup">{e(cat)}</th></tr>'
        for tech, how, used, evidence in skills:
            cells = "".join(f'<td data-project="{s}">' + (f'<a href="{urls[s][1]}" aria-label="{e(tech)} in {e(n)}">●</a>' if s in used else "") + "</td>" for s, n, _ in projects)
            links = ", ".join(f'<a href="{urls[s][1]}">{e(urls[s][0])}</a>' for s in urls if s in used)
            body += f'<tr data-used="{" ".join(used)}"><th scope="row">{e(tech)}<small>{e(how)}</small><small class="where">{links}</small></th>{cells}<td class="ev">{e(evidence)}</td></tr>'
        body += "</tbody>"
    return f'<div class="scroll matrix"><table><thead><tr><th scope="col">Skill and how I used it</th>{head}<th scope="col">Evidence</th></tr></thead>{body}</table></div>'

def neural_net(leak):
    """Layer sizes are those printed by the training notebook."""
    def layers(sizes): return "".join(f'<span style="--h:{min(100, 18 + n ** .5 * 2):.0f}%">{n}</span>' for n in sizes)
    return f'''<div class="net" role="img" aria-label="Two branches. Image: ResNet50 to 2048 values, then layers 512, 256, 128. Table: 31 features, then layers 128, 64. Joined as 192 values, then 512, 256, 128 and one price.">
<div class="branch"><p>Satellite image → ResNet50 → 2048 values</p><div>{layers([2048, 512, 256, 128])}</div></div>
<div class="branch"><p>31 property features <em>{e(leak)}</em></p><div>{layers([31, 128, 64])}</div></div>
<div class="branch fuse"><p>Fusion (128 + 64 = 192) → price</p><div>{layers([192, 512, 256, 128, 1])}</div></div></div>'''

def heat_grid(cells):
    """cells: [row, col, mean score, number of source grid cells] from data/heat.json."""
    top = max(c[0] for c in cells); wide = max(c[1] for c in cells) + 1
    scores = sorted(c[2] for c in cells)
    band = lambda v: min(4, int(5 * scores.index(v) / len(scores)))
    rects = "".join(f'<rect class="q{band(v)}" x="{c * .84:.2f}" y="{(top - r) * 1.11:.2f}" width=".8" height="1.06"><title>mean score {v:.3f} · {n} analysis cells</title></rect>' for r, c, v, n in cells)
    return f'<figure class="geo"><svg viewBox="-1 -1 {wide * .84 + 2:.1f} {(top + 1) * 1.11 + 2:.1f}" role="img" aria-label="Mumbai heat-risk scores averaged into squares of about one kilometre">{rects}</svg><figcaption><span class="scale"><i class="q0"></i><i class="q1"></i><i class="q2"></i><i class="q3"></i><i class="q4"></i></span> lower → higher, by fifths. {len(cells)} squares of about 1 km, each the mean of the analysis cells inside it. A relative score, not a temperature.</figcaption></figure>'

def hour_chart(hours, index, label, unit):
    vals = [h[index] for h in hours]; lo = min(0, min(vals)); hi = max(vals)
    y = lambda v: 150 - (v - lo) / (hi - lo) * 135
    pts = " ".join(f"{30 + h * 24},{y(v):.1f}" for h, v in enumerate(vals))
    ticks = "".join(f'<text x="{30 + h * 24}" y="188" text-anchor="middle">{h:02}</text>' for h in range(0, 24, 4))
    dots = "".join(f'<circle cx="{30 + h * 24}" cy="{y(v):.1f}" r="3"><title>{h:02}:00 · {v} {unit}</title></circle>' for h, v in enumerate(vals))
    peak = max(range(24), key=lambda i: vals[i]); low = min(range(24), key=lambda i: vals[i])
    notes = "".join(f'<text class="mark" x="{30 + i * 24}" y="{y(vals[i]) + (-8 if i == peak else 14):.1f}" text-anchor="middle">{vals[i]}</text>' for i in (peak, low))
    return f'<figure class="chart"><figcaption>{e(label)}</figcaption><svg viewBox="0 0 600 194" role="img" aria-label="{e(label)}: highest {vals[peak]} at {peak}:00, lowest {vals[low]} at {low}:00"><line x1="30" x2="582" y1="{y(0):.1f}" y2="{y(0):.1f}"/><polyline points="{pts}"/>{dots}{notes}{ticks}</svg></figure>'

def live_map(keys, flows):
    """Animated map. With one key there are no tabs. The call list is filled by js/live.js."""
    data = [{"name": flows[k][0], "nodes": flows[k][1], "calls": flows[k][2]} for k in keys]
    tabs = "" if len(keys) == 1 else '<div class="tabs" role="tablist" aria-label="Project">' + "".join(f'<button type="button" role="tab" aria-selected="{str(i == 0).lower()}">{e(flows[k][0])}</button>' for i, k in enumerate(keys)) + "</div>"
    fallback = "".join("<li>" + e(f"{flows[k][0]}: " + " → ".join(n[3] for n in flows[k][1])) + "</li>" for k in keys)
    payload = json.dumps(data).replace("</", "<\\/")
    return f'''<div class="live">{tabs}<div class="bar"><button type="button" class="run">Play</button><button type="button" class="step">Step</button>
<span class="legend"><span class="k-you">person</span><span class="k-api">API</span><span class="k-code">code</span><span class="k-model">model</span><span class="k-data">data</span><span class="k-out">result</span></span></div>
<div class="stage"></div><noscript><ul>{fallback}</ul></noscript><p class="info" aria-live="polite"></p><ol class="calls"></ol>
<p class="note">A replay drawn from the code: route, function and table names are real, example values are illustrative. No server is called.</p>
<script type="application/json">{payload}</script></div>'''

def bubbles(items, names):
    out = "".join(f'<button type="button" class="c-{c}" aria-pressed="false" data-say="{e(say)}" data-href="work/{p}.html" data-name="{e(names[p])}">{e(t)}</button>' for t, c, p, say in items)
    return f'<div class="bubbles">{out}</div><div class="bubble-card" aria-live="polite"><code>Pick a bubble</code><p>Each one comes from my projects. Drag them, or press one to see what it does.</p><a hidden href="#work">Open</a></div>'

def training_station(runs):
    """runs: {"multi": [[epoch, train, val]], "base": [...]} copied from the notebook output."""
    def chart(rows, col, title, colour, fmt):
        vals = [r[col] for r in rows]; lo, hi = min(vals), max(vals)
        if hi / lo < 1.01: lo, hi = 0, hi * 1.25
        top = min(hi, lo + 4) if col == 1 else hi
        x = lambda ep: 40 + (ep - rows[0][0]) / (rows[-1][0] - rows[0][0]) * 250
        y = lambda v: 140 - (min(v, top) - lo) / (top - lo) * 115
        pts = " ".join(f"{x(r[0]):.1f},{y(r[col]):.1f}" for r in rows)
        dots = "".join(f'<circle cx="{x(r[0]):.1f}" cy="{y(r[col]):.1f}" r="3.5"><title>epoch {r[0]}: {fmt.format(r[col])}</title></circle>' for r in rows)
        return f'<figure style="--h:{colour}"><figcaption>{e(title)}</figcaption><svg viewBox="0 0 300 165" role="img" aria-label="{e(title)}: {fmt.format(vals[0])} at the first logged epoch, {fmt.format(vals[-1])} at the last"><path d="M40 20V140H292"/><polyline points="{pts}"/>{dots}<text x="40" y="158">epoch {rows[0][0]}</text><text x="292" y="158" text-anchor="end">{rows[-1][0]}</text><text x="44" y="18">{fmt.format(vals[0])} → {fmt.format(vals[-1])}</text></svg></figure>'
    panels = ""
    for key, hidden, note in (("multi", "", "Validation loss stays near 4.1 × 10¹¹ for 31 epochs: log outputs are compared with raw prices. This flat line is the bug."),
                              ("base", " hidden", "Both losses fall here, but the inputs include the leaked column, so the fall proves nothing about real accuracy.")):
        rows = runs[key]
        panels += f'<div class="run-panel" data-run="{key}"{hidden}><div class="plots">{chart(rows, 1, "Training loss" + (" (first value off the chart)" if key == "multi" else ""), "#4dd8ff", "{:.3f}")}{chart(rows, 2, "Validation loss", "#ff7ab6", "{:,.3f}" if key == "base" else "{:.3e}")}</div><p class="note">{e(note)}</p></div>'
    return f'<div class="station"><div class="tabs" role="group" aria-label="Model"><button type="button" value="multi" aria-pressed="true">Image + table</button><button type="button" value="base" aria-pressed="false">Table only</button></div>{panels}</div>'

PREVIEWS = {  # name: (what the screenshot shows, width, height). Taken from clean clones with sample data.
    "spine": ("A 2 BHK floor plan generated in the Design screen, with the chat beside it", 1280, 860),
    "rate-matching": ("The dataset upload screen of the rate matcher", 1280, 800),
    "saathi": ("The Today view with public job listings", 1280, 800),
    "shramsetu": ("The admin home page with invented sample data", 1280, 800),
    "studio": ("Local AI Studio answering a sum with a local model", 1280, 900),
    "terrain": ("Water accumulation and drainage for a sample valley", 1280, 549),
}

def preview(name, up="", link=True):
    if name not in PREVIEWS:
        return ""
    alt, w, h = PREVIEWS[name]
    img = f'<img src="{up}assets/previews/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy">'
    return f'<figure class="shot"><a href="{up}assets/previews/{name}.webp">{img}</a><figcaption>{e(alt)}.</figcaption></figure>' if link else img

MODELS = [  # model, projects, job, where it runs, what has been measured
    ("qwen3:4b", "Spine", "Reads floor-plan requests the fixed rules cannot", "This computer (Ollama)", "16 of 18 unseen sentences"),
    ("qwen2.5:3b", "Saathi; compared in Spine", "Local drafting", "This computer (Ollama)", "10 of 18 on Spine's sentences"),
    ("deepseek-r1:1.5b", "Local AI Studio", "Chat", "This computer (Ollama)", "Not evaluated"),
    ("all-MiniLM-L6-v2", "AI Rate Matching; Local AI Studio", "Turns text into vectors for matching and search", "This computer", "Not evaluated on labelled data"),
    ("gpt-3.5-turbo", "AI Rate Matching", "Picks one of the top candidates", "OpenAI, paid", "Not evaluated"),
    ("Claude, via Claude Code", "Saathi", "Optional drafting", "Anthropic", "Not evaluated"),
    ("ResNet50 (pretrained)", "Price prediction", "Image features from satellite pictures", "This computer", "Not evaluated on its own"),
    ("Two-branch regression (mine)", "Price prediction", "Predicts price from image and table features", "Trained locally", "No valid score: target leakage"),
]

def model_table():
    head = "".join(f'<th scope="col">{h}</th>' for h in ("Model", "Project", "Job", "Runs on", "Measured"))
    rows = "".join(f'<tr><th scope="row"><code>{e(m)}</code></th>' + "".join(f"<td>{e(x)}</td>" for x in rest) + "</tr>" for m, *rest in MODELS)
    return f'<div class="scroll models"><table><tr>{head}</tr>{rows}</table></div>'
