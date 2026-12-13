import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .analysis import by_fleet, by_type, summarize
from .glossary import FLEET_INFO, SHIP_TYPE_INFO, TERMS
from .icons import BANNER, SHIP_ICONS
from .simulation import simulate_availability
from .vessels import FLEET_DATA

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Russian Fleet Model</title>
<style>
 body { font-family: system-ui, sans-serif; margin: 2rem; color: #1a1a2e; background: #f7f8fa; }
 h1 { margin-bottom: 0.25rem; }
 .sub { color: #666; margin-top: 0; }
 .cards { display: flex; flex-wrap: wrap; gap: 1rem; margin: 1rem 0; }
 .card { background: #fff; border: 1px solid #ddd; border-radius: 8px; padding: 0.75rem 1.25rem; min-width: 140px; }
 .card .k { font-size: 0.8rem; color: #666; }
 .card .v { font-size: 1.4rem; font-weight: 600; }
 table { border-collapse: collapse; margin: 0.5rem 0 1.5rem; background: #fff; }
 th, td { border: 1px solid #ddd; padding: 6px 12px; text-align: right; }
 th:first-child, td:first-child { text-align: left; }
 th { background: #eef0f4; }
 form { margin: 0.5rem 0; }
 input { width: 9rem; padding: 4px 6px; }
 button { padding: 5px 14px; }
 #sim-result { font-weight: 600; margin-top: 0.5rem; }
</style>
</head>
<body>
BANNER_PLACEHOLDER
<h1>Russian Fleet Capability Model</h1>
<p class="sub">Approximate open-source figures &middot; active hulls only &middot; plain-language explanations below</p>
<div class="cards" id="cards"></div>
<h2>Fleets</h2>
<table id="fleets"></table>
<h2>Ship types</h2>
<table id="types"></table>
<h2>Ships</h2>
<table id="ships"></table>
<h2>Readiness simulation</h2>
<form id="sim">
  <label>Trials <input id="trials" type="number" value="10000" min="1" max="1000000"></label>
  <label>Seed <input id="seed" type="number" placeholder="random"></label>
  <button type="submit">Run</button>
</form>
<div id="sim-result"></div>
<h2>About this model</h2>
<p>This dashboard summarizes an approximate picture of the Russian Navy: which ships exist, which fleet they belong to, what weapons they carry, and how many could realistically put to sea. Numbers are open-source estimates, not exact counts.</p>
<h3>Fleets</h3>
<ul id="fleet-info"></ul>
<h3>Ship types</h3>
<ul id="type-info"></ul>
<h3>Glossary</h3>
<dl id="glossary"></dl>
<script>
const fmt = n => Number(n).toLocaleString();
async function get(url) {
  if (window.__DATA__ && url in window.__DATA__) return window.__DATA__[url];
  const r = await fetch(url); return r.json();
}
function renderTable(id, rows, cols) {
  const t = document.getElementById(id);
  t.innerHTML = '<tr>' + cols.map(c => `<th>${c[1]}</th>`).join('') + '</tr>' +
    rows.map(r => '<tr>' + cols.map(c => {
      const v = r[c[0]];
      if (c[0] === 'icon') return `<td style="text-align:center">${v}</td>`;
      return `<td>${typeof v === 'number' ? fmt(Math.round(v * 10) / 10) : v}</td>`;
    }).join('') + '</tr>').join('');
}
const cols = [['name','Name'],['active','Active'],['displacement_t','Displacement t'],['strike_vls','Strike VLS'],['sam_vls','SAM VLS'],['slbm_tubes','SLBM'],['ashm_launchers','AShM'],['land_attack_salvo','Salvo'],['projection','Projection']];
async function load() {
  const s = await get('/api/summary');
  document.getElementById('cards').innerHTML = [
    ['Active hulls', s.active + ' / ' + s.vessels],
    ['Displacement', fmt(s.displacement_t) + ' t'],
    ['Land-attack salvo', fmt(s.land_attack_salvo)],
    ['SLBM tubes', fmt(s.slbm_tubes)],
    ['Projection', s.projection]
  ].map(([k, v]) => `<div class="card"><div class="k">${k}</div><div class="v">${v}</div></div>`).join('');
  renderTable('fleets', await get('/api/fleets'), cols);
  renderTable('types', await get('/api/types'), cols);
  const shipCols = [['icon',''],['name','Ship'],['class','Class'],['type','Type'],['fleet','Fleet'],['displacement_t','Displacement t'],['status','Status'],['readiness','Readiness']];
  renderTable('ships', await get('/api/vessels'), shipCols);
  const info = await get('/api/info');
  document.getElementById('fleet-info').innerHTML =
    Object.entries(info.fleets).map(([k, v]) => `<li><b>${k} Fleet</b> — ${v}</li>`).join('');
  document.getElementById('type-info').innerHTML =
    info.ship_types.map(t => `<li>${t.icon}<br><b>${t.label}</b> — ${t.description}</li>`).join('');
  document.getElementById('glossary').innerHTML =
    Object.entries(info.terms).map(([k, v]) => `<dt><b>${k}</b></dt><dd>${v}</dd>`).join('');
}
document.getElementById('sim').addEventListener('submit', async e => {
  e.preventDefault();
  const out = document.getElementById('sim-result');
  if (window.__STATIC_SIM__) {
    const r = window.__STATIC_SIM__;
    out.textContent = `(precomputed, seed ${r.seed}, ${r.trials} trials) mean ${r.mean} hulls (stdev ${r.stdev}), p05/p50/p95 = ${r.p05}/${r.p50}/${r.p95}, min/max ${r.min_available}/${r.max_available}`;
    return;
  }
  const trials = document.getElementById('trials').value;
  const seed = document.getElementById('seed').value;
  const r = await get(`/api/simulate?trials=${trials}&seed=${seed}`);
  if (r.error) { out.textContent = 'Error: ' + r.error; return; }
  out.textContent =
    `mean ${r.mean} hulls (stdev ${r.stdev}), p05/p50/p95 = ${r.p05}/${r.p50}/${r.p95}, min/max ${r.min_available}/${r.max_available}`;
});
load();
</script>
</body>
</html>
"""


def vessel_payload(v):
    return {
        "name": v.name,
        "class": v.klass,
        "type": v.ship_type.value,
        "icon": SHIP_ICONS[v.ship_type],
        "fleet": v.fleet,
        "displacement_t": v.displacement_t,
        "status": v.status,
        "readiness": v.readiness,
    }


def info_payload():
    return {
        "terms": TERMS,
        "fleets": FLEET_INFO,
        "ship_types": [
            {
                "type": t.value,
                "label": label,
                "description": description,
                "icon": SHIP_ICONS[t],
            }
            for t, (label, description) in SHIP_TYPE_INFO.items()
        ],
    }


def summary_payload(name, s):
    return {
        "name": name,
        "vessels": s.vessels,
        "active": s.active,
        "displacement_t": s.displacement_t,
        "strike_vls": s.strike_vls,
        "sam_vls": s.sam_vls,
        "slbm_tubes": s.slbm_tubes,
        "ashm_launchers": s.ashm_launchers,
        "land_attack_salvo": s.land_attack_salvo,
        "projection": round(s.projection, 2),
    }


class FleetHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, status=200):
        self._send(status, json.dumps(obj).encode(), "application/json")

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        try:
            if path == "/":
                self._send(200, PAGE.replace("BANNER_PLACEHOLDER", BANNER).encode(), "text/html; charset=utf-8")
            elif path == "/api/summary":
                self._json(summary_payload("All fleets", summarize(FLEET_DATA)))
            elif path == "/api/fleets":
                self._json([
                    summary_payload(fleet, s)
                    for fleet, s in by_fleet(FLEET_DATA).items()
                ])
            elif path == "/api/types":
                self._json([
                    summary_payload(t.value, s)
                    for t, s in by_type(FLEET_DATA).items()
                ])
            elif path == "/api/info":
                self._json(info_payload())
            elif path == "/api/vessels":
                self._json([vessel_payload(v) for v in FLEET_DATA])
            elif path == "/api/simulate":
                qs = parse_qs(parsed.query)
                trials = min(int(qs.get("trials", ["10000"])[0]), 1_000_000)
                seed_raw = qs.get("seed", [""])[0]
                seed = int(seed_raw) if seed_raw else None
                r = simulate_availability(FLEET_DATA, trials=trials, seed=seed)
                self._json({
                    "trials": r.trials,
                    "mean": round(r.mean, 2),
                    "stdev": round(r.stdev, 2),
                    "p05": r.p05,
                    "p50": r.p50,
                    "p95": r.p95,
                    "min_available": r.min_available,
                    "max_available": r.max_available,
                })
            else:
                self._json({"error": "not found"}, status=404)
        except (ValueError, KeyError) as exc:
            self._json({"error": str(exc)}, status=400)


def make_server(host="127.0.0.1", port=8000):
    return ThreadingHTTPServer((host, port), FleetHandler)


def build_static_data():
    return {
        "/api/summary": summary_payload("All fleets", summarize(FLEET_DATA)),
        "/api/fleets": [
            summary_payload(fleet, s) for fleet, s in by_fleet(FLEET_DATA).items()
        ],
        "/api/types": [
            summary_payload(t.value, s) for t, s in by_type(FLEET_DATA).items()
        ],
        "/api/info": info_payload(),
        "/api/vessels": [vessel_payload(v) for v in FLEET_DATA],
    }


def static_simulation(seed=42, trials=10000):
    r = simulate_availability(FLEET_DATA, trials=trials, seed=seed)
    return {
        "seed": seed,
        "trials": r.trials,
        "mean": round(r.mean, 2),
        "stdev": round(r.stdev, 2),
        "p05": r.p05,
        "p50": r.p50,
        "p95": r.p95,
        "min_available": r.min_available,
        "max_available": r.max_available,
    }


def render_static_html():
    page = PAGE.replace("BANNER_PLACEHOLDER", BANNER)
    inject = (
        "<script>window.__DATA__="
        + json.dumps(build_static_data())
        + ";window.__STATIC_SIM__="
        + json.dumps(static_simulation())
        + ";</script>\n"
    )
    return page.replace("</head>", inject + "</head>", 1)


def run_server(host="127.0.0.1", port=8000):
    server = make_server(host, port)
    print(f"Fleet model dashboard: http://{host}:{server.server_address[1]} (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
