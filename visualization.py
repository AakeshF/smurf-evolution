"""
visualization.py -- Smurf Evolution Visualization

Provides two rendering modes:
  1. ASCII charts (always available, no dependencies)
  2. Matplotlib plots (when matplotlib is installed)

Charts available:
  - Population over time
  - Trait penetrance timeline
  - Technology unlock timeline
  - Epoch population comparison
  - Conflict impact timeline
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from typing import List, Optional, Tuple, TYPE_CHECKING
import math

if TYPE_CHECKING:
    from simulation import SmurfSimulation
from population import PopulationState


# ---------------------------------------------------------------------------
# ASCII chart engine
# ---------------------------------------------------------------------------

def _sparkline(values: List[float], width: int = 60) -> str:
    """Render a list of values as a Unicode sparkline."""
    if not values:
        return ""
    blocks = " _▁▂▃▄▅▆▇█"
    mn, mx = min(values), max(values)
    if mx == mn:
        return blocks[4] * min(len(values), width)
    # Downsample to width
    if len(values) > width:
        step = len(values) / width
        values = [values[int(i * step)] for i in range(width)]
    result = ""
    for v in values:
        idx = int((v - mn) / (mx - mn) * 8)
        result += blocks[idx]
    return result


def _bar(value: float, max_value: float, width: int = 40, fill: str = "█") -> str:
    if max_value == 0:
        return ""
    n = int(value / max_value * width)
    n = max(0, min(width, n))
    return fill * n + "░" * (width - n)


def _format_year(year: int) -> str:
    return f"{abs(year):,} BCE" if year < 0 else f"{year:,} CE"


def _log_scale(v: float, max_val: float, width: int = 40) -> str:
    """Logarithmic bar for population (huge range)."""
    if v <= 0 or max_val <= 0:
        return "░" * width
    log_v = math.log10(max(v, 1))
    log_max = math.log10(max(max_val, 1))
    n = int(log_v / log_max * width)
    n = max(0, min(width, n))
    return "█" * n + "░" * (width - n)


# ---------------------------------------------------------------------------
# ASCII visualizations
# ---------------------------------------------------------------------------

def ascii_population_chart(sim: "SmurfSimulation", width: int = 70) -> str:
    """ASCII chart of Smurf population over time."""
    if not sim.is_run:
        sim.run()

    states = sim.record.states
    if not states:
        return "No data."

    max_pop = max(s.total for s in states)
    n = min(len(states), 60)
    step = len(states) // n if len(states) > n else 1
    sample = states[::step]

    lines = []
    lines.append("=" * 72)
    lines.append("  SMURF POPULATION OVER TIME (logarithmic scale)")
    lines.append("=" * 72)
    lines.append(f"  Peak: {max_pop:,} Smurfs | Earliest: {_format_year(states[0].year)}")
    lines.append("")

    # Sparkline overview
    pops = [s.total for s in states]
    lines.append(f"  Overview: {_sparkline(pops, 60)}")
    lines.append(f"           {_format_year(states[0].year):<20} {'Present':>20}")
    lines.append("")

    # Detailed chart (sample points)
    lines.append("  Year                    Population    [Log scale bar]")
    lines.append("  " + "-" * 68)
    for s in sample:
        crisis = "!" if s.active_crises else " "
        bar = _log_scale(s.total, max_pop, width=35)
        lines.append(f"  {crisis}{_format_year(s.year):<22} {s.total:>10,}  {bar}")

    lines.append("")
    lines.append("  ! = crisis period  |  bar width is logarithmic (base-10)")
    lines.append("=" * 72)
    return "\n".join(lines)


def ascii_trait_timeline(sim: "SmurfSimulation") -> str:
    """ASCII chart showing trait penetrance across history."""
    from biology import CORE_TRAITS, trait_penetrance_at_year

    sample_years = [
        -1_000_000, -700_000, -400_000, -200_000, -100_000,
        -50_000, -20_000, -10_000, -3_000, -1_000, -500, 0, 1000, 2026
    ]

    trait_names = [t.name for t in CORE_TRAITS]
    # Abbreviate names for display
    abbrev = {
        "blue_pigmentation": "Blue skin",
        "miniaturization": "Miniaturize",
        "slow_metabolism": "Slow metab.",
        "exceptional_longevity": "Longevity",
        "extreme_male_bias": "Male bias",
        "stork_oviposition": "Stork repro",
        "smurfberry_dependency": "Berry dep.",
        "high_encephalization": "Brain EQ",
        "collective_empathy": "Empathy",
        "gerontocratic_deference": "Geronto.",
        "hat_thermoregulation": "Hat thermo",
        "role_specialization_drive": "Role spec.",
        "magical_aptitude": "Magic",
    }

    lines = []
    lines.append("=" * 90)
    lines.append("  SMURF TRAIT PENETRANCE OVER TIME")
    lines.append("  Each row: one evolutionary trait | columns: time periods | # = 10% penetrance")
    lines.append("=" * 90)

    # Header row
    year_labels = []
    for y in sample_years:
        if y < 0:
            yr = f"{abs(y)//1000}K" if abs(y) >= 1000 else str(abs(y))
            year_labels.append(yr + "B")
        else:
            year_labels.append(str(y)[:4])

    header = f"  {'Trait':<18}" + "".join(f"{lbl:>5}" for lbl in year_labels)
    lines.append(header)
    lines.append("  " + "-" * 86)

    for trait in CORE_TRAITS:
        name = abbrev.get(trait.name, trait.name[:14])
        row = f"  {name:<18}"
        for year in sample_years:
            p = trait_penetrance_at_year(trait, year)
            if p == 0.0:
                cell = "   . "
            elif p < 0.25:
                cell = "  ░░ "
            elif p < 0.5:
                cell = "  ▒▒ "
            elif p < 0.75:
                cell = "  ▓▓ "
            else:
                cell = "  ██ "
            row += cell
        lines.append(row)

    lines.append("")
    lines.append("  Legend:  .=0%  ░=1-24%  ▒=25-49%  ▓=50-74%  █=75-100%")
    lines.append("=" * 90)
    return "\n".join(lines)


def ascii_tech_timeline(sim: "SmurfSimulation") -> str:
    """ASCII timeline of technology unlocks."""
    from technology import TECHNOLOGIES

    lines = []
    lines.append("=" * 72)
    lines.append("  SMURF TECHNOLOGY TIMELINE")
    lines.append("=" * 72)

    by_cat = {}
    for t in sorted(TECHNOLOGIES, key=lambda x: x.unlock_year):
        by_cat.setdefault(t.category, []).append(t)

    cat_order = ["subsistence", "shelter", "craft", "magic", "social", "knowledge"]
    for cat in cat_order:
        techs = by_cat.get(cat, [])
        if not techs:
            continue
        lines.append(f"\n  [{cat.upper()}]")
        for t in techs:
            yr_str = _format_year(t.unlock_year)
            lines.append(f"    {yr_str:<22} {t.display_name}")

    lines.append("\n" + "=" * 72)
    return "\n".join(lines)


def ascii_epoch_comparison(sim: "SmurfSimulation") -> str:
    """Bar chart comparing population across epochs."""
    from epochs import EPOCHS

    if not sim.is_run:
        sim.run()

    data = []
    for epoch in sorted(EPOCHS, key=lambda e: e.start_year):
        mid = (epoch.start_year + epoch.end_year) // 2
        pop_state = sim.population_at(mid)
        pop = pop_state.total if pop_state else 0
        data.append((epoch.name, epoch.start_year, pop))

    max_pop = max(p for _, _, p in data) if data else 1

    lines = []
    lines.append("=" * 72)
    lines.append("  SMURF POPULATION BY EPOCH (midpoint estimate, log scale)")
    lines.append("=" * 72)

    for name, start, pop in data:
        bar = _log_scale(pop, max_pop, width=30)
        yr = _format_year(start)
        short_name = name[:28] if len(name) > 28 else name
        lines.append(f"  {short_name:<30} {pop:>9,}  {bar}")

    lines.append("=" * 72)
    return "\n".join(lines)


def ascii_conflict_timeline(sim: "SmurfSimulation") -> str:
    """Display conflict history and population impacts."""
    from culture import CONFLICTS

    lines = []
    lines.append("=" * 72)
    lines.append("  SMURF CONFLICT TIMELINE")
    lines.append("=" * 72)

    for c in sorted(CONFLICTS, key=lambda x: x.year):
        impact = f"{c.population_impact:+.0%}" if c.population_impact != 0 else "neutral"
        lines.append(f"\n  {_format_year(c.year)} | {c.name}")
        lines.append(f"    Type: {c.conflict_type} | Duration: {c.duration_years} yrs | Pop impact: {impact}")
        # Word-wrap description
        desc = c.description[:200]
        for i in range(0, len(desc), 65):
            lines.append(f"    {desc[i:i+65]}")
        lines.append(f"    Resolution: {c.resolution[:120]}")
        lines.append(f"    Legacy: {c.cultural_legacy[:120]}")

    lines.append("\n" + "=" * 72)
    return "\n".join(lines)


def ascii_culture_timeline(sim: "SmurfSimulation") -> str:
    """Display cultural milestones."""
    from culture import LANGUAGE_STAGES, RELIGIOUS_STAGES, ART_TRADITIONS

    lines = []
    lines.append("=" * 72)
    lines.append("  SMURF CULTURAL EVOLUTION TIMELINE")
    lines.append("=" * 72)

    all_events = []
    for l in LANGUAGE_STAGES:
        all_events.append((l.year, "LANGUAGE", l.name))
    for r in RELIGIOUS_STAGES:
        all_events.append((r.year, "RELIGION", r.name))
    for a in ART_TRADITIONS:
        all_events.append((a.year, "ART", a.name))

    for year, cat, name in sorted(all_events, key=lambda x: x[0]):
        lines.append(f"  {_format_year(year):<22} [{cat:<8}] {name}")

    lines.append("=" * 72)
    return "\n".join(lines)


def ascii_full_dashboard(sim: "SmurfSimulation") -> str:
    """Render the complete ASCII dashboard."""
    parts = [
        ascii_population_chart(sim),
        ascii_epoch_comparison(sim),
        ascii_trait_timeline(sim),
        ascii_tech_timeline(sim),
        ascii_culture_timeline(sim),
        ascii_conflict_timeline(sim),
    ]
    return "\n\n".join(parts)


# ---------------------------------------------------------------------------
# Matplotlib visualizations (optional)
# ---------------------------------------------------------------------------

def matplotlib_population_chart(sim: "SmurfSimulation", save_path: Optional[str] = None):
    """Matplotlib population chart. Requires matplotlib."""
    try:
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches
    except ImportError:
        print("matplotlib not installed. Install with: pip install matplotlib")
        print("Falling back to ASCII chart:")
        print(ascii_population_chart(sim))
        return

    if not sim.is_run:
        sim.run()

    states = sim.record.states
    years = [s.year for s in states]
    pops = [s.total for s in states]
    crises = [(s.year, s.total) for s in states if s.active_crises]

    fig, axes = plt.subplots(3, 1, figsize=(14, 12))
    fig.suptitle("Smurf Evolutionary Simulation", fontsize=14, fontweight="bold")

    # -- Plot 1: Population over time (log) --
    ax1 = axes[0]
    ax1.semilogy(years, pops, color="#3399ff", linewidth=1.5, label="Population")
    if crises:
        cx, cy = zip(*crises)
        ax1.scatter(cx, cy, color="red", zorder=5, s=30, label="Crisis event")
    ax1.set_title("Global Smurf Population (log scale)")
    ax1.set_xlabel("Year (negative = BCE)")
    ax1.set_ylabel("Population")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Color epoch bands
    from epochs import EPOCHS
    colors = ["#e8f4fd", "#fef9e7", "#eafaf1", "#fdf2f8", "#f2f3f4",
              "#eaf4fb", "#fef5e4", "#e8f8f5", "#f9f3ff"]
    for i, epoch in enumerate(sorted(EPOCHS, key=lambda e: e.start_year)):
        ax1.axvspan(epoch.start_year, epoch.end_year,
                   alpha=0.15, color=colors[i % len(colors)])

    # -- Plot 2: Trait penetrance --
    from biology import CORE_TRAITS, trait_penetrance_at_year
    ax2 = axes[1]
    sample_years = list(range(-1_500_000, 2027, 10_000))
    trait_colors = plt.cm.tab20.colors
    key_traits = [
        "blue_pigmentation", "miniaturization", "exceptional_longevity",
        "gerontocratic_deference", "magical_aptitude", "high_encephalization"
    ]
    for i, tname in enumerate(key_traits):
        trait = next((t for t in CORE_TRAITS if t.name == tname), None)
        if trait:
            penetrances = [trait_penetrance_at_year(trait, y) for y in sample_years]
            ax2.plot(sample_years, penetrances,
                    color=trait_colors[i], label=tname.replace("_", " "), linewidth=1.2)
    ax2.set_title("Key Trait Penetrance Over Time")
    ax2.set_xlabel("Year")
    ax2.set_ylabel("Penetrance (0-1)")
    ax2.legend(fontsize=7, loc="upper left")
    ax2.grid(True, alpha=0.3)

    # -- Plot 3: Sex ratio and lifespan --
    from biology import _estimate_lifespan, _estimate_female_ratio
    ax3 = axes[2]
    lifespans = [_estimate_lifespan(y) for y in sample_years]
    female_pct = [_estimate_female_ratio(y) * 100 for y in sample_years]

    color_life = "#2196F3"
    color_fem = "#E91E63"
    ax3.plot(sample_years, lifespans, color=color_life, label="Modal lifespan (years)", linewidth=1.5)
    ax3_r = ax3.twinx()
    ax3_r.plot(sample_years, female_pct, color=color_fem, linestyle="--",
               label="Female % (right axis)", linewidth=1.5)
    ax3.set_title("Lifespan and Sex Ratio Evolution")
    ax3.set_xlabel("Year")
    ax3.set_ylabel("Lifespan (years)", color=color_life)
    ax3_r.set_ylabel("Female %", color=color_fem)
    ax3.grid(True, alpha=0.3)

    lines1, labels1 = ax3.get_legend_handles_labels()
    lines2, labels2 = ax3_r.get_legend_handles_labels()
    ax3.legend(lines1 + lines2, labels1 + labels2, fontsize=8)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Chart saved to: {save_path}")
    else:
        plt.show()

    return fig


def matplotlib_full_dashboard(sim: "SmurfSimulation", save_path: Optional[str] = None):
    """Full matplotlib dashboard with all charts."""
    try:
        import matplotlib.pyplot as plt
        import matplotlib.gridspec as gridspec
    except ImportError:
        print("matplotlib not installed. Use ascii_full_dashboard() instead.")
        print(ascii_full_dashboard(sim))
        return

    if not sim.is_run:
        sim.run()

    fig = plt.figure(figsize=(18, 14))
    fig.suptitle("The Complete Evolutionary History of the Smurf Race", fontsize=16, fontweight="bold")
    gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.4, wspace=0.3)

    states = sim.record.states
    years = [s.year for s in states]
    pops = [s.total for s in states]

    # 1. Population (top left, wide)
    ax1 = fig.add_subplot(gs[0, :])
    ax1.semilogy(years, pops, color="#1565C0", linewidth=1.5)
    crises = [(s.year, s.total) for s in states if s.active_crises]
    if crises:
        cx, cy = zip(*crises)
        ax1.scatter(cx, cy, color="#C62828", zorder=5, s=40, label="Crisis")
        ax1.legend()
    from epochs import EPOCHS
    cmap = plt.cm.Set3
    for i, epoch in enumerate(sorted(EPOCHS, key=lambda e: e.start_year)):
        ax1.axvspan(epoch.start_year, epoch.end_year, alpha=0.12,
                   color=cmap(i / len(EPOCHS)))
        mid = (epoch.start_year + epoch.end_year) // 2
        ax1.text(mid, ax1.get_ylim()[0] * 1.5, epoch.name[:12],
                fontsize=5, ha="center", rotation=30, color="#555")
    ax1.set_title("Global Smurf Population (log scale)", fontweight="bold")
    ax1.set_xlabel("Year (negative = BCE)")
    ax1.set_ylabel("Population")
    ax1.grid(True, alpha=0.3)

    # 2. Trait penetrance (middle left)
    from biology import CORE_TRAITS, trait_penetrance_at_year
    ax2 = fig.add_subplot(gs[1, 0])
    sample_y = list(range(-1_500_000, 2027, 15_000))
    key_traits = [
        "blue_pigmentation", "miniaturization", "exceptional_longevity",
        "gerontocratic_deference", "magical_aptitude",
    ]
    for i, tname in enumerate(key_traits):
        trait = next((t for t in CORE_TRAITS if t.name == tname), None)
        if trait:
            ps = [trait_penetrance_at_year(trait, y) for y in sample_y]
            ax2.plot(sample_y, ps, label=tname.replace("_", " ")[:20], linewidth=1)
    ax2.set_title("Key Trait Penetrance", fontweight="bold")
    ax2.legend(fontsize=6)
    ax2.set_xlabel("Year")
    ax2.set_ylabel("Penetrance")
    ax2.grid(True, alpha=0.3)

    # 3. Lifespan (middle right)
    ax3 = fig.add_subplot(gs[1, 1])
    from biology import _estimate_lifespan, _estimate_female_ratio
    lifespans = [_estimate_lifespan(y) for y in sample_y]
    ax3.plot(sample_y, lifespans, color="#1B5E20", linewidth=1.5)
    ax3.set_title("Modal Lifespan Over Time", fontweight="bold")
    ax3.set_xlabel("Year")
    ax3.set_ylabel("Years")
    ax3.grid(True, alpha=0.3)

    # 4. Tech unlock histogram (bottom left)
    from technology import TECHNOLOGIES
    ax4 = fig.add_subplot(gs[2, 0])
    tech_years = [t.unlock_year for t in TECHNOLOGIES]
    ax4.hist(tech_years, bins=20, color="#4527A0", edgecolor="white")
    ax4.set_title("Technology Unlock Distribution", fontweight="bold")
    ax4.set_xlabel("Year")
    ax4.set_ylabel("New Technologies")
    ax4.grid(True, alpha=0.3)

    # 5. Female ratio (bottom right)
    ax5 = fig.add_subplot(gs[2, 1])
    female_pcts = [_estimate_female_ratio(y) * 100 for y in sample_y]
    ax5.semilogy(sample_y, [max(p, 0.001) for p in female_pcts], color="#AD1457", linewidth=1.5)
    ax5.set_title("Female Ratio Over Time (log %)", fontweight="bold")
    ax5.set_xlabel("Year")
    ax5.set_ylabel("% Female (log)")
    ax5.grid(True, alpha=0.3)

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Dashboard saved to: {save_path}")
    else:
        plt.show()

    return fig
