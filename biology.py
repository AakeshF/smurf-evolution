"""
biology.py — Smurf Evolutionary Biology

Models the unique biological traits of Smurfs (Homo smurficus) and the
environmental pressures that shaped them across geological and historical time.

Canonical biological parameters (sourced from Peyo's original works):
  - Height:      ~3 apples tall (~9.5 cm)
  - Lifespan:    400-1,000 years (Papa Smurf ~546 years at show start)
  - Skin:        Deep cyan-blue (melanin variant: smurfin)
  - Sex ratio:   Extremely male-biased; fertile females ~1 per 5,000
  - Gestation:   Delivered by stork (oviparous-adjacent; eggs incubated externally)
  - Diet:        Omnivore; heavy dependence on Smurfberries + fungi
  - Range:       Temperate deciduous forest; riparian zones
"""

from dataclasses import dataclass, field
from typing import Dict, List
import math


# ---------------------------------------------------------------------------
# Physical constants
# ---------------------------------------------------------------------------
SMURF_HEIGHT_CM = 9.5           # ~3 apples
SMURF_MASS_KG = 0.028           # scaled from human ~70 kg via cube-law
SMURF_BRAIN_ML = 0.62           # scaled cranial volume (EQ comparable to humans)
METABOLIC_RATE_KCAL_DAY = 12    # miniaturized but warm-blooded
MAX_LIFESPAN_YEARS = 1200       # upper theoretical limit
TYPICAL_LIFESPAN_YEARS = 550    # modal lifespan (post-civilization)
MATURATION_YEARS = 50           # juvenile period before reproductive maturity
FEMALE_BIRTH_PROBABILITY = 0.0002   # ~1 in 5,000 births
STORK_DELIVERY_INTERVAL_YEARS = 15  # mean inter-birth interval per female


@dataclass
class BiologicalTrait:
    """A heritable trait with a penetrance in the population (0-1)."""
    name: str
    description: str
    emergence_year: int         # BCE if negative, CE if positive
    penetrance: float = 0.0    # fraction of population expressing the trait
    heritability: float = 0.8
    fitness_effect: float = 0.0 # positive = beneficial, negative = costly


@dataclass
class EvolutionaryPressure:
    """An environmental or social force shaping trait selection."""
    name: str
    description: str
    start_year: int
    end_year: int               # use 9999 for ongoing
    intensity: float            # 0-1, strength of selection
    target_traits: List[str]
    direction: str              # 'positive' or 'negative'


