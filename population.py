"""
population.py -- Smurf Population Dynamics Engine

Simulates Smurf population over time given:
  - Extreme longevity (modal ~550 years)
  - Extreme male sex bias (~1 female per 5,000)
  - Stork-mediated reproduction with ~15-year inter-birth intervals
  - Bottleneck events (Toba, Wizard Wars)
  - Carrying capacity constraints by epoch

The core model is a modified Leslie matrix approach adapted for
non-standard Smurf reproductive biology.
"""

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from biology import (
    TYPICAL_LIFESPAN_YEARS,
    MATURATION_YEARS,
    FEMALE_BIRTH_PROBABILITY,
    STORK_DELIVERY_INTERVAL_YEARS,
    trait_penetrance_at_year,
    CORE_TRAITS,
)
from epochs import TURNING_POINTS, epoch_at_year


# ---------------------------------------------------------------------------
# Population constants
# ---------------------------------------------------------------------------

# Approximate carrying capacity by period (total global Smurf population)
CARRYING_CAPACITIES: List[Tuple[int, int, int]] = [
    # (start_year, end_year, K)
    (-1_500_000, -800_000,  2_000),
    (  -800_000, -300_000, 10_000),
    (  -300_000,  -74_000, 15_000),
    (   -74_000,  -40_000,  3_000),   # Toba bottleneck minimum
    (   -40_000,  -10_000, 40_000),
    (   -10_000,   -3_000, 200_000),
    (    -3_000,     -500,  80_000),   # Wizard Wars suppression
    (      -500,     1500, 300_000),
    (     1500,     2026,  500_000),
]

# ---------------------------------------------------------------------------
# Two-phase birth model
# ---------------------------------------------------------------------------
# Phase 1 (pre-stork, before -300,000 BCE): female-mediated reproduction only.
#   Each fertile female produces ~1 offspring per 15 years via normal biology.
#   Birth rate per Smurf = female_ratio * (1 - juvenile_fraction) / 15
#
# Phase 2 (post-stork, after -300,000 BCE): stork-mediated delivery dominates.
#   Storks bring babies to villages independently of female count — a semi-magical
#   mutualism. Rate is per-population, not per-female. Female ratio still affects
#   genetic diversity but not raw headcount birth rate.
#
# This correctly models why extreme male bias (~1 female per 5,000) doesn't cause
# extinction: the stork pipeline compensates exactly as Smurf lore implies.

BASE_FEMALE_BIRTH_RATE = 1.0 / STORK_DELIVERY_INTERVAL_YEARS  # 0.067/female/yr
BASE_STORK_BIRTH_RATE  = 0.010   # births/Smurf/yr after stork mutualism
STORK_MUTUALISM_YEAR   = -300_000  # when stork phase begins

# ---------------------------------------------------------------------------
# Era-specific mortality rates
# Smurfs have very low accident mortality due to longevity adaptations, but
# era-specific environmental threats (predation, volcanic winter, wizards) spike it.
# ---------------------------------------------------------------------------
ERA_MORTALITY: List[Tuple[int, int, float]] = [
    # (start, end, annual_rate)
    (-1_500_000, -800_000, 0.018),  # megafauna predation era, no tech
    (  -800_000, -300_000, 0.012),  # partially miniaturized, rudimentary tools
    (  -300_000,  -74_000, 0.008),  # stork age, better shelter, berry caching
    (   -74_000,  -40_000, 0.004),  # post-Toba, low predation (megafauna gone)
    (   -40_000,  -10_000, 0.003),  # cognitive revolution, fire, language
    (   -10_000,   -3_000, 0.0020), # agriculture, permanent villages, medicine
    (    -3_000,     -500, 0.0040), # wizard persecution era (elevated danger)
    (      -500,     2026, 0.0015), # stable magical civilization
]

# Crisis mortality multipliers (sustained, around turning-point years)
# The Toba Bottleneck is handled entirely by the population_delta_pct shock;
# no sustained multiplier needed (the shock already drops pop by 98.5%).
CRISIS_MORTALITY: Dict[str, float] = {
    "The Great Shrinking": 1.8,   # sustained predation pressure
    "The First Wizard War": 2.0,  # organized persecution campaigns
}

