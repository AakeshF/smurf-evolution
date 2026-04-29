"""
technology.py -- Smurf Technology Tree

Defines the complete technology tree for Smurf civilization, calibrated to
their unique constraints:
  - 9.5 cm body size (affects tools, construction, materials)
  - Forest/understory habitat (fungal, botanical, animal-based materials)
  - Magical aptitude as a parallel development track
  - Extreme longevity (single inventor can refine a technology for centuries)
  - Village scale (~100 individuals max per settlement)

Each technology has prerequisites, an approximate unlock year, and effects
on population, mortality, and narrative flavor.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set


@dataclass
class Technology:
    """A discrete technology in the Smurf tech tree."""
    name: str
    display_name: str
    category: str                   # "subsistence" | "shelter" | "craft" | "magic" | "social" | "knowledge"
    description: str
    unlock_year: int                # approximate year first unlocked (negative = BCE)
    prerequisites: List[str]        # names of required techs
    effects: Dict[str, float]       # key -> value modifier (e.g. "mortality": 0.9)
    flavor: str                     # one-sentence narrative flavor
    smurf_scale_note: str           # how this works at Smurf scale specifically


# ---------------------------------------------------------------------------
# Technology definitions
# ---------------------------------------------------------------------------
TECHNOLOGIES: List[Technology] = [

    # ---- SUBSISTENCE -------------------------------------------------------
    Technology(
        name="foraging",
        display_name="Instinctive Foraging",
        category="subsistence",
        description="Collection of wild Smurfberries, insects, grubs, and fungi.",
        unlock_year=-1_500_000,
        prerequisites=[],
        effects={"base_food": 1.0},
        flavor="The primordial art of finding things to eat before something eats you.",
        smurf_scale_note="A single Smurf can forage a 10m radius -- their entire world.",
    ),

    Technology(
        name="food_caching",
        display_name="Food Caching",
        category="subsistence",
        description="Deliberate storage of dried berries and fungi in bark containers.",
        unlock_year=-400_000,
        prerequisites=["foraging"],
        effects={"winter_survival": 1.3, "mortality": 0.93},
        flavor="The first hedge against tomorrow.",
        smurf_scale_note="A thimble-sized cache can feed a Smurf for a week.",
    ),

    Technology(
        name="fire_control",
        display_name="Fire Control",
        category="subsistence",
        description="Deliberate ignition and maintenance of fire for warmth and cooking.",
        unlock_year=-60_000,
        prerequisites=["food_caching"],
        effects={"mortality": 0.90, "food_nutrition": 1.4},
        flavor="Gathered around flames no bigger than a candle, they became something new.",
        smurf_scale_note="Smurf-fires are tiny -- a burning acorn cap suffices for warmth.",
    ),

    Technology(
        name="mushroom_cultivation",
        display_name="Mushroom Cultivation",
        category="subsistence",
        description=(
            "Deliberate cultivation of edible fungi in controlled underground chambers "
            "and hollow logs. The Smurf Neolithic Revolution."
        ),
        unlock_year=-9_000,
        prerequisites=["fire_control", "food_caching"],
        effects={"food_surplus": 2.5, "mortality": 0.85, "population_cap": 1.5},
        flavor="A Smurf with a spore and a hollow stump changed the world.",
        smurf_scale_note=(
            "Underground mycelium networks managed by Farmer Smurf equivalents. "
            "One mature colony feeds 20 Smurfs for a season."
        ),
    ),

    Technology(
        name="smurfberry_orcharding",
        display_name="Smurfberry Orcharding",
        category="subsistence",
        description="Deliberate cultivation and selective breeding of Smurfberry bushes.",
        unlock_year=-8_000,
        prerequisites=["mushroom_cultivation"],
        effects={"vitamin_s_security": 1.0, "food_surplus": 1.4},
        flavor="Vitamin S deficiency is no longer an existential threat.",
        smurf_scale_note="A single bush produces 10,000 berries -- years of Smurf supply.",
    ),

    Technology(
        name="fermentation",
        display_name="Smurfberry Fermentation",
        category="subsistence",
        description="Production of fermented Smurfberry beverages for ritual and trade.",
        unlock_year=-4_500,
        prerequisites=["smurfberry_orcharding"],
        effects={"trade_value": 1.5, "social_cohesion": 1.2},
        flavor="Blue wine: the lubricant of Smurf civilization.",
        smurf_scale_note="A thimble of Smurf Blue is a trade commodity worth a week's labor.",
    ),

    Technology(
        name="herbal_pharmacology",
        display_name="Herbal Pharmacology",
        category="subsistence",
        description="Systematic knowledge of medicinal forest plants and fungal compounds.",
        unlock_year=-1_000,
        prerequisites=["mushroom_cultivation", "writing_system"],
        effects={"mortality": 0.80, "disease_resistance": 1.4},
        flavor="Brainy Smurf's lineage has kept these formulae for 800 years.",
        smurf_scale_note="Doses measured in micrograms -- Smurf pharmacology is hyperspecific.",
    ),

    # ---- SHELTER -----------------------------------------------------------
    Technology(
        name="bark_shelters",
        display_name="Bark and Leaf Shelters",
        category="shelter",
        description="Temporary shelters constructed from fallen bark, large leaves, and moss.",
        unlock_year=-500_000,
        prerequisites=["foraging"],
        effects={"mortality": 0.95, "weather_protection": 1.0},
        flavor="The first roof over a Smurf head.",
        smurf_scale_note="A single oak leaf can roof a Smurf dwelling.",
    ),

    Technology(
        name="hollow_log_dwelling",
        display_name="Hollow Log Dwelling",
        category="shelter",
        description="Occupation and modification of existing hollow logs as permanent homes.",
        unlock_year=-200_000,
        prerequisites=["bark_shelters"],
        effects={"mortality": 0.92, "predation_protection": 1.3},
        flavor="Safe, warm, and already built. The first real estate.",
        smurf_scale_note="A 30cm log diameter is palatial by Smurf standards.",
    ),

    Technology(
        name="mushroom_architecture",
        display_name="Mushroom-Cap Architecture",
        category="shelter",
        description=(
            "Construction of dwellings using cultivated giant mushroom caps as roofs, "
            "with woven grass walls and acorn-cap foundations. The iconic Smurf house form."
        ),
        unlock_year=-1_500,
        prerequisites=["hollow_log_dwelling", "mushroom_cultivation"],
        effects={"mortality": 0.92, "village_capacity": 2.0, "social_cohesion": 1.3},
        flavor=(
            "Round, white-spotted, warm in winter and cool in summer -- the mushroom house "
            "is the greatest architectural achievement in Smurf history."
        ),
        smurf_scale_note=(
            "Amanita caps can be grown to 15cm diameter -- nearly twice a Smurf's height. "
            "Villages of 100 houses require a dedicated agricultural mushroom grove."
        ),
    ),

    Technology(
        name="underground_networks",
        display_name="Underground Tunnel Networks",
        category="shelter",
        description="Interconnected tunnel systems beneath villages for emergency evacuation.",
        unlock_year=-2_500,
        prerequisites=["mushroom_architecture"],
        effects={"wizard_survival": 1.8, "predation_protection": 1.6},
        flavor="When Gargamel arrives, the village vanishes underground in 30 seconds.",
        smurf_scale_note="Smurf tunnels are ~10cm diameter -- impassable to most predators.",
    ),

    # ---- CRAFT / TOOLS -----------------------------------------------------
    Technology(
        name="found_object_tools",
        display_name="Found-Object Tools",
        category="craft",
        description="Use of naturally occurring objects as tools: thorns, shells, sharp stones.",
        unlock_year=-800_000,
        prerequisites=["foraging"],
        effects={"food_processing": 1.2},
        flavor="The thorn is the first knife.",
        smurf_scale_note="A flint shard the size of a pinhead is an effective Smurf blade.",
    ),

    Technology(
        name="knapping",
        display_name="Micro-Knapping",
        category="craft",
        description="Deliberate shaping of tiny flint and obsidian tools.",
        unlock_year=-300_000,
        prerequisites=["found_object_tools"],
        effects={"food_processing": 1.4, "combat": 1.2},
        flavor="The smallest hand axes in the archaeological record.",
        smurf_scale_note=(
            "Smurf hand axes are 8mm long -- only discoverable via electron microscopy. "
            "Archaeologists keep mistaking them for natural flint flakes."
        ),
    ),

    Technology(
        name="fiber_weaving",
        display_name="Fiber Weaving",
        category="craft",
        description="Weaving of plant fibers into clothing, baskets, and structural elements.",
        unlock_year=-100_000,
        prerequisites=["found_object_tools"],
        effects={"mortality": 0.94, "trade_value": 1.1},
        flavor="Spider silk is the Smurf equivalent of linen.",
        smurf_scale_note="A Smurf hat requires 200 strands of grass fiber, woven in a day.",
    ),

    Technology(
        name="cartography",
        display_name="Bark-Chart Cartography",
        category="craft",
        description="Production of detailed maps on bark medium using berry-juice ink.",
        unlock_year=-6_000,
        prerequisites=["fiber_weaving", "food_caching"],
        effects={"trade_network": 1.5, "resource_efficiency": 1.2},
        flavor="The Smurf Map of 4,000 BCE covers 2 km at 1:1,000 scale.",
        smurf_scale_note="Maps are drawn at 1 centimeter per meter -- Smurf scale is literal.",
    ),

    Technology(
        name="bone_instruments",
        display_name="Bone & Thorn Musical Instruments",
        category="craft",
        description="Flutes from hollow insect legs; drums from acorn caps; harps from spider silk.",
        unlock_year=-50_000,
        prerequisites=["found_object_tools"],
        effects={"social_cohesion": 1.3, "cultural_richness": 1.5},
        flavor="Harmony Smurf's earliest ancestor played a beetle-leg flute.",
        smurf_scale_note="A cricket leg makes a perfect Smurf flute at the correct scale.",
    ),

    Technology(
        name="alchemy_basics",
        display_name="Basic Alchemy",
        category="craft",
        description=(
            "Systematic experimentation with plant and mineral compounds. "
            "The precursor to both pharmacology and formal magic."
        ),
        unlock_year=-5_000,
        prerequisites=["fermentation", "fire_control"],
        effects={"magical_aptitude": 1.2, "material_science": 1.3},
        flavor="The same impulse that creates medicine creates magic.",
        smurf_scale_note="Smurf alchemical equipment: acorn-cap crucibles, dewdrop lenses.",
    ),

    # ---- MAGIC -------------------------------------------------------------
    Technology(
        name="ritual_magic",
        display_name="Ritual Magic",
        category="magic",
        description="Formalized magical practice through ceremony, chant, and symbolic objects.",
        unlock_year=-30_000,
        prerequisites=["bone_instruments", "symbolic_language"],
        effects={"social_cohesion": 1.4, "elder_authority": 1.3},
        flavor="Before science, there was ceremony.",
        smurf_scale_note="Smurf rituals use moth-wing pigments and firefly light.",
    ),

    Technology(
        name="concealment_magic",
        display_name="Concealment Magic",
        category="magic",
        description=(
            "Active magical camouflage: bending light, muffling sound, and confusing "
            "human perception around village perimeters."
        ),
        unlock_year=-3_000,
        prerequisites=["ritual_magic", "alchemy_basics"],
        effects={"wizard_survival": 2.0, "predation_protection": 1.4},
        flavor="Gargamel has been 50 meters from the village 400 times and never noticed.",
        smurf_scale_note=(
            "Concealment fields powered by Papa Smurf's cauldron require a monthly "
            "Smurfberry-essence recharge."
        ),
    ),

    Technology(
        name="transmutation_magic",
        display_name="Transmutation Magic",
        category="magic",
        description="Magical alteration of material properties: hardening fibers, purifying water.",
        unlock_year=-2_000,
        prerequisites=["concealment_magic", "alchemy_basics"],
        effects={"material_science": 2.0, "food_quality": 1.3},
        flavor="Papa Smurf can turn a mushroom into iron -- briefly.",
        smurf_scale_note="Transmuted materials last 24-72 hours; permanent transmutation is rare.",
    ),

    Technology(
        name="healing_magic",
        display_name="Healing Magic",
        category="magic",
        description="Magical acceleration of wound healing, infection clearing, and pain relief.",
        unlock_year=-1_500,
        prerequisites=["transmutation_magic", "herbal_pharmacology"],
        effects={"mortality": 0.70, "injury_survival": 1.8},
        flavor="The village healer is the second most important Smurf after Papa.",
        smurf_scale_note="A healing potion the size of a raindrop can knit a broken Smurf bone.",
    ),

    Technology(
        name="long_range_magical_communication",
        display_name="Magical Communication Network",
        category="magic",
        description=(
            "Crystal-and-mushroom relay network allowing near-instantaneous magical "
            "messaging between distant Smurf villages."
        ),
        unlock_year=-500,
        prerequisites=["transmutation_magic", "cartography"],
        effects={"coordination": 2.0, "trade_network": 1.5, "wizard_survival": 1.4},
        flavor="The Smurf internet predates the human internet by 2,500 years.",
        smurf_scale_note="Relay crystals are embedded in hollow tree trunks every 5 km.",
    ),

    Technology(
        name="magical_computation",
        display_name="Magical Computation",
        category="magic",
        description=(
            "Use of enchanted abacus-style devices for complex calculation, "
            "pattern matching, and knowledge retrieval."
        ),
        unlock_year=1800,
        prerequisites=["long_range_magical_communication", "writing_system"],
        effects={"knowledge_production": 2.5, "resource_efficiency": 1.4},
        flavor="Brainy Smurf built the first magical computation device in 1823.",
        smurf_scale_note="Runs on ambient magical field; powered by proximity to old-growth trees.",
    ),

    # ---- SOCIAL / KNOWLEDGE ------------------------------------------------
    Technology(
        name="symbolic_language",
        display_name="Symbolic Language",
        category="social",
        description=(
            "Full displacement language with abstract reference, recursion, and "
            "the remarkable smurf-substitution property (any noun can be replaced "
            "by 'smurf' in context)."
        ),
        unlock_year=-45_000,
        prerequisites=["bone_instruments"],
        effects={"knowledge_transfer": 2.0, "social_cohesion": 1.6, "coordination": 1.8},
        flavor="The word 'smurf' contains multitudes.",
        smurf_scale_note=(
            "Proto-Smurf had 34 distinct phonemes; modern Smurf has 28 plus the "
            "universal smurf-morpheme."
        ),
    ),

    Technology(
        name="stork_mutualism",
        display_name="Stork Mutualism",
        category="social",
        description="Formalized cooperative relationship with Ciconia smurfica for egg transport.",
        unlock_year=-300_000,
        prerequisites=["food_caching"],
        effects={"birth_rate": 1.3, "infant_mortality": 0.6},
        flavor="Every Smurf alive owes their existence to a stork.",
        smurf_scale_note="Storks are trained to deliver to within 30cm of the receiving nest.",
    ),

    Technology(
        name="communal_hearth",
        display_name="Communal Hearth",
        category="social",
        description="The shared fire as social nucleus -- where stories, decisions, and meals converge.",
        unlock_year=-60_000,
        prerequisites=["fire_control"],
        effects={"social_cohesion": 1.5, "knowledge_transfer": 1.3},
        flavor="Every village has a hearth. The hearth makes the village.",
        smurf_scale_note="A Smurf communal fire is the size of a birthday candle flame.",
    ),

    Technology(
        name="role_specialization",
        display_name="Formal Role Specialization",
        category="social",
        description=(
            "Codified division of labor where each Smurf is formally recognized "
            "by a defining role (Farmer, Baker, Painter, Brainy, etc.)."
        ),
        unlock_year=-30_000,
        prerequisites=["symbolic_language", "communal_hearth"],
        effects={"productivity": 1.8, "expertise_depth": 2.5, "coordination": 1.4},
        flavor="When everyone has a role, everything gets done -- eventually.",
        smurf_scale_note=(
            "Role names become part of identity: 'Smurfy' the Baker is just 'Baker Smurf' "
            "to everyone, including himself."
        ),
    ),

    Technology(
        name="gerontocracy",
        display_name="Elder Governance (Papa Smurf Institution)",
        category="social",
        description=(
            "Formal recognition of the oldest surviving Smurf as supreme community "
            "leader, distinguished by the red hat of office."
        ),
        unlock_year=-20_000,
        prerequisites=["role_specialization", "symbolic_language"],
        effects={"decision_quality": 2.0, "conflict_resolution": 1.8, "knowledge_retention": 2.5},
        flavor="500 years of experience fits into one very small red hat.",
        smurf_scale_note=(
            "The red hat is dyed with a pigment only available from a specific lichen "
            "that grows only above 200m elevation -- a deliberate scarcity signal."
        ),
    ),

    Technology(
        name="inter_village_trade",
        display_name="Inter-Village Trade Networks",
        category="social",
        description="Formal exchange of specialty goods between geographically distinct villages.",
        unlock_year=-6_000,
        prerequisites=["cartography", "fermentation"],
        effects={"genetic_diversity": 1.3, "resource_access": 1.5, "population_cap": 1.2},
        flavor="The Smurf Silk Road: berry wine for mushroom spores, 400 km each way.",
        smurf_scale_note="Trade convoys use trained ants and beetles as pack animals.",
    ),

    Technology(
        name="sedentary_village",
        display_name="Permanent Sedentary Settlement",
        category="social",
        description="Year-round occupation of a fixed location with permanent infrastructure.",
        unlock_year=-9_000,
        prerequisites=["mushroom_cultivation", "hollow_log_dwelling"],
        effects={"population_cap": 2.0, "knowledge_accumulation": 1.8, "mortality": 0.90},
        flavor="Staying put turns out to be extremely productive.",
        smurf_scale_note="Smurf villages are invisible from above: fully canopied by old-growth.",
    ),

    Technology(
        name="ritual_economy",
        display_name="Ritual Economy",
        category="social",
        description="Ceremonially structured exchange of prestige goods (Smurf Blue wine, rare mushrooms).",
        unlock_year=-4_500,
        prerequisites=["fermentation", "inter_village_trade"],
        effects={"social_cohesion": 1.4, "elder_authority": 1.3},
        flavor="Status in Smurf society is measured in rare mushrooms gifted, not kept.",
        smurf_scale_note="Gift-giving at the annual Smurf Festival redistributes surpluses.",
    ),

    Technology(
        name="village_fortification",
        display_name="Village Fortification",
        category="social",
        description="Active magical and physical defensive measures against wizard threats.",
        unlock_year=-3_000,
        prerequisites=["underground_networks", "ritual_magic"],
        effects={"wizard_survival": 2.5, "predation_protection": 1.5},
        flavor="The village that cannot be found cannot be destroyed.",
        smurf_scale_note="Fortification includes thorn-hedge mazes, concealment wards, and alarm acorns.",
    ),

    Technology(
        name="writing_system",
        display_name="Smurfic Writing System",
        category="knowledge",
        description="A 34-glyph syllabary written on bark strips and mushroom-paper.",
        unlock_year=-500,
        prerequisites=["symbolic_language", "cartography"],
        effects={"knowledge_retention": 3.0, "cultural_richness": 2.0, "coordination": 1.5},
        flavor="The Grand Smurf Encyclopedia: 40,000 pages on mushroom-paper.",
        smurf_scale_note="Smurf script is 0.5mm tall. Human archaeologists cannot read it unaided.",
    ),

    Technology(
        name="scholarly_tradition",
        display_name="Scholarly Tradition",
        category="knowledge",
        description="Formal transmission of accumulated knowledge across generations via dedicated scholar-Smurfs.",
        unlock_year=-500,
        prerequisites=["writing_system", "gerontocracy"],
        effects={"knowledge_production": 2.5, "technological_rate": 1.5},
        flavor="Brainy Smurf is the latest in an unbroken line of annoying scholars.",
        smurf_scale_note=(
            "Scholar-Smurfs begin apprenticing at age 10 and may specialize for 400+ years."
        ),
    ),

    Technology(
        name="urban_village",
        display_name="Urban Village Structure",
        category="social",
        description="Planned village layout with distinct districts: residential, agricultural, magical.",
        unlock_year=-1_500,
        prerequisites=["sedentary_village", "mushroom_architecture", "gerontocracy"],
        effects={"productivity": 1.5, "population_cap": 1.4, "social_cohesion": 1.3},
        flavor="Papa Smurf approved the village plan. He's been refining it for 200 years.",
        smurf_scale_note="A full urban village spans roughly 15 meters -- from above, invisible.",
    ),

    Technology(
        name="human_awareness_protocols",
        display_name="Human Awareness Protocols",
        category="social",
        description=(
            "Formal procedures for managing human knowledge of Smurf existence: "
            "selective disclosure, child-contact only, maintaining mystique."
        ),
        unlock_year=1981,
        prerequisites=["long_range_magical_communication", "scholarly_tradition"],
        effects={"wizard_survival": 1.3, "human_threat": 0.7},
        flavor="Some humans know Smurfs are real. This is, mostly, fine.",
        smurf_scale_note="Smurfs have had a dedicated Human Relations Council since 1981.",
    ),

    Technology(
        name="female_integration_protocols",
        display_name="Female Integration Protocols",
        category="social",
        description=(
            "Social and biological protocols for managing the unprecedented presence "
            "of a fertile female in an all-male village."
        ),
        unlock_year=1966,
        prerequisites=["gerontocracy", "healing_magic"],
        effects={"social_cohesion": 0.8, "reproductive_anxiety": 0.5},  # initially disruptive
        flavor="It took Papa Smurf three years to write the handbook.",
        smurf_scale_note="The handbook is 12 pages. It has been revised 47 times.",
    ),
]


# ---------------------------------------------------------------------------
# Tech tree utilities
# ---------------------------------------------------------------------------

def tech_by_name(name: str) -> Optional[Technology]:
    """Look up a technology by name."""
    for t in TECHNOLOGIES:
        if t.name == name:
            return t
    return None


def techs_unlocked_by(year: int) -> List[Technology]:
    """Return all technologies with unlock_year <= given year."""
    return sorted(
        [t for t in TECHNOLOGIES if t.unlock_year <= year],
        key=lambda t: t.unlock_year,
    )


def tech_names_unlocked_by(year: int) -> List[str]:
    return [t.name for t in techs_unlocked_by(year)]


def techs_available_after(prereqs: Set[str]) -> List[Technology]:
    """Return technologies whose prerequisites are all in prereqs."""
    return [
        t for t in TECHNOLOGIES
        if all(p in prereqs for p in t.prerequisites)
        and t.name not in prereqs
    ]


def tech_tree_summary(year: int) -> Dict:
    """Summary dict of tech state at a given year."""
    unlocked = techs_unlocked_by(year)
    by_category: Dict[str, List[str]] = {}
    for t in unlocked:
        by_category.setdefault(t.category, []).append(t.display_name)
    return {
        "year": year,
        "total_unlocked": len(unlocked),
        "by_category": by_category,
        "recently_unlocked": [
            t.display_name for t in unlocked
            if abs(t.unlock_year - year) < 2000
        ],
    }


from typing import Optional, Dict
