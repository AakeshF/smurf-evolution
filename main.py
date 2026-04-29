#!/usr/bin/env python3
"""
main.py -- Smurf Evolution Simulation CLI

Usage:
    python main.py                        # Run interactive mode
    python main.py --run                  # Run full simulation, print timeline
    python main.py --year -3000           # Query state at 3000 BCE
    python main.py --epoch "The Blue Dawn"# Full epoch narrative
    python main.py --all-epochs           # Print all epoch narratives
    python main.py --full-history         # Complete narrative history
    python main.py --population           # Population chart (ASCII)
    python main.py --traits               # Trait penetrance chart (ASCII)
    python main.py --tech                 # Technology timeline (ASCII)
    python main.py --culture              # Cultural evolution timeline (ASCII)
    python main.py --conflicts            # Conflict timeline (ASCII)
    python main.py --dashboard            # Full ASCII dashboard
    python main.py --plot                 # Matplotlib dashboard (requires matplotlib)
    python main.py --plot --save FILE     # Save plot to file
    python main.py --forward YEAR STEPS   # Step forward from year
    python main.py --timeline             # Print all events in order
    python main.py --turning-points       # List all turning points
"""

import sys
import os
import argparse
import textwrap

# Ensure our directory is on the path
sys.path.insert(0, os.path.dirname(__file__))

from simulation import SmurfSimulation
from narrative import (
    full_report,
    brief_narrative,
    epoch_narrative,
    full_history,
    one_liner,
)
from visualization import (
    ascii_population_chart,
    ascii_trait_timeline,
    ascii_tech_timeline,
    ascii_epoch_comparison,
    ascii_conflict_timeline,
    ascii_culture_timeline,
    ascii_full_dashboard,
    matplotlib_full_dashboard,
    matplotlib_population_chart,
)
from epochs import EPOCHS, TURNING_POINTS, epoch_at_year
from culture import culture_narrative, culture_snapshot
from population import population_summary


BANNER = r"""
  ___                  __   _____                  _           _   _
 / __|_ __ _  _ _ _  / _| | __\ \   _____ ___  __| |_  ___ __| |_(_)___ _ _
 \__ \ '  \ || | '_|  _|  | _|\ \ / / _ \ | |/ _` | || / _|  _| | / _ \ ' \
 |___/_|_|_\_,_|_|  |_|   |___|\_V_/\___/_|_|\__,_|\_,_\__|\__|_|_\___/_||_|

    Homo smurficus: 1,500,000 BCE to Present
    A scientifically-grounded evolutionary simulation
"""


def fmt_year(year: int) -> str:
    if year < 0:
        return f"{abs(year):,} BCE"
    return f"{year} CE"


def print_banner():
    print(BANNER)