# ---------------------------------------------------------------------------
# Canonical trait catalogue
# ---------------------------------------------------------------------------
CORE_TRAITS: List[BiologicalTrait] = [

    BiologicalTrait(
        name="blue_pigmentation",
        description=(
            "Smurfin-based cyanotic skin pigmentation. Arose as countershading "
            "camouflage against blue-sky backgrounds when proto-Smurfs occupied "
            "canopy niches, later becoming sexually selected and socially reinforcing."
        ),
        emergence_year=-420_000,
        fitness_effect=0.12,
    ),

    BiologicalTrait(
        name="miniaturization",
        description=(
            "Extreme body-size reduction (island dwarfism analog) driven by resource "
            "scarcity in dense forest understory. Reduces caloric requirements by ~98% "
            "vs ancestral hominids, enabling survival on mushroom and berry diets."
        ),
        emergence_year=-800_000,
        fitness_effect=0.25,
    ),

    BiologicalTrait(
        name="slow_metabolism",
        description=(
            "Mass-specific metabolic rate ~40% below Kleiber prediction for body mass. "
            "Coupled with telomerase overexpression, this drives the exceptional "
            "longevity phenotype."
        ),
        emergence_year=-900_000,
        fitness_effect=0.30,
    ),

    BiologicalTrait(
        name="exceptional_longevity",
        description=(
            "Effective biological near-immortality from oxidative stress resistance "
            "and continuous telomere maintenance. Individuals typically survive "
            "400-1,000 years barring predation or accident."
        ),
        emergence_year=-700_000,
        fitness_effect=0.35,
    ),

    BiologicalTrait(
        name="extreme_male_bias",
        description=(
            "Sex-determination system produces ~99.98% male offspring. Hypothesized "
            "mechanism: Y-linked meiotic driver suppressing X-bearing sperm. Females "
            "arise only via rare meiotic errors or external magical interference."
        ),
        emergence_year=-500_000,
        fitness_effect=-0.05,  # net negative: limits genetic diversity
    ),

    BiologicalTrait(
        name="stork_oviposition",
        description=(
            "Eggs are deposited externally and transported to the village by migratory "
            "storks (Ciconia smurfica, a co-evolved mutualist). Reduces maternal "
            "mortality and outsources incubation risk."
        ),
        emergence_year=-300_000,
        fitness_effect=0.18,
    ),

    BiologicalTrait(
        name="smurfberry_dependency",
        description=(
            "Obligate partial dependence on Smurfberries (Vaccinium smurficus) for "
            "Vitamin S -- a novel cofactor required for smurfin synthesis and neural "
            "function. Creates niche lock-in to berry-rich habitats."
        ),
        emergence_year=-600_000,
        fitness_effect=0.05,
    ),

    BiologicalTrait(
        name="high_encephalization",
        description=(
            "Brain-to-body ratio exceeding human EQ at equivalent mass. Cognitive "
            "capacity supports complex language, tool use, and abstract reasoning "
            "despite miniature size. Energetically expensive but strongly selected "
            "via social competition."
        ),
        emergence_year=-350_000,
        fitness_effect=0.40,
    ),

    BiologicalTrait(
        name="collective_empathy",
        description=(
            "Enhanced mirror-neuron density and oxytocin sensitivity producing "
            "near-compulsive prosocial behavior. Evolved to maintain cohesion in "
            "small, genetically similar groups under predation pressure."
        ),
        emergence_year=-200_000,
        fitness_effect=0.22,
    ),

    BiologicalTrait(
        name="gerontocratic_deference",
        description=(
            "Hardwired deference to the oldest surviving individual, reinforced by "
            "neurochemical reward (serotonin spike) upon receiving elder guidance. "
            "Adaptively concentrates accumulated knowledge in long-lived leaders."
        ),
        emergence_year=-100_000,
        fitness_effect=0.28,
    ),

    BiologicalTrait(
        name="hat_thermoregulation",
        description=(
            "White phrygian-style hat evolved as a cranial heat-dissipation organ. "
            "Felt-like material wicks sweat; ovoid shape maximizes convective surface "
            "area. Red coloration in elders may signal vasodilation efficiency."
        ),
        emergence_year=-80_000,
        fitness_effect=0.08,
    ),

    BiologicalTrait(
        name="role_specialization_drive",
        description=(
            "Genetic predisposition toward a single dominant behavioral archetype "
            "(musical, culinary, combative, scholarly, etc.). Likely a pleiotropic "
            "effect of loci governing occupational imprinting, analogous to "
            "eusocial insect caste determination."
        ),
        emergence_year=-50_000,
        fitness_effect=0.15,
    ),

    BiologicalTrait(
        name="magical_aptitude",
        description=(
            "Capacity to interface with ambient magical fields via specialized "
            "thalamocortical oscillations. Rare (~1% high expression) but provides "
            "enormous group benefit; strongly selected in village leaders."
        ),
        emergence_year=-30_000,
        fitness_effect=0.20,
    ),
]


