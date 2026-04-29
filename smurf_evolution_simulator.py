#!/usr/bin/env python3
"""
smurf_evolution_simulator.py
=============================
Homo smurficus Evolutionary Simulation  —  1,500,000 BCE to 2026 CE

Usage
-----
    python3 smurf_evolution_simulator.py --epochs 20   # 20 narrative snapshots
    python3 smurf_evolution_simulator.py --epochs 100  # 100 snapshots (dense)
    python3 smurf_evolution_simulator.py --epochs 9    # one per canonical epoch

--epochs N  selects N evenly-spaced sample years across the full timeline
            and prints, for each: a narrative snapshot, population data,
            trait penetrance, technology score, cultural development, and
            any turning-point events within ±25,000 years.

The final section prints the complete chronological event timeline.
"""

import sys, os, math, argparse, textwrap
sys.path.insert(0, os.path.dirname(__file__))

from simulation import SmurfSimulation
from epochs    import EPOCHS, TURNING_POINTS, epoch_at_year
from biology   import CORE_TRAITS, trait_penetrance_at_year
from technology import TECHNOLOGIES, tech_names_unlocked_by
from social    import governance_at_year, village_template_at_year
from culture   import (LANGUAGE_STAGES, RELIGIOUS_STAGES, ART_TRADITIONS,
                       CONFLICTS, _language_at)
from population import population_summary

# ──────────────────────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────────────────────

W = 72   # print width

def hr(ch="═"): return ch * W
def sec(title): return f"\n{'─'*W}\n  {title}\n{'─'*W}"
def fy(y):      return f"{abs(y):,} BCE" if y < 0 else f"{y} CE"
def wrap(text, indent="  "):
    return textwrap.fill(text, width=W-2, initial_indent=indent,
                         subsequent_indent=indent)

TRAIT_SHORT = {
    "blue_pigmentation":       "Blue pigmentation",
    "miniaturization":         "Miniaturization",
    "slow_metabolism":         "Slow metabolism",
    "exceptional_longevity":   "Longevity",
    "extreme_male_bias":       "Male sex bias",
    "stork_oviposition":       "Stork oviposition",
    "smurfberry_dependency":   "Smurfberry dependency",
    "high_encephalization":    "High encephalization",
    "collective_empathy":      "Collective empathy",
    "gerontocratic_deference": "Gerontocratic deference",
    "hat_thermoregulation":    "Hat thermoregulation",
    "role_specialization_drive":"Role specialization",
    "magical_aptitude":        "Magical aptitude",
}

def penetrance_bar(p, width=20):
    filled = round(p * width)
    return "█" * filled + "░" * (width - filled) + f"  {p:5.1%}"

def tech_score(year):
    unlocked = tech_names_unlocked_by(year)
    total    = len(TECHNOLOGIES)
    return len(unlocked), total, len(unlocked)/total

def culture_score(year):
    lang  = _language_at(year)
    vocab = lang.vocabulary_estimate if lang else 0
    arts  = sum(1 for a in ART_TRADITIONS  if a.year <= year)
    rel   = sum(1 for r in RELIGIOUS_STAGES if r.year <= year)
    conf  = sum(1 for c in CONFLICTS        if c.year <= year)
    return vocab, arts, rel, conf

def nearby_events(year, window=25_000):
    return sorted(
        [tp for tp in TURNING_POINTS if abs(tp.year - year) <= window],
        key=lambda t: t.year
    )

# ──────────────────────────────────────────────────────────────────────────────
# Snapshot printer  (the main per-epoch block)
# ──────────────────────────────────────────────────────────────────────────────

