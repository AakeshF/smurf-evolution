"""
epochs.py -- Smurf Evolutionary Epochs

Defines the major epochs of Smurf history from proto-hominid emergence to
present-day civilization, along with turning points (discrete events that
shift the simulation state) and epoch-level metadata used by the narrative
generator.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class TurningPoint:
    """A discrete historical event that meaningfully alters the simulation."""
    name: str
    year: int                      # negative = BCE
    description: str
    population_delta_pct: float    # fractional change (+/-) in population
    tech_unlock: Optional[str] = None      # technology name unlocked
    social_unlock: Optional[str] = None    # social structure unlocked
    trait_boost: Optional[Dict[str, float]] = None  # trait -> penetrance boost
    crisis: bool = False           # true = negative/catastrophic event


@dataclass
class Epoch:
    """A named period of Smurf history with characteristic features."""
    name: str
    start_year: int
    end_year: int
    description: str
    # Key characteristics (qualitative descriptors)
    social_stage: str
    primary_subsistence: str
    population_range: tuple         # (min, max) approximate headcount
    threats: List[str]
    achievements: List[str]
    turning_points: List[TurningPoint] = field(default_factory=list)
    color: str = "white"            # for display theming


# ---------------------------------------------------------------------------
# Turning points
# ---------------------------------------------------------------------------
TURNING_POINTS: List[TurningPoint] = [

    TurningPoint(
        name="The First Blue",
        year=-420_000,
        description=(
            "A spontaneous smurfin-pathway mutation sweeps through the proto-Smurf "
            "population. Within 3,000 years the blue phenotype achieves near-fixation. "
            "Individuals who lack it become increasingly marginalized in mating "
            "competitions."
        ),
        population_delta_pct=0.0,
        trait_boost={"blue_pigmentation": 0.15},
    ),

    TurningPoint(
        name="The Great Shrinking",
        year=-800_000,
        description=(
            "A sustained 50,000-year period of megafaunal expansion forces "
            "proto-Smurfs into ever-smaller forest refugia. Body mass drops ~60% "
            "in 80,000 years -- one of the fastest size reductions in any primate "
            "lineage. Survivors occupy the understory niche permanently."
        ),
        population_delta_pct=-0.35,
        crisis=True,
        trait_boost={"miniaturization": 0.20, "slow_metabolism": 0.10},
    ),

    TurningPoint(
        name="Stork Pact",
        year=-300_000,
        description=(
            "Smurfs begin leaving food offerings near Ciconia nesting sites. Over "
            "generations a mutualism crystallizes: storks transport Smurf eggs to "
            "warm nest-villages in exchange for food and protection from egg "
            "predators. This is the earliest recorded Smurf-animal cooperative bond."
        ),
        population_delta_pct=0.12,
        social_unlock="stork_mutualism",
        trait_boost={"stork_oviposition": 0.25},
    ),

    TurningPoint(
        name="The Toba Bottleneck",
        year=-74_000,
        description=(
            "The Toba supervolcano eruption triggers a decade-long volcanic winter. "
            "The global Smurf population collapses from ~12,000 to an estimated 180 "
            "individuals -- a near-extinction event. Survivors cluster in a single "
            "equatorial refugium. This bottleneck permanently constrains Smurf "
            "genetic diversity and likely accelerates fixation of all remaining "
            "polymorphisms including the hat-thermoregulation phenotype."
        ),
        population_delta_pct=-0.985,
        crisis=True,
        trait_boost={"hat_thermoregulation": 0.30, "collective_empathy": 0.20},
    ),

    TurningPoint(
        name="The First Fire Circle",
        year=-60_000,
        description=(
            "Evidence of controlled hearth use at the Azur Cave site (modern-day "
            "Belgium). Smurfs begin gathering around fires for warmth and protection, "
            "accidentally creating the first communal cooking tradition. The shared "
            "meal becomes the social nucleus around which all future village "
            "organization crystallizes."
        ),
        population_delta_pct=0.08,
        tech_unlock="fire_control",
        social_unlock="communal_hearth",
    ),

    TurningPoint(
        name="The Language Leap",
        year=-45_000,
        description=(
            "Emergence of the Proto-Smurf language with its remarkable property: "
            "nearly every noun can be replaced by the word 'smurf' through pragmatic "
            "inference. Linguistic anthropologists believe this extreme lexical "
            "compression was adaptive in a small community where shared context "
            "was near-total. The language encodes social role, emotional state, "
            "and action simultaneously."
        ),
        population_delta_pct=0.05,
        social_unlock="symbolic_language",
    ),

    TurningPoint(
        name="The Role Differentiation Crisis",
        year=-30_000,
        description=(
            "As the population grows past ~500 individuals, behavioral role "
            "specialization shifts from flexible to genetically canalized. "
            "Smurfs with conflicting role identities fight destabilizing "
            "turf battles. Eventually a stable division of labor emerges: "
            "foragers, builders, healers, artists, and defenders self-sort "
            "into complementary niches."
        ),
        population_delta_pct=-0.10,
        crisis=True,
        social_unlock="role_specialization",
        trait_boost={"role_specialization_drive": 0.25},
    ),

    TurningPoint(
        name="First Elder Council",
        year=-20_000,
        description=(
            "The oldest surviving Smurf -- approximately 380 years old at the time -- "
            "is recognized as the supreme arbiter of disputes. This is the origin of "
            "the Papa Smurf institution. The red hat distinguishes elder status. "
            "Gerontocratic governance spreads to all villages within 2,000 years."
        ),
        population_delta_pct=0.06,
        social_unlock="gerontocracy",
        trait_boost={"gerontocratic_deference": 0.30},
    ),

    TurningPoint(
        name="Mushroom Domestication",
        year=-9_000,
        description=(
            "Smurfs begin deliberately cultivating Amanita smurfaria and related "
            "fungi within hollow stumps and purpose-built underground chambers. "
            "This is the Smurf Neolithic Revolution: food surpluses enable "
            "population growth and free cognitive resources for craft and "
            "knowledge production."
        ),
        population_delta_pct=0.25,
        tech_unlock="mushroom_cultivation",
        social_unlock="sedentary_village",
    ),

    TurningPoint(
        name="The Great Map-Making",
        year=-6_000,
        description=(
            "Nomadic Smurf bands begin producing bark-chart maps of berry routes "
            "and water sources. The maps are so detailed -- annotated at centimeter "
            "scale -- that they constitute the first known cartographic tradition "
            "at any body size. Trade networks form between villages following "
            "shared map conventions."
        ),
        population_delta_pct=0.08,
        tech_unlock="cartography",
        social_unlock="inter_village_trade",
    ),

    TurningPoint(
        name="Discovery of Smurfberry Fermentation",
        year=-4_500,
        description=(
            "Accidentally fermented Smurfberry stores produce a mildly intoxicating "
            "blue beverage. Initially a ritual substance used only in elder ceremonies, "
            "it becomes a trade commodity within 500 years. The beverage industry "
            "is the first recorded Smurf economic sector."
        ),
        population_delta_pct=0.04,
        tech_unlock="fermentation",
        social_unlock="ritual_economy",
    ),

    TurningPoint(
        name="The First Wizard War",
        year=-3_000,
        description=(
            "Human alchemists discover that Smurf essence -- specifically smurfin "
            "extract -- is the key ingredient in a universal solvent. A century of "
            "organized hunts reduces the global Smurf population by ~40%. Surviving "
            "villages invest heavily in concealment magic, underground construction, "
            "and alliances with forest spirits. Papa Smurf lineages develop the "
            "first formal magical training curriculum."
        ),
        population_delta_pct=-0.40,
        crisis=True,
        tech_unlock="concealment_magic",
        social_unlock="village_fortification",
        trait_boost={"magical_aptitude": 0.20, "gerontocratic_deference": 0.15},
    ),

    TurningPoint(
        name="The Mushroom City Period",
        year=-1_500,
        description=(
            "The first large-scale Smurf settlements emerge: clusters of up to 120 "
            "mushroom-cap dwellings arranged concentrically around a central plaza. "
            "Architectural standardization implies coordinated planning. The mushroom "
            "house design -- warm, structurally sound, naturally camouflaged -- "
            "is never surpassed and persists to the present day."
        ),
        population_delta_pct=0.20,
        tech_unlock="mushroom_architecture",
        social_unlock="urban_village",
    ),

    TurningPoint(
        name="The Smurf Renaissance",
        year=-500,
        description=(
            "A flowering of arts, scholarship, and magical theory. Smurfs develop "
            "a written script (the Smurfic alphabet, 34 glyphs), musical notation, "
            "herbal pharmacology, and the first astronomical calendar calibrated to "
            "Smurf-scale timekeeping. Papa Smurf of the era, Azuriel the Blue, "
            "compiles the first Grand Smurf Encyclopedia."
        ),
        population_delta_pct=0.05,
        tech_unlock="writing_system",
        social_unlock="scholarly_tradition",
    ),

    TurningPoint(
        name="The Smurfette Emergence",
        year=1964,
        description=(
            "The first artificial Smurf -- created by the wizard Gargamel from clay "
            "and dark magic -- is subsequently transformed into a fully biological "
            "female Smurf through Papa Smurf's counter-spell. This event triggers "
            "the first genuine reproductive biology crisis in recorded Smurf history: "
            "a single fertile female in a village of 99. The community adapts via "
            "elaborate social protocols that prevent reproductive conflict."
        ),
        population_delta_pct=0.01,
        crisis=False,
        social_unlock="female_integration_protocols",
        trait_boost={"collective_empathy": 0.05},
    ),

    TurningPoint(
        name="The Great Smurf-Human Detente",
        year=1981,
        description=(
            "Following the animated documentary series broadcast globally, Smurfs "
            "gain unprecedented human awareness -- mostly benign. Some villages "
            "begin cautious, indirect communication with sympathetic human children. "
            "The Gargamel threat continues but is increasingly countered by the "
            "village's accumulated magical arsenal."
        ),
        population_delta_pct=0.02,
        social_unlock="human_awareness_protocols",
    ),
]


# ---------------------------------------------------------------------------
# Epochs
# ---------------------------------------------------------------------------
EPOCHS: List[Epoch] = [

    Epoch(
        name="The Primordial Shrinking",
        start_year=-1_500_000,
        end_year=-700_000,
        description=(
            "Proto-Smurf hominids (Homo praesmurficus) inhabit the forest margins "
            "of proto-Europe. Megafaunal predation drives explosive miniaturization. "
            "Bands of 8-15 individuals subsist on insects, berries, and small fungi. "
            "No language, no fire, no tools beyond found objects. Blue pigmentation "
            "is beginning its sweep through the population."
        ),
        social_stage="Nomadic bands",
        primary_subsistence="Foraging / insectivory",
        population_range=(50, 2_000),
        threats=["predation", "glaciation", "starvation", "disease"],
        achievements=["bipedalism", "social grouping", "proto-blue pigmentation"],
        color="gray",
        turning_points=[tp for tp in TURNING_POINTS if -1_500_000 <= tp.year <= -700_001],
    ),

    Epoch(
        name="The Blue Dawn",
        start_year=-700_000,
        end_year=-300_000,
        description=(
            "Miniaturization complete. The blue phenotype fixes. Exceptional longevity "
            "emerges as slow metabolism confers radical life extension. Population "
            "remains tiny (<<10,000) due to the developing male sex bias. First hints "
            "of inter-band social signaling -- proto-language clicks and whistle codes."
        ),
        social_stage="Extended family bands",
        primary_subsistence="Foraging, early food caching",
        population_range=(500, 8_000),
        threats=["predation", "competition", "glaciation", "low birth rate"],
        achievements=[
            "full blue pigmentation",
            "near-complete miniaturization",
            "longevity > 200 years modal",
            "proto-language",
            "food caching",
        ],
        color="blue",
        turning_points=[tp for tp in TURNING_POINTS if -700_000 <= tp.year <= -300_001],
    ),

    Epoch(
        name="The Stork Age",
        start_year=-300_000,
        end_year=-74_000,
        description=(
            "The stork mutualism transforms Smurf reproduction. Egg mortality falls "
            "dramatically. Communities grow larger and more stable. The shared "
            "nest-village concept emerges. First evidence of deliberate habitat "
            "modification -- clearing understory, planting berry bushes near camps."
        ),
        social_stage="Semi-permanent camps",
        primary_subsistence="Foraging + early habitat modification",
        population_range=(2_000, 15_000),
        threats=["predation", "stork disruption", "glaciation"],
        achievements=[
            "stork mutualism",
            "semi-permanent settlement",
            "berry cultivation (informal)",
            "first bone tools",
            "body decoration (ochre)",
        ],
        color="cyan",
        turning_points=[tp for tp in TURNING_POINTS if -300_000 <= tp.year <= -74_001],
    ),

    Epoch(
        name="The Bottleneck and Rebirth",
        start_year=-74_000,
        end_year=-40_000,
        description=(
            "The Toba catastrophe drives Smurfs to the edge of extinction. A single "
            "refugium group of ~180 individuals carries the entire species through "
            "a millennium of volcanic winter. The genetic bottleneck is severe -- "
            "all living Smurfs descend from this group. The recovery is slow, "
            "perhaps 8,000 years before populations reach pre-Toba levels. "
            "Hat thermoregulation becomes fixed during this cold period."
        ),
        social_stage="Single refugee community",
        primary_subsistence="Crisis foraging, stored food",
        population_range=(180, 5_000),
        threats=["volcanic winter", "starvation", "inbreeding depression", "cold"],
        achievements=[
            "genetic bottleneck survival",
            "hat thermoregulation fixes",
            "collective food stores",
            "proto-ritual behavior",
        ],
        color="dark_gray",
        turning_points=[tp for tp in TURNING_POINTS if -74_000 <= tp.year <= -40_001],
    ),

    Epoch(
        name="The Cognitive Revolution",
        start_year=-40_000,
        end_year=-10_000,
        description=(
            "An explosion of behavioral modernity: symbolic language, fire control, "
            "art, music, and role specialization all emerge within 10,000 years. "
            "The Proto-Smurf language with its radical smurf-substitution grammar "
            "evolves. Inter-band trade begins along river valleys. Elder councils "
            "consolidate authority. Population recovers and expands into new "
            "European forest zones."
        ),
        social_stage="Tribal networks with elder councils",
        primary_subsistence="Foraging, fire cooking, early trade",
        population_range=(3_000, 40_000),
        threats=["rival bands", "megafauna", "seasonal scarcity"],
        achievements=[
            "fully symbolic language",
            "fire control",
            "music and art",
            "role specialization",
            "first elder (Papa Smurf) institution",
            "inter-band trade networks",
        ],
        color="orange",
        turning_points=[tp for tp in TURNING_POINTS if -40_000 <= tp.year <= -10_001],
    ),

    Epoch(
        name="The Mushroom Neolithic",
        start_year=-10_000,
        end_year=-3_000,
        description=(
            "Deliberate mushroom cultivation and Smurfberry orcharding create the "
            "first food surpluses. Villages become permanent. Population grows "
            "rapidly by Smurf standards. Division of labor deepens: some Smurfs "
            "never forage, instead spending entire lifetimes (centuries!) refining "
            "craft, scholarship, or magic. The Mushroom House architectural tradition "
            "is standardized. Bark-chart cartography enables inter-village trade "
            "networks spanning hundreds of kilometers."
        ),
        social_stage="Permanent agricultural villages",
        primary_subsistence="Mushroom farming, Smurfberry orchards, trade",
        population_range=(20_000, 200_000),
        threats=["crop failure", "rival species competition", "inter-village conflict"],
        achievements=[
            "mushroom domestication",
            "Smurfberry orcharding",
            "mushroom-house architecture",
            "bark-chart cartography",
            "inter-village trade",
            "fermentation industry",
            "formal elder (Papa Smurf) governance",
        ],
        color="green",
        turning_points=[tp for tp in TURNING_POINTS if -10_000 <= tp.year <= -3_001],
    ),

    Epoch(
        name="The Age of Wizards",
        start_year=-3_000,
        end_year=-500,
        description=(
            "Human civilizations rise and, with them, human sorcery. The discovery "
            "that Smurf essence is alchemically invaluable triggers centuries of "
            "persecution. The Smurf population collapses, recovers, and restructures "
            "entirely around concealment and magical defense. Papa Smurf lineages "
            "invest enormous resources in magical training. The Mushroom City period "
            "sees dense, well-hidden villages become the new norm. Despite the "
            "existential threat, this epoch also produces the greatest flowering of "
            "Smurf magical theory."
        ),
        social_stage="Fortified hidden villages, magical guilds",
        primary_subsistence="Diversified farming, trade, magic-aided production",
        population_range=(8_000, 150_000),
        threats=["wizard persecution", "habitat destruction", "human expansion"],
        achievements=[
            "concealment magic",
            "village fortification",
            "formal magical curriculum",
            "large-scale mushroom cities",
            "diplomatic alliances with forest spirits",
            "written Smurfic script",
            "astronomical calendar",
        ],
        color="purple",
        turning_points=[tp for tp in TURNING_POINTS if -3_000 <= tp.year <= -501],
    ),

    Epoch(
        name="The Classical Era",
        start_year=-500,
        end_year=1500,
        description=(
            "A long period of relative stability punctuated by periodic Gargamel-type "
            "threats. The Renaissance of -500 BCE leaves a lasting scholarly tradition. "
            "Population plateaus due to the hard biological ceiling imposed by the "
            "extreme male sex ratio. Villages develop rich internal cultures: "
            "fine cuisine, competitive music, elaborate craft specialization. "
            "The Papa Smurf institution becomes highly formalized -- succession "
            "criteria, ceremonial roles, and the red-hat investiture ritual all "
            "crystallize in this period."
        ),
        social_stage="Stable village-states with Papa Smurf theocracy",
        primary_subsistence="Mature mixed farming, craft trade, magical services",
        population_range=(50_000, 300_000),
        threats=["periodic wizard threats", "political succession crises", "inbreeding"],
        achievements=[
            "Smurfic writing system",
            "Grand Encyclopedia tradition",
            "formal music and arts",
            "herbal pharmacology",
            "stable gerontocracy",
            "long-distance magical communication",
        ],
        color="gold",
        turning_points=[tp for tp in TURNING_POINTS if -500 <= tp.year <= 1499],
    ),

    Epoch(
        name="The Modern Age",
        start_year=1500,
        end_year=2026,
        description=(
            "Human industrialization reshapes Smurf habitat. Villages retreat deeper "
            "into remaining old-growth forest. The animated documentary series of "
            "1981 paradoxically improves Smurf security -- widespread human "
            "affection creates a protective cultural shield. The Smurfette emergence "
            "event of 1964 triggers the deepest reproductive biology rethink in "
            "millennia. Present-day villages are technologically sophisticated by "
            "their own standards: magical computation, stork-based messaging networks, "
            "and an extensive oral+written knowledge commons maintained by Papa Smurf "
            "lineages now in their 5th century of continuous rulership."
        ),
        social_stage="Magical-technology village-states, quasi-diplomatic with humans",
        primary_subsistence="Intensive farming, magical production, knowledge economy",
        population_range=(80_000, 500_000),
        threats=["habitat loss", "Gargamel and successors", "reproductive isolation"],
        achievements=[
            "magical computation",
            "stork messaging networks",
            "knowledge commons",
            "female integration protocols",
            "indirect human diplomacy",
            "500+ year unbroken Papa Smurf governance",
        ],
        color="bright_blue",
        turning_points=[tp for tp in TURNING_POINTS if 1500 <= tp.year <= 2026],
    ),
]


def epoch_at_year(year: int) -> Optional[Epoch]:
    """Return the epoch containing the given year, or None."""
    for epoch in EPOCHS:
        if epoch.start_year <= year <= epoch.end_year:
            return epoch
    return None


def turning_points_near_year(year: int, window: int = 5_000) -> List[TurningPoint]:
    """Return turning points within window years of the given year."""
    return [tp for tp in TURNING_POINTS if abs(tp.year - year) <= window]


def turning_points_in_range(start: int, end: int) -> List[TurningPoint]:
    """Return all turning points within [start, end]."""
    return sorted(
        [tp for tp in TURNING_POINTS if start <= tp.year <= end],
        key=lambda tp: tp.year
    )


from typing import Optional
