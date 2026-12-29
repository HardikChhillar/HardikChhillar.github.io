# hardikchhillar.github.io

Portfolio of Hardik Chhillar, applied AI engineer. Static pages, no framework, hosted on GitHub Pages.

## Change and build

| To change | Edit |
|---|---|
| Case-study text | `content.py` |
| Home page, metrics, skills, timeline | `home.py` |
| Code excerpts | `problems.py`, then delete `problems.json` (needs the project repos on this computer) |
| Diagrams and cards | `components.py` |
| Look | `css/site.css` (colour tokens are at the top) |

    python3 build.py               # writes index.html and work/*.html
    node --test tests/*.test.mjs   # links, sections, social tags, no phone number
    python3 -m http.server 8000    # then open http://127.0.0.1:8000

Publishing is a push to `main`.

## Where the numbers come from

| Figure | Source | Checked |
|---|---|---|
| 272,471 buildings, 27,789 cells | Heat analysis notebook output | 29 Dec 2026 |
| 70,401 log lines, 23,326 records | IIT Bombay dataset (not published) | 29 Dec 2026 |
| 16 of 18 | Spine `tools/chat_bench.py qwen3:4b` | 29 Dec 2026 |
| 472 passed, 2 failed | Spine `pytest`, uncommitted working copy | 29 Dec 2026 |
| 36 passed | Saathi `npm test` | 29 Dec 2026 |
| 60% less BOQ effort | Own report, no evidence here | not verified |
| R² 0.82 | Price notebook. Withdrawn: target leakage | invalid |

`data/` holds only aggregates: heat scores averaged into ~1 km squares, hourly traffic means, and one worked matching example. No coordinates, raw logs or client data.

`assets/Hardik_Chhillar_Resume.pdf` is the résumé with the phone number removed.
