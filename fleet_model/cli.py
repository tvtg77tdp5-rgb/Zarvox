import argparse

from .analysis import by_fleet, by_type, land_attack_salvo, summarize
from .glossary import FLEET_INFO, SHIP_TYPE_INFO, TERMS, lookup
from .simulation import simulate_availability
from .vessels import FLEET_DATA
from .web import render_static_html, run_server


def _print_summary(title, s):
    print(f"{title}")
    print(f"  vessels (total/active): {s.vessels}/{s.active}")
    print(f"  displacement (active):  {s.displacement_t:,} t")
    print(f"  strike VLS cells:       {s.strike_vls}")
    print(f"  SAM VLS cells:          {s.sam_vls}")
    print(f"  SLBM tubes:             {s.slbm_tubes}")
    print(f"  anti-ship launchers:    {s.ashm_launchers}")
    print(f"  land-attack salvo:      {s.land_attack_salvo} missiles")
    print(f"  power projection score: {s.projection:.1f}")


def cmd_summary(_args) -> None:
    _print_summary("Russian fleet — overall capability (active hulls)", summarize(FLEET_DATA))


def cmd_fleets(_args) -> None:
    for fleet, s in by_fleet(FLEET_DATA).items():
        _print_summary(f"\n{fleet} Fleet", s)


def cmd_types(_args) -> None:
    for stype, s in by_type(FLEET_DATA).items():
        _print_summary(f"\n{stype.value.upper()}s", s)


def cmd_salvo(_args) -> None:
    total = land_attack_salvo(FLEET_DATA)
    print(f"Estimated first land-attack salvo (active hulls): {total} cruise missiles")
    for fleet, s in by_fleet(FLEET_DATA).items():
        print(f"  {fleet:<10} {s.land_attack_salvo:>4}")


def cmd_simulate(args) -> None:
    result = simulate_availability(FLEET_DATA, trials=args.trials, seed=args.seed)
    print(f"Availability simulation over {result.trials} trials")
    print(f"  mean available hulls: {result.mean:.1f}")
    print(f"  stdev:                {result.stdev:.2f}")
    print(f"  p05 / p50 / p95:      {result.p05:.0f} / {result.p50:.0f} / {result.p95:.0f}")
    print(f"  min / max:            {result.min_available} / {result.max_available}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fleet_model",
        description="Capability and availability model of the Russian fleet (approximate open-source figures).",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("summary", help="overall capability summary").set_defaults(func=cmd_summary)
    sub.add_parser("fleets", help="per-fleet breakdown").set_defaults(func=cmd_fleets)
    sub.add_parser("types", help="per-ship-type breakdown").set_defaults(func=cmd_types)
    sub.add_parser("salvo", help="estimated land-attack missile salvo").set_defaults(func=cmd_salvo)
    sim = sub.add_parser("simulate", help="Monte Carlo readiness simulation")
    sim.add_argument("--trials", type=int, default=10000)
    sim.add_argument("--seed", type=int, default=None)
    sim.set_defaults(func=cmd_simulate)
    serve = sub.add_parser("serve", help="launch the web dashboard (loopback only)")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    serve.set_defaults(func=cmd_serve)
    rep = sub.add_parser("report", help="write a static HTML report (no server needed)")
    rep.add_argument("--output", default="report.html")
    rep.set_defaults(func=cmd_report)
    exp = sub.add_parser("explain", help="plain-language explanation of a term, ship type, or fleet")
    exp.add_argument("term", nargs="?", default=None)
    exp.set_defaults(func=cmd_explain)
    sub.add_parser("ships", help="list every vessel with its precise name").set_defaults(func=cmd_ships)
    return parser


def cmd_serve(args) -> None:
    run_server(host=args.host, port=args.port)


def cmd_report(args) -> None:
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(render_static_html())
    print(f"Wrote static report to {args.output}")


def cmd_ships(_args) -> None:
    print(f"{'Ship':<28} {'Class':<28} {'Type':<10} {'Fleet':<10} {'Disp t':>8}  Status")
    for v in FLEET_DATA:
        print(f"{v.name:<28} {v.klass:<28} {v.ship_type.value:<10} {v.fleet:<10} {v.displacement_t:>8,}  {v.status}")


def cmd_explain(args) -> None:
    if args.term:
        result = lookup(args.term)
        print(result if result else f"No explanation found for '{args.term}'. Try: vls, slbm, ssbn, frigate, northern ...")
        return
    print("Glossary:")
    for term, text in TERMS.items():
        print(f"  {term}: {text}")
    print("\nShip types:")
    for ship_type, (label, description) in SHIP_TYPE_INFO.items():
        print(f"  {label}: {description}")
    print("\nFleets:")
    for fleet, description in FLEET_INFO.items():
        print(f"  {fleet}: {description}")


def main(argv=None) -> None:
    args = build_parser().parse_args(argv)
    args.func(args)