# Technology-driven mortality multipliers (each < 1.0 = reduction)
TECH_MORTALITY_REDUCTIONS: Dict[str, float] = {
    "fire_control":          0.88,
    "hollow_log_dwelling":   0.93,
    "mushroom_cultivation":  0.87,
    "concealment_magic":     0.72,
    "mushroom_architecture": 0.90,
    "underground_networks":  0.85,
    "healing_magic":         0.78,
    "village_fortification": 0.80,
    "herbal_pharmacology":   0.82,
}


@dataclass
class PopulationState:
    """Full state of the Smurf population at a single point in time."""
    year: int
    total: int
    females: int
    males: int
    juveniles: int           # under MATURATION_YEARS
    reproductive_females: int
    annual_births: float
    annual_deaths: float
    net_growth_rate: float   # fractional annual growth
    carrying_capacity: int
    at_capacity_fraction: float  # total / K
    active_crises: List[str]
    notes: List[str] = field(default_factory=list)


@dataclass
class PopulationRecord:
    """Full population history as a time-series."""
    states: List[PopulationState] = field(default_factory=list)

    def at_year(self, year: int) -> Optional[PopulationState]:
        """Return the closest state to the given year."""
        if not self.states:
            return None
        return min(self.states, key=lambda s: abs(s.year - year))

    def between(self, start: int, end: int) -> List[PopulationState]:
        return [s for s in self.states if start <= s.year <= end]


# ---------------------------------------------------------------------------
# Core dynamics functions
# ---------------------------------------------------------------------------

def carrying_capacity_at(year: int) -> int:
    for start, end, k in CARRYING_CAPACITIES:
        if start <= year <= end:
            return k
    return 100_000  # default


def base_mortality_rate_at(year: int) -> float:
    """Era-specific baseline mortality (before tech modifiers)."""
    for start, end, rate in ERA_MORTALITY:
        if start <= year <= end:
            return rate
    return 0.002


def mortality_rate_at(year: int, unlocked_techs: List[str]) -> float:
    """
    Compute annual mortality rate given year and technology state.
    Longevity trait reduces the era mortality; technology further reduces it.
    """
    era_rate = base_mortality_rate_at(year)

    # Longevity trait penetrance reduces mortality up to 50%
    longevity_trait = next(t for t in CORE_TRAITS if t.name == "exceptional_longevity")
    lon_p = trait_penetrance_at_year(longevity_trait, year)
    rate = era_rate * (1.0 - lon_p * 0.50)

    # Technology reductions (multiplicative)
    for tech, reduction in TECH_MORTALITY_REDUCTIONS.items():
        if tech in unlocked_techs:
            rate *= reduction

    return max(rate, 0.0005)  # hard floor: immortal Smurfs still have accidents


def birth_rate_at(
    year: int,
    population: float,
    females: int,
    reproductive_females: int,
    unlocked_techs: List[str],
) -> float:
    """
    Annual number of new Smurf births.

    Two-phase model:
      Phase 1 (pre-stork, before STORK_MUTUALISM_YEAR):
        Female-mediated only. Birth rate gated by reproductive female count.
      Phase 2 (post-stork, after STORK_MUTUALISM_YEAR):
        Stork pipeline provides a population-level birth rate independent of
        female count. Females still add a small bonus but no longer gate births.
        This compensates for extreme male bias without implying magic parthenogenesis.
    """
    if year < STORK_MUTUALISM_YEAR:
        # Pure female-mediated phase
        base = reproductive_females * BASE_FEMALE_BIRTH_RATE
        # Nutrition bonus if food-related techs present
        if "food_caching" in unlocked_techs:
            base *= 1.15
        return base
    else:
        # Stork-mediated phase: population-level baseline
        stork_births = population * BASE_STORK_BIRTH_RATE
        # Female bonus (small; females still matter for genetic diversity)
        female_bonus = reproductive_females * BASE_FEMALE_BIRTH_RATE * 0.15
        base = stork_births + female_bonus
        # Technology bonuses
        if "mushroom_cultivation" in unlocked_techs:
            base *= 1.12   # better nutrition -> storks deliver more
        if "healing_magic" in unlocked_techs:
            base *= 1.08   # infant survival boost
        return base


