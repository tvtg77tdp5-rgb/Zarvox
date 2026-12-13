# Russian Fleet Capability Model

> **[Open the static report: report.html](report.html)** — a self-contained dashboard (works offline, no server needed).

A small, dependency-free Python model of the Russian Navy's order of battle and
capability. Vessel figures are approximate open-source estimates, intended for
modeling and simulation rather than operational use.

## Model contents

- `fleet_model/vessels.py` — vessel records: class, type, fleet, displacement,
  armament (strike/SAM VLS cells, SLBM tubes, anti-ship launchers, torpedo-launched
  cruise missiles), status, and a readiness probability.
- `fleet_model/analysis.py` — capability aggregation: per-fleet and per-type
  summaries, displacement, missile counts, land-attack salvo estimate, and a
  readiness-weighted power-projection score.
- `fleet_model/simulation.py` — Monte Carlo simulation of how many hulls are
  deployable in a crisis, given per-vessel readiness probabilities.
- `fleet_model/cli.py` — command-line interface.

## Usage

```bash
cd russian_fleet_model
python3 -m fleet_model summary
python3 -m fleet_model fleets
python3 -m fleet_model types
python3 -m fleet_model salvo
python3 -m fleet_model simulate --trials 10000 --seed 42
python3 -m fleet_model ships                              # every vessel, precise name + class
python3 -m fleet_model explain vls                        # plain-language glossary
```

### Web dashboard

```bash
python3 -m fleet_model serve --port 8000
```

Then open http://127.0.0.1:8000 — a dashboard with capability cards, per-fleet and
per-type tables, a full **Ships** table (icon + precise name, class, type, fleet,
displacement, status, readiness for every vessel), and an interactive readiness
simulation. The server binds to loopback only. JSON API: `/api/summary`,
`/api/fleets`, `/api/types`, `/api/vessels`, `/api/info`,
`/api/simulate?trials=10000&seed=42`.

### Static report (no server)

```bash
python3 -m fleet_model report --output report.html
```

Open `report.html` in any browser — all data is embedded, so it works offline.
The committed `report.html` in this repository is generated exactly this way.

### Library

```python
from fleet_model import FLEET_DATA, summarize, by_fleet, simulate_availability

print(summarize(FLEET_DATA).land_attack_salvo)
print(simulate_availability(FLEET_DATA, trials=10000, seed=42).mean)
```

## Tests

```bash
cd russian_fleet_model
python3 -m unittest discover -s tests -v
```

## Understanding the model (plain language)

- **Displacement** — how heavy a ship is (tonnes); bigger usually means more capable.
- **VLS cells** — deck launch tubes for missiles: *strike* cells hold land/sea-attack cruise missiles (e.g. Kalibr), *SAM* cells hold air-defence missiles.
- **Land-attack salvo** — estimated cruise missiles the fleet could fire at land targets in a first wave.
- **Submarine codes** — SSBN = nuclear ballistic-missile submarine (strategic deterrent), SSGN = nuclear cruise-missile submarine, SSN = nuclear attack submarine, SSK = diesel submarine (Kilo class).
- **Readiness** — probability a ship is deployable right now; the power-projection score scales each ship type's weight by readiness.

The web dashboard includes an **About this model** section with ship-type icons,
fleet descriptions and a full glossary. On the CLI:

```bash
python3 -m fleet_model explain          # everything
python3 -m fleet_model explain vls        # one term
```

## Notes

- Only hulls with status `active` or `building` count toward capability totals;
  `refit`, `reserve`, `damaged`, and `sunk` hulls are tracked but excluded.
- The land-attack salvo counts strike VLS cells plus torpedo-launched cruise
  missiles on active hulls.
- The power-projection score is a weighted sum of active hulls by ship type,
  scaled by readiness (weights in `analysis.PROJECTION_WEIGHTS`).
