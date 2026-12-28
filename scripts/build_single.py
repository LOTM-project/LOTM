#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Build site/lotm.html: one self-contained, searchable page with all entries embedded."""
import json, os, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "api" / "lotm.json").read_text())
payload = json.dumps(data).replace("</", "<\\/")
TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>LOTM: Living Off the Model</title>
<meta name="claude:search" content="A searchable reference catalog of legitimate AI agents and coding CLIs whose built-in features give remote access to a computer, with documented commands, preconditions, detection ideas and mitigations. Filter by tool or category and open an entry for details. Plain blue and gray reference layout, similar to LOLBAS or GTFOBins for AI tools.">
<style>
:root{--ink:#1f2933;--mute:#52606d;--line:#cbd2d9;--bg:#f5f7fa;--card:#fff;--blue:#1b3a5c;--acc:#1f5fa8}
*{box-sizing:border-box}body{margin:0;font:15px/1.55 system-ui,-apple-system,Segoe UI,sans-serif;color:var(--ink);background:var(--bg)}
header{background:var(--blue);color:#fff;padding:28px 20px}header .w,main{max-width:68rem;margin:0 auto}
h1{margin:0 0 6px;font-size:1.6rem}header p{margin:0;color:#d9e2ec;max-width:48rem}
main{padding:20px}.bar{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px}
input,select{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:6px;background:#fff}input{flex:1;min-width:14rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(19rem,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px;text-align:left;cursor:pointer;font:inherit;color:inherit}
.card:hover,.card:focus-visible{border-color:var(--acc);outline:none}.card h2{margin:0 0 4px;font-size:1.05rem;color:var(--blue)}
.card p{margin:6px 0 0;color:var(--mute);font-size:.9rem}.tag{display:inline-block;background:#e4e9f0;border-radius:4px;padding:1px 7px;font-size:.78rem;margin:2px 4px 2px 0;color:#334e68}
.tag.v{background:#fff3d6}.detail{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:20px}
.detail h2{color:var(--blue);margin-top:0}.detail h3{margin:22px 0 6px;color:var(--blue);font-size:1.02rem}
code{background:#eef1f5;padding:1px 5px;border-radius:3px;font:13px ui-monospace,Menlo,Consolas,monospace;word-break:break-word}
.cmd{border-top:1px solid var(--line);padding-top:12px;margin-top:12px}button.back{font:inherit;background:none;border:0;color:var(--acc);cursor:pointer;padding:0;margin-bottom:12px}
a{color:var(--acc)}.note{background:#eef4fb;border-left:3px solid var(--acc);padding:10px 12px;margin:16px 0;border-radius:0 6px 6px 0;font-size:.9rem}
footer{max-width:68rem;margin:0 auto;padding:10px 20px 40px;color:var(--mute);font-size:.85rem}ul{padding-left:1.2rem}
</style></head><body>
<header><div class="w"><h1>LOTM: Living Off the Model</h1>
<p>Legitimate AI agents and coding CLIs that ship features giving remote access to a machine, with detection and mitigation notes for defenders.</p></div></header>
<main id="app"></main>
<footer>Untested unless an entry says <b>tested</b>. Results may vary. Provided as is, without warranty. The maintainers are not responsible for the results of use or misuse. Use only on systems you own or are authorized to test. Product names, trademarks and registered marks belong to their owners, and this project is not affiliated with or endorsed by them. MITRE ATT&amp;CK is a registered trademark of The MITRE Corporation. Not legal, compliance or security advice. Full text: <a href="__REPO__NOTICE.md">NOTICE.md</a>.</footer>
<script id="d" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('d').textContent),app=document.getElementById('app');
const REPO='__REPO__';
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const slug=e=>e.Slug.toLowerCase();let q='',cat='';
const cats=[...new Set(D.flatMap(e=>e.Commands.map(c=>c.Category)))].sort();
function list(){
  const hit=D.filter(e=>(!cat||e.Commands.some(c=>c.Category===cat))&&JSON.stringify(e).toLowerCase().includes(q.toLowerCase()));
  app.innerHTML=`<div class="bar"><input id="q" placeholder="Search tools, commands, hostnames" value="${esc(q)}" aria-label="Search"><select id="c" aria-label="Category"><option value="">All categories</option>${cats.map(c=>`<option ${c===cat?'selected':''}>${esc(c)}</option>`).join('')}</select></div>
  <div class="grid">${hit.map(e=>`<button class="card" data-s="${slug(e)}"><h2>${esc(e.Name)}</h2><span class="tag">${esc(e.Vendor)}</span><span class="tag v">${esc(e.Verification.Status)}</span><p>${esc(e.Description.slice(0,170))}${e.Description.length>170?'…':''}</p><p>${[...new Set(e.Commands.map(c=>c.Category))].map(c=>`<span class="tag">${esc(c)}</span>`).join('')}</p></button>`).join('')||'<p>No matches.</p>'}</div>`;
  const qi=document.getElementById('q');qi.oninput=()=>{q=qi.value;const p=qi.selectionStart;list();const n=document.getElementById('q');n.focus();n.setSelectionRange(p,p)};
  document.getElementById('c').onchange=e=>{cat=e.target.value;list()};
  app.querySelectorAll('.card').forEach(b=>b.onclick=()=>{location.hash=b.dataset.s});
}
function detail(e){
  const li=a=>a.map(x=>`<li>${x}</li>`).join('');
  app.innerHTML=`<div class="detail"><button class="back" id="b">← All entries</button><h2>${esc(e.Name)}</h2><p>${esc(e.Description)}</p>
  <div class="note"><b>Verification:</b> ${esc(e.Verification.Status)} (${esc(e.Verification.Date)}). ${esc(e.Verification.Basis)}</div>
  <h3>Commands</h3>${e.Commands.map(c=>`<div class="cmd"><code>${esc(c.Command)}</code><p>${esc(c.Description)}</p><p><b>Use case:</b> ${esc(c.Usecase)}</p><p><span class="tag">${esc(c.Category)}</span><span class="tag">${esc(c.MitreID)}</span><span class="tag">${esc(c.Privileges)}</span><span class="tag">${esc(c.OperatingSystem)}</span></p><b>Preconditions</b><ul>${li(c.Preconditions.map(esc))}</ul></div>`).join('')}
  <h3>Artifacts</h3><ul>${li((e.Artifacts||[]).map(a=>`${esc(a.Type)}: <code>${esc(a.Value)}</code> ${esc(a.Note||'')}`))}</ul>
  <h3>Detection</h3><ul>${li(e.Detection.flatMap(d=>Object.entries(d).map(([k,v])=>k==='Sigma'?`Sigma: <a href="${REPO}${esc(v)}">${esc(v)}</a>`:`${esc(k)}: ${esc(v)}`)))}</ul>
  <h3>Mitigation</h3><ul>${li(e.Mitigation.map(m=>`<b>${esc(m.Control)}</b>: ${esc(m.Description)}`))}</ul>
  <h3>Resources</h3><ul>${li(e.Resources.map(r=>`<a href="${esc(r.Link)}">${esc(r.Link)}</a>`))}</ul></div>`;
  document.getElementById('b').onclick=()=>{location.hash=''};
}
function route(){const s=location.hash.slice(1),e=D.find(x=>slug(x)===s);e?detail(e):list();window.scrollTo(0,0)}
addEventListener('hashchange',route);route();
</script></body></html>"""
out = root / "site"
out.mkdir(exist_ok=True)
(out / "lotm.html").write_text(TEMPLATE.replace("__DATA__", payload).replace("__REPO__", "https://github.com/" + os.environ.get("GITHUB_REPOSITORY", "LOTM-project/lotm-project.github.io") + "/blob/main/"))
print("wrote site/lotm.html", len(TEMPLATE) + len(payload), "bytes")
