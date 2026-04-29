"""
narrative.py -- Smurf Evolution Narrative Generator

Converts simulation state into rich, readable narrative summaries.
Generates text at multiple levels of detail:
  - One-liner: single sentence
  - Brief: one paragraph
  - Full: multi-section narrative report
  - Epoch report: full narrative for an entire historical period
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from typing import Dict, List, Optional, TYPE_CHECKING
import textwrap

if TYPE_CHECKING:
    from simulation import SmurfSimulation, SimulationState

from epochs import Epoch, TurningPoint, epoch_at_year
from biology import smurf_biology_snapshot, trait_penetrance_at_year, CORE_TRAITS
from technology import tech_names_unlocked_by, TECHNOLOGIES, techs_unlocked_by
from social import (
    governance_at_year,
    village_template_at_year,
    active_roles_at_year,
    GOVERNANCE_STAGES,
)
from population import population_summary


# ---------------------------------------------------------------------------
# Formatting helpers
# ---------------------------------------------------------------------------
DIVIDER = "=" * 72
SECTION = "-" * 72
INDENT = "  "


def _fmt_year(year: int) -> str:
    if year < 0:
        return f"{abs(year):,} BCE"
    return f"{year} CE"


def _wrap(text: str, width: int = 68, indent: str = "") -> str:
    return textwrap.fill(text, width=width, initial_indent=indent, subsequent_indent=indent)


def _section(title: str) -> str:
    return f"\n{SECTION}\n  {title.upper()}\n{SECTION}"


# ---------------------------------------------------------------------------
# Trait narrative helpers
# ---------------------------------------------------------------------------

_TRAIT_NARRATIVES = {
    "blue_pigmentation": lambda p: (
        f"Blue smurfin pigmentation is {'fully fixed' if p > 0.95 else 'emerging' if p < 0.3 else 'spreading'} "
        f"in the population ({p:.0%} penetrance)."
    ),
    "miniaturization": lambda p: (
        f"Body miniaturization is {'complete' if p > 0.95 else 'underway' if p > 0.3 else 'beginning'}. "
        f"The average Smurf stands {'~3 apples tall' if p > 0.8 else 'somewhat larger than the eventual 9.5 cm norm'}."
    ),
    "exceptional_longevity": lambda p: (
        f"Longevity is {'legendary' if p > 0.9 else 'developing' if p > 0.4 else 'modest'}: "
        f"modal lifespan approaches {int(80 + (550-80)*p)} years."
    ),
    "extreme_male_bias": lambda p: (
        f"Sex ratio skew is {'near-complete' if p > 0.9 else 'pronounced' if p > 0.5 else 'developing'}: "
        f"approximately 1 in {max(2, int(1/(0.5 - (0.5-0.0002)*p + 0.0001)))} births is female."
    ),
    "gerontocratic_deference": lambda p: (
        f"Deference to elders is {'hardwired' if p > 0.9 else 'culturally strong' if p > 0.5 else 'emerging'}, "
        f"with {p:.0%} of the population expressing the neurochemical reward response."
    ),
    "collective_empathy": lambda p: (
        f"Prosocial bonding intensity is {'near-compulsive' if p > 0.9 else 'strong' if p > 0.5 else 'moderate'}."
    ),
    "magical_aptitude": lambda p: (
        f"Magical aptitude affects ~{p*100:.1f}% of the population at some level; "
        f"high-expression individuals are {'common enough for a guild' if p > 0.5 else 'rare but present' if p > 0.1 else 'extremely rare'}."
    ),
    "role_specialization_drive": lambda p: (
        f"Role specialization is {'genetically canalized' if p > 0.8 else 'behaviorally ingrained' if p > 0.4 else 'nascent'}."
    ),
    "stork_oviposition": lambda p: (
        f"Stork-mediated reproduction is {'universal' if p > 0.9 else 'common practice' if p > 0.5 else 'beginning to emerge'}."
    ),
    "hat_thermoregulation": lambda p: (
        f"The phrygian hat phenotype is {'universal' if p > 0.9 else 'widespread' if p > 0.5 else 'variable'}."
    ),
    "high_encephalization": lambda p: (
        f"Cognitive capacity (brain-to-body EQ) has {'fully differentiated from ancestral hominids' if p > 0.9 else 'substantially increased' if p > 0.5 else 'begun diverging'}."
    ),
    "smurfberry_dependency": lambda p: (
        f"Smurfberry (Vitamin S) dependency is {'physiologically obligate' if p > 0.9 else 'strong' if p > 0.5 else 'developing'}."
    ),
}


def _trait_sentence(name: str, penetrance: float) -> str:
    fn = _TRAIT_NARRATIVES.get(name)
    if fn:
        return fn(penetrance)
    return f"Trait '{name}' at {penetrance:.0%} penetrance."


# ---------------------------------------------------------------------------
# Technology narrative
# ---------------------------------------------------------------------------

def _tech_narrative_at(year: int) -> str:
    unlocked = techs_unlocked_by(year)
    if not unlocked:
        return "No formal technologies have yet been developed."
    recent = [t for t in unlocked if abs(t.unlock_year - year) < 3000]
    cats = {}
    for t in unlocked:
        cats.setdefault(t.category, []).append(t.display_name)
    lines = [f"Total technologies: {len(unlocked)}"]
    for cat, names in sorted(cats.items()):
        lines.append(f"  {cat.title()}: {', '.join(names)}")
    if recent:
        lines.append(f"Recently unlocked: {', '.join(t.display_name for t in recent)}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Population narrative
# ---------------------------------------------------------------------------

def _pop_narrative(pop) -> str:
    if pop is None:
        return "Population data unavailable for this period."
    crisis = f" Active crises: {', '.join(pop.active_crises)}." if pop.active_crises else ""
    trend = "growing" if pop.net_growth_rate > 0.0001 else "declining" if pop.net_growth_rate < -0.0001 else "stable"
    return (
        f"The global Smurf population stands at approximately {pop.total:,}. "
        f"With {pop.females} female{'s' if pop.females != 1 else ''} and "
        f"{pop.males:,} males, the sex ratio reflects the extreme male bias of Smurf biology. "
        f"About {pop.juveniles:,} individuals are pre-reproductive juveniles. "
        f"The population is {trend}, with {pop.annual_births:.1f} births and "
        f"{pop.annual_deaths:.1f} deaths per year. "
        f"Current capacity utilization: {pop.at_capacity_fraction:.0%}.{crisis}"
    )


# ---------------------------------------------------------------------------
# Main narrative functions
# ---------------------------------------------------------------------------

def one_liner(year: int, pop=None, epoch=None) -> str:
    """Single sentence summary."""
    epoch = epoch or epoch_at_year(year)
    epoch_name = epoch.name if epoch else "Unknown Epoch"
    pop_str = f"{pop.total:,} Smurfs" if pop else "unknown population"
    return f"{_fmt_year(year)}: {epoch_name} | {pop_str}"


def brief_narrative(sim_state: "SimulationState") -> str:
    """One-paragraph summary of a simulation state."""
    year = sim_state.year
    epoch = sim_state.epoch
    pop = sim_state.population

    epoch_desc = epoch.description[:300] if epoch else "No epoch data."
    pop_str = f"{pop.total:,} Smurfs" if pop else "unknown"
    trend = ""
    if pop:
        if pop.net_growth_rate > 0.0002:
            trend = "growing rapidly"
        elif pop.net_growth_rate > 0:
            trend = "slowly growing"
        elif pop.net_growth_rate < -0.0002:
            trend = "declining sharply"
        else:
            trend = "stable"

    gov = governance_at_year(year)
    gov_str = gov.name if gov else "unknown governance"

    tech_count = sim_state.technology.get("total_unlocked", 0)

    return _wrap(
        f"In {_fmt_year(year)}, during the {epoch.name if epoch else 'unknown'} epoch, "
        f"the global Smurf population of approximately {pop_str} is {trend}. "
        f"Governed by {gov_str}, {tech_count} technologies have been developed. "
        f"{epoch_desc[:250]}..."
    )


def full_report(sim_state: "SimulationState") -> str:
    """Full multi-section narrative report for a simulation state."""
    year = sim_state.year
    epoch = sim_state.epoch
    pop = sim_state.population
    bio = sim_state.biology
    tech = sim_state.technology
    soc = sim_state.social
    nearby = sim_state.nearby_events

    lines = []

    # Header
    lines.append(DIVIDER)
    lines.append(f"  SMURF EVOLUTIONARY SIMULATION REPORT")
    lines.append(f"  Year: {_fmt_year(year)}")
    if epoch:
        lines.append(f"  Epoch: {epoch.name}")
    lines.append(DIVIDER)

    # Epoch overview
    if epoch:
        lines.append(_section("Epoch Overview"))
        lines.append(_wrap(epoch.description, indent=INDENT))
        lines.append(f"\n{INDENT}Social stage:   {epoch.social_stage}")
        lines.append(f"{INDENT}Subsistence:    {epoch.primary_subsistence}")
        lines.append(f"{INDENT}Pop. range:     {epoch.population_range[0]:,} - {epoch.population_range[1]:,}")
        lines.append(f"{INDENT}Threats:        {', '.join(epoch.threats)}")
        lines.append(f"{INDENT}Achievements:   {', '.join(epoch.achievements)}")

    # Population
    lines.append(_section("Population Dynamics"))
    lines.append(_wrap(_pop_narrative(pop), indent=INDENT))

    # Biology
    lines.append(_section("Evolutionary Biology"))
    dominant = [
        (name, d["penetrance"])
        for name, d in bio.get("traits", {}).items()
        if d.get("emerged") and d.get("penetrance", 0) > 0.05
    ]
    dominant.sort(key=lambda x: -x[1])
    lines.append(f"{INDENT}Estimated lifespan:  {bio.get('lifespan_estimate', 0):.0f} years")
    lines.append(f"{INDENT}Female ratio:        {bio.get('female_ratio', 0):.4%}")
    lines.append(f"{INDENT}Active pressures:    {', '.join(bio.get('active_pressures', []))}")
    lines.append(f"\n{INDENT}Trait status:")
    for name, penetrance in dominant:
        sentence = _trait_sentence(name, penetrance)
        lines.append(_wrap(sentence, indent=INDENT + "  * "))

    # Technology
    lines.append(_section("Technology Status"))
    lines.append(f"{INDENT}Total technologies unlocked: {tech.get('total_unlocked', 0)}")
    if tech.get("recently_unlocked"):
        lines.append(f"{INDENT}Recently acquired: {', '.join(tech['recently_unlocked'])}")
    by_cat = tech.get("by_category", {})
    for cat, names in sorted(by_cat.items()):
        lines.append(f"\n{INDENT}{cat.upper()}")
        for name in names:
            lines.append(f"{INDENT}  - {name}")

    # Social organization
    lines.append(_section("Social Organization"))
    gov_data = soc.get("governance", {})
    vil_data = soc.get("village", {})
    roles_data = soc.get("active_roles", [])

    lines.append(f"{INDENT}Governance model: {gov_data.get('name', 'Unknown')}")
    lines.append(f"{INDENT}Decision mechanism: {gov_data.get('mechanism', 'N/A')}")
    lines.append(f"{INDENT}Governance stability: {gov_data.get('stability', 0):.0%}")
    if gov_data.get("characteristics"):
        lines.append(f"{INDENT}Characteristics:")
        for c in gov_data["characteristics"]:
            lines.append(f"{INDENT}  - {c}")

    lines.append(f"\n{INDENT}Village template: {vil_data.get('template', 'N/A')}")
    lines.append(f"{INDENT}Typical population: {vil_data.get('typical_population', 'N/A')}")
    if vil_data.get("key_structures"):
        lines.append(f"{INDENT}Key structures (sample):")
        for s in vil_data["key_structures"][:6]:
            lines.append(f"{INDENT}  - {s}")

    if roles_data:
        lines.append(f"\n{INDENT}Active social roles ({len(roles_data)} total):")
        for r in sorted(roles_data, key=lambda x: -x["prestige"])[:8]:
            lines.append(f"{INDENT}  [{r['prestige']}/10] {r['name']} ({r['frequency']:.1%} of pop.)")

    # Nearby events
    if nearby:
        lines.append(_section("Nearby Historical Events"))
        for tp in sorted(nearby, key=lambda t: t.year):
            marker = "CRISIS" if tp.crisis else "event"
            lines.append(f"\n{INDENT}[{marker.upper()}] {tp.name} ({_fmt_year(tp.year)})")
            lines.append(_wrap(tp.description[:300], indent=INDENT + "  "))
            if tp.population_delta_pct:
                lines.append(f"{INDENT}  Population impact: {tp.population_delta_pct:+.0%}")

    lines.append(f"\n{DIVIDER}")
    return "\n".join(lines)


def epoch_narrative(epoch: Epoch, sim: "SmurfSimulation") -> str:
    """
    Generate a narrative history of an entire epoch.
    Queries the simulation at the midpoint and at the end.
    """
    mid_year = (epoch.start_year + epoch.end_year) // 2
    end_year = epoch.end_year

    mid_state = sim.query(mid_year)
    end_state = sim.query(end_year)

    mid_pop = mid_state.population
    end_pop = end_state.population

    lines = []
    lines.append(DIVIDER)
    lines.append(f"  EPOCH NARRATIVE: {epoch.name.upper()}")
    lines.append(f"  {_fmt_year(epoch.start_year)}  to  {_fmt_year(epoch.end_year)}")
    lines.append(DIVIDER)

    lines.append(f"\n{_wrap(epoch.description)}\n")

    # Population arc
    if mid_pop and end_pop:
        lines.append(_section("Population Arc"))
        lines.append(
            _wrap(
                f"At the midpoint of this epoch ({_fmt_year(mid_year)}), the Smurf population "
                f"stood at {mid_pop.total:,}. By its close ({_fmt_year(end_year)}), "
                f"it had {'grown to' if end_pop.total >= mid_pop.total else 'fallen to'} "
                f"{end_pop.total:,} -- a change of "
                f"{(end_pop.total - mid_pop.total) / max(mid_pop.total, 1):+.0%}.",
                indent=INDENT
            )
        )

    # Key turning points
    tps = epoch.turning_points
    if tps:
        lines.append(_section("Key Events of This Epoch"))
        for tp in sorted(tps, key=lambda t: t.year):
            crisis_label = "*** CRISIS ***" if tp.crisis else ""
            lines.append(f"\n{INDENT}{_fmt_year(tp.year)}: {tp.name} {crisis_label}")
            lines.append(_wrap(tp.description, indent=INDENT + "  "))
            if tp.population_delta_pct:
                lines.append(f"{INDENT}  Population impact: {tp.population_delta_pct:+.0%}")
            if tp.tech_unlock:
                lines.append(f"{INDENT}  Technology unlocked: {tp.tech_unlock}")
            if tp.social_unlock:
                lines.append(f"{INDENT}  Social innovation: {tp.social_unlock}")

    # Biology
    lines.append(_section("Biological State (End of Epoch)"))
    bio = end_state.biology
    dominant = [
        (name, d["penetrance"])
        for name, d in bio.get("traits", {}).items()
        if d.get("emerged") and d.get("penetrance", 0) > 0.1
    ]
    dominant.sort(key=lambda x: -x[1])
    lines.append(f"{INDENT}Lifespan: {bio.get('lifespan_estimate', 0):.0f} years")
    lines.append(f"{INDENT}Female ratio: {bio.get('female_ratio', 0):.4%}\n")
    for name, p in dominant[:6]:
        lines.append(f"{INDENT}* {_trait_sentence(name, p)}")

    # Technology
    lines.append(_section("Technology (End of Epoch)"))
    tech = end_state.technology
    lines.append(f"{INDENT}Total technologies: {tech.get('total_unlocked', 0)}")
    by_cat = tech.get("by_category", {})
    for cat, names in sorted(by_cat.items()):
        lines.append(f"{INDENT}  {cat.title()}: {', '.join(names)}")

    # Achievements and threats
    lines.append(_section("Epoch Summary"))
    lines.append(f"{INDENT}Achievements:")
    for a in epoch.achievements:
        lines.append(f"{INDENT}  + {a}")
    lines.append(f"\n{INDENT}Threats faced:")
    for t in epoch.threats:
        lines.append(f"{INDENT}  - {t}")

    lines.append(f"\n{DIVIDER}\n")
    return "\n".join(lines)


def full_history(sim: "SmurfSimulation") -> str:
    """Generate a complete narrative history of all epochs."""
    from epochs import EPOCHS
    lines = []
    lines.append(DIVIDER)
    lines.append("  THE COMPLETE HISTORY OF THE SMURF RACE")
    lines.append("  From the Primordial Shrinking to the Present Day")
    lines.append(DIVIDER)
    lines.append("")

    for epoch in sorted(EPOCHS, key=lambda e: e.start_year):
        lines.append(epoch_narrative(epoch, sim))

    # Coda
    lines.append(DIVIDER)
    lines.append("  CODA: THE PRESENT DAY (2026 CE)")
    lines.append(DIVIDER)
    present = sim.query(2026)
    pop = present.population
    if pop:
        lines.append(_wrap(
            f"Today, approximately {pop.total:,} Smurfs inhabit the old-growth forests "
            f"of Europe and beyond. They are governed by the Papa Smurf institution in its "
            f"most refined form -- a gerontocratic magical theocracy with over 20,000 years "
            f"of continuous tradition. The village of 100 Smurfs, the mushroom-cap house, "
            f"the red hat of office, the stork delivering new life -- all of it traces "
            f"directly back to adaptations forged under predation pressure more than a "
            f"million years ago. The Gargamel problem persists. It probably always will. "
            f"But so will the Smurfs.",
            indent=INDENT
        ))
    lines.append(f"\n{DIVIDER}")
    return "\n".join(lines)
