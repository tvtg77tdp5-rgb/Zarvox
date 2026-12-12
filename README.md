# Russian Fleet Capability Model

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
```

## Tests

```bash
cd russian_fleet_model
python3 -m unittest discover -s tests -v
```

## Notes

- Only hulls with status `active` or `building` count toward capability totals;
  `refit`, `reserve`, `damaged`, and `sunk` hulls are tracked but excluded.
- The land-attack salvo counts strike VLS cells plus torpedo-launched cruise
  missiles on active hulls.
- The power-projection score is a weighted sum of active hulls by ship type,
  scaled by readiness (weights in `analysis.PROJECTION_WEIGHTS`).