# ---------------------------------------------------------------------------
# Evolutionary pressures
# ---------------------------------------------------------------------------
EVOLUTIONARY_PRESSURES: List[EvolutionaryPressure] = [

    EvolutionaryPressure(
        name="megafauna_predation",
        description=(
            "Large Miocene-Pliocene predators (big cats, raptors, ancestral wizards) "
            "exert crushing predation pressure on surface-dwelling proto-Smurfs, "
            "selecting for miniaturization, camouflage, and tight social clustering."
        ),
        start_year=-1_500_000,
        end_year=-50_000,
        intensity=0.9,
        target_traits=["miniaturization", "blue_pigmentation", "collective_empathy"],
        direction="positive",
    ),

    EvolutionaryPressure(
        name="forest_understory_niche",
        description=(
            "Competition with other small mammals for canopy and understory food "
            "sources drives dietary specialization toward Smurfberries and fungi, "
            "reinforcing small body size."
        ),
        start_year=-900_000,
        end_year=-5_000,
        intensity=0.6,
        target_traits=["miniaturization", "smurfberry_dependency", "slow_metabolism"],
        direction="positive",
    ),

    EvolutionaryPressure(
        name="winter_resource_scarcity",
        description=(
            "Glacial cycles periodically eliminate Smurfberry crops, selecting for "
            "food storage behavior, mushroom cultivation, and community resource sharing."
        ),
        start_year=-500_000,
        end_year=-10_000,
        intensity=0.7,
        target_traits=["collective_empathy", "role_specialization_drive"],
        direction="positive",
    ),

    EvolutionaryPressure(
        name="wizard_persecution",
        description=(
            "Beginning ~3,000 BCE, human sorcerers (proto-Gargamels) discover that "
            "Smurf essence catalyzes alchemical reactions. Intense selection for "
            "concealment, village fortification, and magical countermeasures."
        ),
        start_year=-3_000,
        end_year=9999,
        intensity=0.85,
        target_traits=["magical_aptitude", "collective_empathy", "gerontocratic_deference"],
        direction="positive",
    ),

    EvolutionaryPressure(
        name="male_bias_longevity_compensation",
        description=(
            "Near-absence of females severely limits reproductive rate, creating "
            "strong selection for mechanisms that increase effective birth rate: "
            "longer lifespan, stork mutualism, and alloparental care."
        ),
        start_year=-500_000,
        end_year=9999,
        intensity=0.5,
        target_traits=["exceptional_longevity", "stork_oviposition", "collective_empathy"],
        direction="positive",
    ),

    EvolutionaryPressure(
        name="knowledge_accumulation_premium",
        description=(
            "As technology and social complexity grow, accumulated knowledge in "
            "long-lived elders becomes critical. Groups with stronger gerontocratic "
            "deference outcompete those without."
        ),
        start_year=-20_000,
        end_year=9999,
        intensity=0.6,
        target_traits=["gerontocratic_deference", "exceptional_longevity", "magical_aptitude"],
        direction="positive",
    ),
]


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def trait_penetrance_at_year(trait: BiologicalTrait, year: int) -> float:
    """
    Compute what fraction of the population expresses a given trait at a
    given year. Penetrance rises sigmoidally from 0 at emergence to ~1
    over ~500,000 years (adjusted by fitness effect).
    """
    if year < trait.emergence_year:
        return 0.0
    years_since = year - trait.emergence_year
    rate = 0.00001 * (1 + max(trait.fitness_effect, 0) * 3)
    penetrance = 1.0 / (1.0 + math.exp(-rate * (years_since - 200_000)))
    return min(1.0, max(0.0, round(penetrance, 4)))


def active_pressures_at_year(year: int) -> List[EvolutionaryPressure]:
    """Return all pressures active at the given year."""
    return [p for p in EVOLUTIONARY_PRESSURES if p.start_year <= year <= p.end_year]


def net_fitness_modifier(year: int) -> float:
    """
    Aggregate fitness modifier from all active pressures at a given year.
    Returns a multiplier applied to population growth rate.
    """
    modifier = 1.0
    for pressure in active_pressures_at_year(year):
        if pressure.direction == "positive":
            modifier *= (1 + pressure.intensity * 0.1)
        else:
            modifier *= (1 - pressure.intensity * 0.1)
    return modifier


def smurf_biology_snapshot(year: int) -> Dict:
    """Return a full biological snapshot of the Smurf population at a year."""
    traits = {}
    for trait in CORE_TRAITS:
        traits[trait.name] = {
            "penetrance": trait_penetrance_at_year(trait, year),
            "description": trait.description,
            "emerged": trait.emergence_year <= year,
        }
    return {
        "year": year,
        "traits": traits,
        "active_pressures": [p.name for p in active_pressures_at_year(year)],
        "net_fitness_modifier": net_fitness_modifier(year),
        "lifespan_estimate": _estimate_lifespan(year),
        "female_ratio": _estimate_female_ratio(year),
    }


def _estimate_lifespan(year: int) -> float:
    """Modal lifespan estimate given evolutionary stage."""
    base = 80
    lon = next(t for t in CORE_TRAITS if t.name == "exceptional_longevity")
    met = next(t for t in CORE_TRAITS if t.name == "slow_metabolism")
    lon_p = trait_penetrance_at_year(lon, year)
    met_p = trait_penetrance_at_year(met, year)
    return base + (TYPICAL_LIFESPAN_YEARS - base) * (lon_p * 0.7 + met_p * 0.3)


def _estimate_female_ratio(year: int) -> float:
    """Estimated fraction of population that is female."""
    bias = next(t for t in CORE_TRAITS if t.name == "extreme_male_bias")
    bias_p = trait_penetrance_at_year(bias, year)
    return 0.5 - (0.5 - FEMALE_BIRTH_PROBABILITY) * bias_p