def print_snapshot(sim, year, index, total):
    pop   = sim.population_at(year)
    epoch = epoch_at_year(year)
    gov   = governance_at_year(year)
    vil   = village_template_at_year(year)
    lang  = _language_at(year)

    print()
    print(hr("═"))
    print(f"  SNAPSHOT {index:02d}/{total:02d}  ▸  {fy(year)}")
    if epoch:
        print(f"  Epoch: {epoch.name}")
    print(hr("═"))

    # ── Population ──────────────────────────────────────────────────────────
    print(sec("POPULATION DYNAMICS"))
    if pop:
        print(f"  Total population :  {pop.total:>10,}")
        print(f"  Females          :  {pop.females:>10,}  ({pop.females/max(pop.total,1):.4%} of total)")
        print(f"  Males            :  {pop.males:>10,}")
        print(f"  Juveniles        :  {pop.juveniles:>10,}  (pre-reproductive)")
        print(f"  Births / year    :  {pop.annual_births:>10.1f}")
        print(f"  Deaths / year    :  {pop.annual_deaths:>10.1f}")
        net = pop.annual_births - pop.annual_deaths
        sign = "+" if net >= 0 else ""
        print(f"  Net / year       :  {sign}{net:>9.1f}")
        print(f"  Carrying cap.    :  {pop.carrying_capacity:>10,}")
        print(f"  Capacity used    :  {pop.at_capacity_fraction:>10.1%}")
        if pop.active_crises:
            print(f"  *** ACTIVE CRISES: {', '.join(pop.active_crises)} ***")
    else:
        print("  No population data for this period.")

    # ── Evolutionary Biology ─────────────────────────────────────────────────
    print(sec("EVOLUTIONARY BIOLOGY  (trait penetrance in population)"))
    for trait in CORE_TRAITS:
        p = trait_penetrance_at_year(trait, year)
        if p > 0.001:
            label = TRAIT_SHORT.get(trait.name, trait.name)
            print(f"  {label:<28} {penetrance_bar(p)}")

    bio_notes = []
    lon_t = next(t for t in CORE_TRAITS if t.name=="exceptional_longevity")
    lon_p = trait_penetrance_at_year(lon_t, year)
    lifespan = int(80 + (550-80)*lon_p)
    bio_notes.append(f"Modal lifespan ~{lifespan} years")

    bias_t = next(t for t in CORE_TRAITS if t.name=="extreme_male_bias")
    bias_p = trait_penetrance_at_year(bias_t, year)
    fem_ratio = 0.5 - (0.5-0.0002)*bias_p
    if fem_ratio > 0.01:
        bio_notes.append(f"Female ratio ~{fem_ratio:.1%}")
    else:
        bio_notes.append(f"Female ratio ~1 in {int(1/fem_ratio):,}")
    print(f"\n  {' | '.join(bio_notes)}")

    # ── Technology ───────────────────────────────────────────────────────────
    print(sec("TECHNOLOGY PROGRESSION"))
    n_tech, total_tech, score = tech_score(year)
    bar_w = 40
    filled = round(score * bar_w)
    tech_bar = "█"*filled + "░"*(bar_w-filled)
    print(f"  Unlocked: {n_tech}/{total_tech}  [{tech_bar}]  {score:.0%}")

    # Group by category
    by_cat = {}
    for t in TECHNOLOGIES:
        if t.unlock_year <= year:
            by_cat.setdefault(t.category, []).append(t.display_name)
    for cat in ("subsistence","shelter","craft","magic","social","knowledge"):
        names = by_cat.get(cat, [])
        if names:
            line = ", ".join(names)
            print(wrap(f"{cat.upper()}: {line}", indent="  "))

    # ── Cultural Development ─────────────────────────────────────────────────
    print(sec("CULTURAL DEVELOPMENT"))
    vocab, arts, rel_count, conflict_count = culture_score(year)

    if lang:
        print(f"  Language stage  : {lang.name}")
        print(f"  Phoneme count   : {lang.phonemes}")
        print(f"  Vocabulary      : ~{vocab:,} words")
        print(f"  Sample utterance: {lang.sample}")

    gov_name = gov.name if gov else "Pre-governance bands"
    vil_name = vil.era_name if vil else "Nomadic"
    print(f"\n  Governance      : {gov_name}")
    print(f"  Settlement type : {vil_name}")
    if vil:
        print(f"  Typical village : {vil.typical_population} Smurfs")

    active_rel = [r.name for r in RELIGIOUS_STAGES if r.year <= year]
    if active_rel:
        print(f"\n  Religion        : {active_rel[-1]}")
    print(f"  Art traditions  : {arts} established")
    print(f"  Major conflicts : {conflict_count} recorded")

    # Score bar  (composite: weighted average of trait, tech, culture progress)
    tech_pct  = score
    trait_pct = sum(trait_penetrance_at_year(t, year) for t in CORE_TRAITS) / len(CORE_TRAITS)
    cult_pct  = min(1.0, (arts/6)*0.4 + (rel_count/6)*0.3 + min(vocab,18000)/18000*0.3)
    composite = tech_pct*0.35 + trait_pct*0.35 + cult_pct*0.30
    c_filled  = round(composite * bar_w)
    print(f"\n  Civilisation score: {composite:.1%}")
    print(f"  [{'█'*c_filled}{'░'*(bar_w-c_filled)}]")
    print(f"   Tech {tech_pct:.0%} | Traits {trait_pct:.0%} | Culture {cult_pct:.0%}")

    # ── Nearby Events ────────────────────────────────────────────────────────
    events = nearby_events(year)
    if events:
        print(sec(f"NEARBY EVENTS  (within ±25,000 years of {fy(year)})"))
        for tp in events:
            tag = "[CRISIS]" if tp.crisis else "[EVENT] "
            dist = tp.year - year
            arrow = f"{'▲' if dist>=0 else '▼'} {abs(dist):,} yr {'ahead' if dist>=0 else 'ago'}"
            print(f"\n  {tag} {tp.name}  ({fy(tp.year)})  {arrow}")
            print(wrap(tp.description[:280], indent="    "))
            effects = []
            if tp.population_delta_pct: effects.append(f"pop {tp.population_delta_pct:+.0%}")
            if tp.tech_unlock:          effects.append(f"tech: {tp.tech_unlock}")
            if tp.social_unlock:        effects.append(f"social: {tp.social_unlock}")
            if effects:
                print(f"    Effects: {' | '.join(effects)}")