def run_interactive(sim: SmurfSimulation):
    """Interactive query mode."""
    print_banner()
    print("  Simulation ready. Commands:")
    print("    year <N>       Query year (negative=BCE, e.g. 'year -3000')")
    print("    epoch <name>   Query epoch by name fragment")
    print("    epochs         List all epochs")
    print("    events         List all turning points")
    print("    forward <year> [steps]  Step forward from year")
    print("    pop            ASCII population chart")
    print("    traits         ASCII trait chart")
    print("    tech           Technology timeline")
    print("    culture <year> Culture snapshot for year")
    print("    conflicts      Conflict timeline")
    print("    history        Full narrative history")
    print("    dashboard      Full ASCII dashboard")
    print("    plot           Matplotlib dashboard")
    print("    quit           Exit")
    print()

    while True:
        try:
            cmd = input("smurf> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not cmd:
            continue

        parts = cmd.split()
        verb = parts[0].lower()

        if verb in ("quit", "exit", "q"):
            print("Smurfily done.")
            break

        elif verb == "year":
            if len(parts) < 2:
                print("Usage: year <N>  (negative=BCE)")
                continue
            try:
                year = int(parts[1])
                state = sim.query(year)
                print(full_report(state))
            except ValueError:
                print("Invalid year.")

        elif verb == "brief":
            if len(parts) < 2:
                print("Usage: brief <N>")
                continue
            try:
                year = int(parts[1])
                state = sim.query(year)
                print(brief_narrative(state))
            except ValueError:
                print("Invalid year.")

        elif verb == "epoch":
            if len(parts) < 2:
                print("Usage: epoch <name fragment>")
                continue
            query = " ".join(parts[1:]).lower()
            matches = [e for e in EPOCHS if query in e.name.lower()]
            if not matches:
                print(f"No epoch matching '{query}'. Available epochs:")
                for e in EPOCHS:
                    print(f"  {e.name}")
            else:
                for epoch in matches:
                    print(epoch_narrative(epoch, sim))

        elif verb == "epochs":
            print("\n  All Epochs:")
            print("  " + "-" * 60)
            for epoch in sorted(EPOCHS, key=lambda e: e.start_year):
                print(f"  {fmt_year(epoch.start_year):<22} - {fmt_year(epoch.end_year):<16}  {epoch.name}")
            print()

        elif verb == "events":
            print("\n  All Turning Points:")
            print("  " + "-" * 60)
            for tp in sorted(TURNING_POINTS, key=lambda t: t.year):
                tag = "[CRISIS] " if tp.crisis else "         "
                print(f"  {tag}{fmt_year(tp.year):<22}  {tp.name}")
            print()

        elif verb == "forward":
            if len(parts) < 2:
                print("Usage: forward <year> [steps]")
                continue
            try:
                year = int(parts[1])
                steps = int(parts[2]) if len(parts) > 2 else 10
                sim.run_forward(year, steps=steps, step_size=10_000, print_output=True)
            except ValueError:
                print("Invalid arguments.")

        elif verb == "pop":
            print(ascii_population_chart(sim))

        elif verb == "traits":
            print(ascii_trait_timeline(sim))

        elif verb == "tech":
            print(ascii_tech_timeline(sim))

        elif verb == "culture":
            year = int(parts[1]) if len(parts) > 1 else 2026
            print(culture_narrative(year))

        elif verb == "conflicts":
            print(ascii_conflict_timeline(sim))

        elif verb == "history":
            print(full_history(sim))

        elif verb == "dashboard":
            print(ascii_full_dashboard(sim))

        elif verb == "plot":
            save = parts[1] if len(parts) > 1 else None
            matplotlib_full_dashboard(sim, save_path=save)

        else:
            print(f"Unknown command: '{verb}'. Type 'quit' to exit.")


def main():
    parser = argparse.ArgumentParser(
        description="Smurf Evolutionary Simulation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""
        Examples:
          python main.py --run
          python main.py --year -50000
          python main.py --epoch "Blue Dawn"
          python main.py --full-history
          python main.py --dashboard
          python main.py --plot --save smurf_evolution.png
          python main.py --forward -100000 20
        """)
    )

    parser.add_argument("--run", action="store_true",
                        help="Run simulation and print population timeline")
    parser.add_argument("--year", type=int, metavar="YEAR",
                        help="Query detailed state at given year (negative=BCE)")
    parser.add_argument("--brief", type=int, metavar="YEAR",
                        help="Brief one-paragraph summary at given year")
    parser.add_argument("--epoch", type=str, metavar="NAME",
                        help="Full narrative for named epoch")
    parser.add_argument("--all-epochs", action="store_true",
                        help="Print summaries for all epochs")
    parser.add_argument("--full-history", action="store_true",
                        help="Complete narrative history of all epochs")
    parser.add_argument("--population", action="store_true",
                        help="ASCII population chart")
    parser.add_argument("--traits", action="store_true",
                        help="ASCII trait penetrance chart")
    parser.add_argument("--tech", action="store_true",
                        help="ASCII technology timeline")
    parser.add_argument("--culture", type=int, metavar="YEAR",
                        help="Cultural snapshot at given year")
    parser.add_argument("--culture-timeline", action="store_true",
                        help="ASCII cultural evolution timeline")
    parser.add_argument("--conflicts", action="store_true",
                        help="Conflict timeline")
    parser.add_argument("--dashboard", action="store_true",
                        help="Full ASCII dashboard")
    parser.add_argument("--plot", action="store_true",
                        help="Matplotlib visualization (requires matplotlib)")
    parser.add_argument("--save", type=str, metavar="FILE",
                        help="Save matplotlib chart to file instead of displaying")
    parser.add_argument("--forward", type=int, nargs="+", metavar="YEAR",
                        help="Step forward from YEAR [STEPS] [STEP_SIZE]")
    parser.add_argument("--timeline", action="store_true",
                        help="Print all events in chronological order")
    parser.add_argument("--turning-points", action="store_true",
                        help="List all turning points with details")
    parser.add_argument("--interactive", "-i", action="store_true",
                        help="Launch interactive mode")
    parser.add_argument("--verbose", "-v", action="store_true",
                        help="Verbose simulation output")

    args = parser.parse_args()

    # If no args given, go interactive
    if len(sys.argv) == 1:
        sim = SmurfSimulation()
        sim.run(verbose=True)
        run_interactive(sim)
        return

    print_banner()

    sim = SmurfSimulation()

    if args.verbose or args.run:
        sim.run(verbose=True)
    else:
        sim.run(verbose=False)

    if args.run:
        print("\n  POPULATION TIMELINE (sampled every 50,000 years):")
        print("  " + "-" * 60)
        for state in sim.record.states[::50]:
            print("  " + population_summary(state))
        print()

    if args.year is not None:
        state = sim.query(args.year)
        print(full_report(state))

    if args.brief is not None:
        state = sim.query(args.brief)
        print(brief_narrative(state))

    if args.epoch:
        query = args.epoch.lower()
        matches = [e for e in EPOCHS if query in e.name.lower()]
        if not matches:
            print(f"No epoch matching '{args.epoch}'. Available:")
            for e in sorted(EPOCHS, key=lambda e: e.start_year):
                print(f"  {e.name}")
        else:
            for epoch in matches:
                print(epoch_narrative(epoch, sim))

    if args.all_epochs:
        for epoch in sorted(EPOCHS, key=lambda e: e.start_year):
            print(epoch_narrative(epoch, sim))

    if args.full_history:
        print(full_history(sim))

    if args.population:
        print(ascii_population_chart(sim))

    if args.traits:
        print(ascii_trait_timeline(sim))

    if args.tech:
        print(ascii_tech_timeline(sim))

    if args.culture is not None:
        print(culture_narrative(args.culture))

    if args.culture_timeline:
        print(ascii_culture_timeline(sim))

    if args.conflicts:
        print(ascii_conflict_timeline(sim))

    if args.dashboard:
        print(ascii_full_dashboard(sim))

    if args.plot:
        matplotlib_full_dashboard(sim, save_path=args.save)

    if args.forward:
        from_year = args.forward[0]
        steps = args.forward[1] if len(args.forward) > 1 else 10
        step_size = args.forward[2] if len(args.forward) > 2 else 10_000
        print(f"\n  Stepping forward from {fmt_year(from_year)}, {steps} steps of {step_size:,} years:")
        print("  " + "-" * 70)
        sim.run_forward(from_year, steps=steps, step_size=step_size, print_output=True)

    if args.timeline:
        print("\n  COMPLETE SMURF TIMELINE:")
        print("  " + "=" * 60)
        events = sim.timeline()
        for ev in events:
            tag = f"[{ev['type'].upper():<12}]"
            print(f"  {ev['year_label']:<22} {tag} {ev['name']}")
        print()

    if args.turning_points:
        print("\n  ALL TURNING POINTS:")
        print("  " + "=" * 60)
        for tp in sorted(TURNING_POINTS, key=lambda t: t.year):
            crisis_tag = " *** CRISIS ***" if tp.crisis else ""
            print(f"\n  {fmt_year(tp.year)}: {tp.name}{crisis_tag}")
            for line in textwrap.wrap(tp.description, width=65):
                print(f"    {line}")
            print(f"    Population delta: {tp.population_delta_pct:+.0%}")
            if tp.tech_unlock:
                print(f"    Tech unlock: {tp.tech_unlock}")
            if tp.social_unlock:
                print(f"    Social unlock: {tp.social_unlock}")

    if args.interactive:
        run_interactive(sim)


if __name__ == "__main__":
    main()