def crisis_mortality_multiplier(year: int) -> Tuple[float, List[str]]:
    """Return mortality multiplier and list of active crises at given year."""
    multiplier = 1.0
    crises = []
    for tp in TURNING_POINTS:
        if tp.crisis and abs(tp.year - year) < 2000:
            # Crisis window: severity tapers off linearly from epicenter
            proximity = 1.0 - abs(tp.year - year) / 2000.0
            crisis_mult = CRISIS_MORTALITY.get(tp.name, 2.0)
            multiplier *= (1.0 + (crisis_mult - 1.0) * proximity)
            crises.append(tp.name)
    return multiplier, crises


# ---------------------------------------------------------------------------
# Simulation stepper
# ---------------------------------------------------------------------------

def simulate_population(
    start_year: int = -1_500_000,
    end_year: int = 2026,
    step_years: int = 1000,
    initial_population: int = 50,
    unlocked_techs_by_year: Optional[Dict[int, List[str]]] = None,
) -> PopulationRecord:
    """
    Simulate the Smurf population from start_year to end_year.

    Parameters
    ----------
    start_year      : first year of simulation (negative = BCE)
    end_year        : last year (inclusive)
    step_years      : simulation time step in years
    initial_population : starting headcount
    unlocked_techs_by_year : dict mapping year -> list of newly unlocked techs

    Returns a PopulationRecord with one PopulationState per step.
    """
    if unlocked_techs_by_year is None:
        unlocked_techs_by_year = {}

    record = PopulationRecord()
    population = float(initial_population)
    unlocked_techs: List[str] = []

    year = start_year
    while year <= end_year:
        # Accumulate newly unlocked technologies
        for unlock_year, techs in unlocked_techs_by_year.items():
            if unlock_year <= year and not all(t in unlocked_techs for t in techs):
                for t in techs:
                    if t not in unlocked_techs:
                        unlocked_techs.append(t)

        # Also apply any turning-point tech unlocks
        for tp in TURNING_POINTS:
            if tp.tech_unlock and tp.year <= year and tp.tech_unlock not in unlocked_techs:
                unlocked_techs.append(tp.tech_unlock)

        # Sex/age structure for record (computed before sub-stepping)
        female_ratio = _estimate_female_ratio_at(year)
        females = max(1, int(population * female_ratio))
        males = max(0, int(population) - females)
        juvenile_fraction = _juvenile_fraction_at(year)
        juveniles = int(population * juvenile_fraction)
        reproductive_females = max(0, int(females * (1 - juvenile_fraction)))

        # Crisis check
        crisis_mult, crises = crisis_mortality_multiplier(year)
        k = carrying_capacity_at(year)

        # Instantaneous turning-point population shocks
        for tp in TURNING_POINTS:
            if year - step_years < tp.year <= year:
                shock = 1.0 + tp.population_delta_pct
                population = max(50.0, population * shock)

        # -----------------------------------------------------------------
        # Analytical logistic advance (eliminates Euler oscillation entirely)
        #
        # dN/dt = r * N * (1 - N/K),  with r = r_birth - r_death
        #
        # Exact solution: N(t) = K / (1 + (K/N0 - 1) * exp(-r * t))
        #
        # We compute r_birth and r_death at the current state (mid-step),
        # then advance the full step analytically.  This is numerically
        # stable for any step size — no sub-stepping needed.
        # -----------------------------------------------------------------
        fr        = _estimate_female_ratio_at(year)
        f_count   = max(1, int(population * fr))
        jf        = _juvenile_fraction_at(year)
        rf_count  = max(0, int(f_count * (1.0 - jf)))

        # Per-Smurf birth rate (unconstrained)
        raw_births_total = birth_rate_at(year, population, f_count, rf_count, unlocked_techs)
        r_birth = raw_births_total / max(population, 1.0)

        # Per-Smurf death rate
        r_death = mortality_rate_at(year, unlocked_techs) * crisis_mult

        # Intrinsic growth rate
        r = r_birth - r_death

        # Advance analytically
        population = _logistic_advance(population, r, k, step_years)
        population = max(50.0, population)

        # Record-keeping quantities (approximate annuals at this state)
        annual_births = r_birth * population
        annual_deaths = r_death * population
        net_annual    = annual_births - annual_deaths
        net_growth_rate = r * max(0.0, 1.0 - population / max(k, 1))

        notes = []
        epoch = epoch_at_year(year)
        if epoch:
            notes.append(f"Epoch: {epoch.name}")

        state = PopulationState(
            year=year,
            total=max(10, int(population)),
            females=females,
            males=males,
            juveniles=juveniles,
            reproductive_females=reproductive_females,
            annual_births=round(annual_births, 2),
            annual_deaths=round(annual_deaths, 2),
            net_growth_rate=round(net_growth_rate, 6),
            carrying_capacity=k,
            at_capacity_fraction=round(population / k, 3),
            active_crises=crises,
            notes=notes,
        )
        record.states.append(state)
        year += step_years

    return record


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def _logistic_advance(N: float, r: float, K: float, dt: float) -> float:
    """
    Advance population under logistic growth, analytically exact.

    ODE:  dN/dt = r * N * (1 - N/K)
    Solution: N(t) = K / (1 + (K/N0 - 1) * exp(-r*t))

    This formula is valid for:
      - N < K  (ratio > 0):  population grows toward K
      - N > K  (ratio < 0):  population declines toward K
      - r < 0              :  population declines toward 0

    No oscillation possible with any step size — unlike Euler stepping.
    """
    if N <= 0:
        return 50.0
    if K <= 0:
        return N
    if abs(r) < 1e-12:
        return N   # stationary

    if r > 0:
        # Exact logistic: works for both N < K (ratio > 0) and N > K (ratio < 0)
        ratio = K / N - 1.0
        exp_term = math.exp(-r * dt)
        denom = 1.0 + ratio * exp_term
        if denom <= 1e-9:
            # Denominator near zero → N would diverge; clamp to K
            return K
        new_N = K / denom
    else:
        # r < 0: unconstrained exponential decline (population below K decreasing)
        new_N = N * math.exp(r * dt)

    return max(50.0, new_N)