# ──────────────────────────────────────────────────────────────────────────────
# Complete event timeline
# ──────────────────────────────────────────────────────────────────────────────

def print_full_timeline(sim):
    print()
    print(hr("═"))
    print("  COMPLETE CHRONOLOGICAL EVENT TIMELINE")
    print(f"  {len(TURNING_POINTS)} turning points across {fy(-1_500_000)} to {fy(2026)}")
    print(hr("═"))

    # Merge epochs and turning points
    events = []
    for ep in EPOCHS:
        events.append(("epoch", ep.start_year, ep.name, ep.description[:160], False))
    for tp in TURNING_POINTS:
        events.append(("event", tp.year, tp.name, tp.description[:160], tp.crisis))
    events.sort(key=lambda x: x[1])

    prev_epoch = None
    for kind, year, name, desc, is_crisis in events:
        if kind == "epoch":
            print(f"\n{'━'*W}")
            print(f"  EPOCH: {name.upper()}")
            print(f"  Begins: {fy(year)}")
            pop = sim.population_at(year)
            if pop:
                print(f"  Population at epoch start: {pop.total:,}")
            print(wrap(desc+"...", indent="  "))
            print(f"{'━'*W}")
            prev_epoch = name
        else:
            crisis_tag = "  *** CRISIS ***" if is_crisis else ""
            print(f"\n  ▸ {fy(year)}  {name}{crisis_tag}")
            print(wrap(desc+"...", indent="    "))

    print(f"\n{hr('═')}")

# ──────────────────────────────────────────────────────────────────────────────
# Population progression table
# ──────────────────────────────────────────────────────────────────────────────

def print_population_table(sim, sample_years):
    print()
    print(hr("═"))
    print("  POPULATION PROGRESSION TABLE")
    print(hr("═"))
    print(f"  {'Year':<22} {'Population':>12}  {'Births/yr':>10}  {'Deaths/yr':>10}  {'F%':>7}  {'Cap%':>6}")
    print(f"  {'─'*22} {'─'*12}  {'─'*10}  {'─'*10}  {'─'*7}  {'─'*6}")
    for yr in sample_years:
        s = sim.population_at(yr)
        if s:
            fem_pct = s.females / max(s.total, 1)
            crisis_flag = "!" if s.active_crises else " "
            print(f" {crisis_flag}{fy(s.year):<22} {s.total:>12,}  {s.annual_births:>10.1f}  "
                  f"{s.annual_deaths:>10.1f}  {fem_pct:>6.3%}  {s.at_capacity_fraction:>5.0%}")
    print(f"\n  ! = crisis period active")
    print(hr("═"))

