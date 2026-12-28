#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Generate api/lotm.json, api/lotm.csv and a static site in site/ from yml/."""
import csv, html, json, os, pathlib, yaml

root = pathlib.Path(__file__).resolve().parent.parent
entries = []
for f in sorted((root / "yml").rglob("*.yml")):
    d = yaml.safe_load(f.read_text())
    d["Slug"] = f.stem
    d["Category"] = f.parent.name
    entries.append(d)

(root / "api").mkdir(exist_ok=True)
(root / "api" / "lotm.json").write_text(json.dumps(entries, indent=2) + "\n")
with open(root / "api" / "lotm.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Name", "Vendor", "Command", "Category", "MitreID", "Privileges", "OperatingSystem", "Verification"])
    for e in entries:
        for c in e["Commands"]:
            w.writerow([e["Name"], e["Vendor"], c["Command"], c["Category"], c["MitreID"], c["Privileges"], c["OperatingSystem"], e["Verification"]["Status"]])

REPO = "https://github.com/" + os.environ.get("GITHUB_REPOSITORY", "LOTM-project/lotm-project.github.io") + "/blob/main/"
esc = html.escape
CSS = ("body{font:16px/1.5 system-ui,sans-serif;max-width:60rem;margin:2rem auto;padding:0 1rem;color:#1f2933}"
       "h1,h2,h3{color:#1b3a5c}code,pre{background:#eef1f5;padding:.1rem .3rem;border-radius:3px}"
       "table{border-collapse:collapse;width:100%}td,th{border:1px solid #cbd2d9;padding:.4rem;text-align:left;vertical-align:top}"
       "th{background:#e4e9f0}.tag{background:#d9e2ec;border-radius:3px;padding:0 .4rem;font-size:.85em}a{color:#1f5fa8}")

FOOTER = ("Untested unless the entry says tested. Results may vary. Provided as is, without warranty. The maintainers are not responsible for the results of use or misuse. "
          "Product names, trademarks and registered marks belong to their owners, and this project is not affiliated with or endorsed by them. "
          f"Full text: <a href='{REPO}NOTICE.md'>NOTICE.md</a>.")


def page(title, body):
    return f"<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>{esc(title)}</title><style>{CSS}</style><body>{body}<hr><p><small>{FOOTER}</small></p></body></html>"

site = root / "site"
(site / "entries").mkdir(parents=True, exist_ok=True)
rows = "".join(
    f"<tr><td><a href='entries/{e['Slug']}.html'>{esc(e['Name'])}</a></td><td>{esc(e['Vendor'])}</td>"
    f"<td>{len(e['Commands'])}</td><td><span class=tag>{esc(e['Verification']['Status'])}</span></td></tr>" for e in entries)
(site / "index.html").write_text(page("LOTM", f"<h1>LOTM: Living Off the Model</h1><p>A curated catalog of legitimate AI agents, CLIs and model runtimes whose built-in features provide remote access on an endpoint, with detection and mitigation guidance. See the repository NOTICE for scope and disclaimers.</p><table><tr><th>Tool<th>Vendor<th>Documented commands<th>Verification</tr>{rows}</table>"))

for e in entries:
    cmds = "".join(
        f"<h3><code>{esc(c['Command'])}</code></h3><p>{esc(c['Description'])}</p><p><b>Use case:</b> {esc(c['Usecase'])}</p>"
        f"<p><span class=tag>{esc(c['Category'])}</span> <span class=tag>{esc(c['MitreID'])}</span> <span class=tag>{esc(c['Privileges'])}</span> <span class=tag>{esc(c['OperatingSystem'])}</span></p>"
        f"<p><b>Preconditions:</b></p><ul>{''.join(f'<li>{esc(p)}</li>' for p in c['Preconditions'])}</ul>" for c in e["Commands"])
    art = "".join(f"<li>{esc(a['Type'])}: <code>{esc(a['Value'])}</code> {esc(a.get('Note',''))}</li>" for a in e.get("Artifacts", []))
    det = "".join(
        f"<li>Sigma: <a href='{REPO}{esc(v)}'>{esc(v)}</a></li>" if k == "Sigma" else f"<li>{esc(k)}: {esc(v)}</li>"
        for d in e["Detection"] for k, v in d.items())
    mit = "".join(f"<li><b>{esc(m['Control'])}</b>: {esc(m['Description'])}</li>" for m in e["Mitigation"])
    res = "".join(f"<li><a href='{esc(r['Link'])}'>{esc(r['Link'])}</a></li>" for r in e["Resources"])
    v = e["Verification"]
    body = (f"<p><a href='../index.html'>All entries</a></p><h1>{esc(e['Name'])}</h1><p>{esc(e['Description'])}</p>"
            f"<p><b>Verification:</b> {esc(v['Status'])} ({esc(v['Date'])}). {esc(v['Basis'])}</p><h2>Commands</h2>{cmds}"
            f"<h2>Artifacts</h2><ul>{art}</ul><h2>Detection</h2><ul>{det}</ul><h2>Mitigation</h2><ul>{mit}</ul><h2>Resources</h2><ul>{res}</ul>")
    (site / "entries" / f"{e['Slug']}.html").write_text(page(e["Name"], body))
print(f"built {len(entries)} entries")