def _estimate_female_ratio_at(year: int) -> float:
    bias = next(t for t in CORE_TRAITS if t.name == "extreme_male_bias")
    bias_p = trait_penetrance_at_year(bias, year)
    return 0.5 - (0.5 - FEMALE_BIRTH_PROBABILITY) * bias_p


def _juvenile_fraction_at(year: int) -> float:
    """Fraction of population that is juvenile (pre-reproductive)."""
    lifespan = _estimate_lifespan_at(year)
    # Juveniles = MATURATION_YEARS / modal_lifespan (assuming flat age distribution)
    return min(0.4, MATURATION_YEARS / max(lifespan, MATURATION_YEARS + 1))


def _estimate_lifespan_at(year: int) -> float:
    lon = next(t for t in CORE_TRAITS if t.name == "exceptional_longevity")
    met = next(t for t in CORE_TRAITS if t.name == "slow_metabolism")
    lon_p = trait_penetrance_at_year(lon, year)
    met_p = trait_penetrance_at_year(met, year)
    return 80 + (TYPICAL_LIFESPAN_YEARS - 80) * (lon_p * 0.7 + met_p * 0.3)


def population_summary(state: PopulationState) -> str:
    """One-line summary of a population state."""
    year_str = f"{abs(state.year)} BCE" if state.year < 0 else f"{state.year} CE"
    crisis_str = f" [CRISIS: {', '.join(state.active_crises)}]" if state.active_crises else ""
    return (
        f"Year {year_str}: {state.total:,} Smurfs "
        f"({state.females} F / {state.males} M, "
        f"{state.juveniles} juvenile) "
        f"| births/yr: {state.annual_births:.1f}, deaths/yr: {state.annual_deaths:.1f} "
        f"| cap: {state.at_capacity_fraction:.1%}{crisis_str}"
    )