# ──────────────────────────────────────────────────────────────────────────────
# Trait matrix across all sample years
# ──────────────────────────────────────────────────────────────────────────────

def print_trait_matrix(sample_years):
    cols = min(len(sample_years), 10)
    years_cols = sample_years[:cols]

    print()
    print(hr("═"))
    print("  EVOLUTIONARY TRAIT PENETRANCE MATRIX")
    print(f"  Rows = traits  |  Columns = sampled years  |  0-10 scale")
    print(hr("═"))

    # Header
    header = f"  {'Trait':<28}"
    for y in years_cols:
        lbl = (f"{abs(y)//1000}K B" if abs(y)>=1000 and y<0
               else (f"{abs(y)}B" if y<0 else f"{y}CE"))[:6]
        header += f"  {lbl:>6}"
    print(header)
    print("  " + "─"*28 + ("─"*8)*len(years_cols))

    for trait in CORE_TRAITS:
        label = TRAIT_SHORT.get(trait.name, trait.name[:28])
        row = f"  {label:<28}"
        for y in years_cols:
            p = trait_penetrance_at_year(trait, y)
            score = round(p * 10)
            cell = "·" if score == 0 else str(score)
            row += f"  {cell:>6}"
        print(row)

    print(f"\n  Scale: ·=0  1-3=emerging  4-6=spreading  7-9=dominant  10=fixed")
    print(hr("═"))

# ──────────────────────────────────────────────────────────────────────────────
# Tech progression per sample year
# ──────────────────────────────────────────────────────────────────────────────

def print_tech_progression(sample_years):
    print()
    print(hr("═"))
    print("  TECHNOLOGY UNLOCK PROGRESSION")
    print(hr("═"))
    prev_unlocked = set()
    for yr in sample_years:
        unlocked = set(tech_names_unlocked_by(yr))
        new_techs = unlocked - prev_unlocked
        if new_techs or yr == sample_years[0]:
            score = len(unlocked)/len(TECHNOLOGIES)
            bar = "█"*round(score*30) + "░"*(30-round(score*30))
            print(f"\n  {fy(yr):<22}  [{bar}] {score:.0%}  ({len(unlocked)}/{len(TECHNOLOGIES)})")
            for tech_name in sorted(new_techs):
                t = next((t for t in TECHNOLOGIES if t.name==tech_name), None)
                if t:
                    print(f"    + {t.display_name}  [{t.category}]")
        prev_unlocked = unlocked
    print(hr("═"))

# ──────────────────────────────────────────────────────────────────────────────
# Cultural development score table
# ──────────────────────────────────────────────────────────────────────────────

def print_cultural_progression(sample_years):
    print()
    print(hr("═"))
    print("  CULTURAL DEVELOPMENT PROGRESSION")
    print(hr("═"))
    print(f"  {'Year':<22}  {'Language':<26}  {'Vocab':>6}  {'Arts':>4}  {'Rel':>3}  {'Conf':>4}  {'Gov':<30}")
    print("  " + "─"*105)
    for yr in sample_years:
        vocab, arts, rel, conf = culture_score(yr)
        lang  = _language_at(yr)
        gov   = governance_at_year(yr)
        l_name = (lang.name[:24] if lang else "Pre-linguistic")
        g_name = (gov.name[:28]  if gov  else "Bands")
        print(f"  {fy(yr):<22}  {l_name:<26}  {vocab:>6,}  {arts:>4}  {rel:>3}  {conf:>4}  {g_name}")
    print(hr("═"))

# ──────────────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────────────

BANNER = """
  ╔══════════════════════════════════════════════════════════════════════╗
  ║        HOMO SMURFICUS  —  EVOLUTIONARY SIMULATION                   ║
  ║        1,500,000 BCE  ▸▸▸  2026 CE                                  ║
  ║        Powered by the Smurf Institute of Evolutionary Studies        ║
  ╚══════════════════════════════════════════════════════════════════════╝
"""

def main():
    parser = argparse.ArgumentParser(
        description="Smurf Evolutionary Simulation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""
          Examples:
            python3 smurf_evolution_simulator.py --epochs 20
            python3 smurf_evolution_simulator.py --epochs 100
            python3 smurf_evolution_simulator.py --epochs 9   # one per epoch
        """))
    parser.add_argument("--epochs", type=int, default=20,
                        help="Number of narrative snapshots to generate (default: 20)")
    args = parser.parse_args()

    N = max(2, args.epochs)

    print(BANNER)
    print(f"  Running simulation with {N} epoch snapshots...")
    print(f"  Time range  : 1,500,000 BCE to 2026 CE  (1,502,026 years)")
    print(f"  Time steps  : 1,000-year resolution  (1,503 discrete steps)")
    print(f"  Birth model : two-phase (female-mediated → stork-mediated at -300,000 BCE)")
    print(f"  Death model : era-specific + longevity trait + technology reductions")
    print()

    # Run simulation
    sim = SmurfSimulation()
    sim.run(verbose=False)

    # Build N evenly-spaced sample years across the timeline
    START, END = -1_500_000, 2026
    span = END - START
    sample_years = [START + round(i * span / (N-1)) for i in range(N)]
    # Clamp to actual simulation range
    sample_years = [max(START, min(END, y)) for y in sample_years]

    pk_yr, pk_pop = sim.peak_population_year()
    lw_yr, lw_pop = sim.lowest_population_year()

    print(f"  Simulation complete.")
    print(f"  Total time steps recorded : {len(sim.record.states):,}")
    print(f"  Peak population           : {pk_pop:,} Smurfs  ({fy(pk_yr)})")
    print(f"  Lowest population         : {lw_pop:,} Smurfs  ({fy(lw_yr)})  [Toba bottleneck]")
    print(f"  Turning points simulated  : {len(TURNING_POINTS)}")
    print(f"  Epochs covered            : {len(EPOCHS)}")

    # ── Section 1: Narrative snapshots ──────────────────────────────────────
    print()
    print(hr("═"))
    print(f"  SECTION 1 OF 5  —  NARRATIVE SNAPSHOTS  ({N} time points)")
    print(hr("═"))

    for i, year in enumerate(sample_years, 1):
        print_snapshot(sim, year, i, N)

    # ── Section 2: Population table ─────────────────────────────────────────
    print()
    print(hr("═"))
    print("  SECTION 2 OF 5  —  POPULATION DYNAMICS  (full sample table)")
    print(hr("═"))
    print_population_table(sim, sample_years)

    # ── Section 3: Trait penetrance matrix ──────────────────────────────────
    print()
    print(hr("═"))
    print("  SECTION 3 OF 5  —  EVOLUTIONARY TRAIT MATRIX")
    print(hr("═"))
    print_trait_matrix(sample_years)

    # ── Section 4: Technology progression ───────────────────────────────────
    print()
    print(hr("═"))
    print("  SECTION 4 OF 5  —  TECHNOLOGY PROGRESSION")
    print(hr("═"))
    print_tech_progression(sample_years)

    # ── Section 5: Cultural development ─────────────────────────────────────
    print()
    print(hr("═"))
    print("  SECTION 5 OF 5  —  CULTURAL DEVELOPMENT & NARRATIVE TIMELINE")
    print(hr("═"))
    print_cultural_progression(sample_years)
    print_full_timeline(sim)

    # ── Coda ────────────────────────────────────────────────────────────────
    print()
    print(hr("═"))
    print("  SIMULATION COMPLETE")
    print(hr("═"))
    print(wrap(
        "From a band of 50 frightened proto-hominids cowering in the "
        "Miocene undergrowth to a civilisation of half a million magical "
        "blue beings governed by centuries-old sorcerer-kings in mushroom "
        "houses — the Smurf story is one of the most improbable successful "
        "evolutionary trajectories in the fossil record. They survived "
        "miniaturization, a near-extinction bottleneck, 98.5% male sex "
        "bias, two wizard wars, and Gargamel. The village endures.",
        indent="  "
    ))
    print(f"\n  Files: ~/.claude/tools/smurf_evolution/")
    print(f"  Run interactively: python3 main.py")
    print(hr("═"))


if __name__ == "__main__":
    main()
