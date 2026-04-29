"""
social.py -- Smurf Social Organization Evolution

Models the evolution of Smurf social structures from nomadic bands
through the mature Papa Smurf gerontocracy, including:
  - Village structure and spatial organization
  - Role specialization and the emergence of named archetypes
  - Governance: from consensus to elder-rule
  - Inter-village relations and diplomacy
  - The unique challenges of a near-monosex species
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class SocialRole:
    """A named social role within Smurf society."""
    name: str
    display_name: str
    emergence_year: int
    description: str
    frequency: float           # fraction of village population with this role
    prerequisites: List[str]   # social tech prerequisites
    prestige: int              # 1-10 social standing
    notes: str


@dataclass
class GovernanceStage:
    """A stage of Smurf political organization."""
    name: str
    start_year: int
    end_year: int
    description: str
    decision_mechanism: str
    leader_selection: str
    conflict_resolution: str
    stability: float           # 0-1
    characteristics: List[str]


@dataclass
class VillageTemplate:
    """A template for Smurf village spatial organization at a given era."""
    era_name: str
    start_year: int
    end_year: int
    typical_population: int
    description: str
    physical_layout: str
    key_structures: List[str]
    defense_features: List[str]
    notable_spaces: List[str]


# ---------------------------------------------------------------------------
# Social roles
# ---------------------------------------------------------------------------

SOCIAL_ROLES: List[SocialRole] = [

    SocialRole(
        name="forager",
        display_name="Forager Smurf",
        emergence_year=-1_500_000,
        description="Primary food acquisition via wild gathering.",
        frequency=0.60,
        prerequisites=[],
        prestige=4,
        notes="In early bands, all Smurfs forage. Specialization reduces this fraction.",
    ),

    SocialRole(
        name="elder",
        display_name="Elder Smurf / Papa Smurf",
        emergence_year=-20_000,
        description=(
            "The oldest surviving member of the community. Serves as final arbiter "
            "of disputes, keeper of accumulated knowledge, and primary practitioner "
            "of advanced magic. Identified by the red hat of office."
        ),
        frequency=0.01,  # always exactly one per village
        prerequisites=["gerontocracy"],
        prestige=10,
        notes=(
            "The Papa Smurf institution is strictly gerontocratic: whoever is oldest "
            "holds the position. No elections. No nominations. No exceptions. "
            "Succession is automatic upon the elder's death -- the next oldest "
            "inherits the red hat immediately."
        ),
    ),

    SocialRole(
        name="healer",
        display_name="Healer / Witch Doctor Smurf",
        emergence_year=-50_000,
        description=(
            "Specialist in herbal medicine, wound treatment, and healing magic. "
            "The second most critical role in the village after Papa Smurf."
        ),
        frequency=0.03,
        prerequisites=["ritual_magic"],
        prestige=9,
        notes="Healer Smurfs may work exclusively in their craft for 300+ years.",
    ),

    SocialRole(
        name="farmer",
        display_name="Farmer Smurf",
        emergence_year=-9_000,
        description=(
            "Specialist in mushroom cultivation, Smurfberry orcharding, and "
            "soil management. Feeds the village with industrial efficiency."
        ),
        frequency=0.12,
        prerequisites=["mushroom_cultivation"],
        prestige=7,
        notes="Farmer Smurf is perpetually grumpy about weather but feeds everyone.",
    ),

    SocialRole(
        name="builder",
        display_name="Builder / Handy Smurf",
        emergence_year=-10_000,
        description=(
            "Construction and maintenance of mushroom-cap dwellings, tunnel networks, "
            "and village infrastructure. Master of Smurf-scale joinery and materials."
        ),
        frequency=0.08,
        prerequisites=["sedentary_village"],
        prestige=7,
        notes="A single Builder Smurf can construct a mushroom-house in three days.",
    ),

    SocialRole(
        name="scholar",
        display_name="Scholar / Brainy Smurf",
        emergence_year=-500,
        description=(
            "Keeper of written records, researcher, and the village's primary intellectual. "
            "Often unpopular for endless lecturing but invaluable for accumulated knowledge."
        ),
        frequency=0.02,
        prerequisites=["writing_system", "scholarly_tradition"],
        prestige=6,
        notes=(
            "Brainy Smurf archetypes have been removed from villages by force "
            "approximately 400 times in recorded history, always reinstated within a week."
        ),
    ),

    SocialRole(
        name="musician",
        display_name="Musician / Harmony Smurf",
        emergence_year=-50_000,
        description=(
            "Specialist in musical composition and performance. Maintains communal "
            "morale and presides over celebrations. Instruments range from beetle-leg "
            "flutes to elaborate spider-silk harps."
        ),
        frequency=0.05,
        prerequisites=["bone_instruments"],
        prestige=7,
        notes="Music is the oldest art form in Smurf society, predating language complexity.",
    ),

    SocialRole(
        name="chef",
        display_name="Chef / Baker Smurf",
        emergence_year=-8_000,
        description=(
            "Specialist in food preparation, preservation, and innovation. "
            "Smurfberry cuisine has 3,000 years of continuous development."
        ),
        frequency=0.06,
        prerequisites=["fire_control", "mushroom_cultivation"],
        prestige=8,
        notes="The annual Smurf Cook-Off is the most attended event in village life.",
    ),

    SocialRole(
        name="defender",
        display_name="Defender / Hefty Smurf",
        emergence_year=-3_000,
        description=(
            "Physical security specialist. Patrols village perimeter, maintains "
            "defensive infrastructure, and serves as first response to wizard threats."
        ),
        frequency=0.07,
        prerequisites=["village_fortification"],
        prestige=8,
        notes=(
            "Defender Smurfs are statistically the largest Smurfs in the village -- "
            "selection for physical robustness within the miniature frame."
        ),
    ),

    SocialRole(
        name="alchemist",
        display_name="Alchemist / Magic Smurf",
        emergence_year=-3_000,
        description=(
            "Advanced magical practitioner. Works under Papa Smurf's supervision "
            "on concealment wards, healing potions, and magical infrastructure. "
            "Only ~1% of Smurfs have sufficient magical aptitude for this role."
        ),
        frequency=0.01,
        prerequisites=["alchemy_basics", "ritual_magic"],
        prestige=9,
        notes="Alchemists spend 90% of their centuries-long careers on maintenance tasks.",
    ),

    SocialRole(
        name="artisan",
        display_name="Artisan / Painter / Poet Smurf",
        emergence_year=-30_000,
        description=(
            "Creative specialists whose output enriches village culture. "
            "Painters, sculptors, poets, and storytellers. Not always respected "
            "in lean times but essential to Smurf psychological health."
        ),
        frequency=0.08,
        prerequisites=["symbolic_language"],
        prestige=6,
        notes="Poet Smurf has written 14,000 haiku. None are considered good by anyone except Poet Smurf.",
    ),

    SocialRole(
        name="scout",
        display_name="Scout / Tracker Smurf",
        emergence_year=-200_000,
        description=(
            "Long-range reconnaissance specialist. Monitors wizard activity, "
            "discovers new foraging grounds, and maintains inter-village routes."
        ),
        frequency=0.05,
        prerequisites=["cartography"],
        prestige=7,
        notes="Scouts operate up to 500m from the village -- vast distances at Smurf scale.",
    ),

    SocialRole(
        name="diplomat",
        display_name="Diplomat / Ambassador Smurf",
        emergence_year=-6_000,
        description=(
            "Manages inter-village relations, trade negotiations, and the "
            "increasingly complex protocols around human awareness."
        ),
        frequency=0.02,
        prerequisites=["inter_village_trade", "symbolic_language"],
        prestige=8,
        notes="Inter-village Smurf diplomacy has prevented only 3 wars in 6,000 years.",
    ),

    SocialRole(
        name="smurfette",
        display_name="Smurfette (unique)",
        emergence_year=1966,
        description=(
            "The sole naturally-integrated female Smurf. A unique and unprecedented "
            "social role with no formal parallel in 20,000 years of governance tradition. "
            "Papa Smurf wrote the integration handbook personally."
        ),
        frequency=0.01,  # one per village maximum
        prerequisites=["female_integration_protocols"],
        prestige=8,
        notes=(
            "Smurfette's role is officially 'undefined' in the Grand Smurf Encyclopedia, "
            "which has caused Brainy Smurf considerable distress."
        ),
    ),
]


# ---------------------------------------------------------------------------
# Governance stages
# ---------------------------------------------------------------------------

GOVERNANCE_STAGES: List[GovernanceStage] = [

    GovernanceStage(
        name="Fission-Fusion Bands",
        start_year=-1_500_000,
        end_year=-200_000,
        description=(
            "Small bands of 8-15 Smurfs form and dissolve based on seasonal "
            "resources. No formal leadership; decisions made by rough consensus "
            "with strong deference to physically dominant or more experienced members."
        ),
        decision_mechanism="Ad hoc consensus",
        leader_selection="Informal dominance (experience and size)",
        conflict_resolution="Fission: disagreeing parties simply separate",
        stability=0.3,
        characteristics=[
            "No permanent hierarchy",
            "Fluid membership",
            "Individual autonomy high",
            "Knowledge held in individuals, easily lost",
        ],
    ),

    GovernanceStage(
        name="Extended Family Councils",
        start_year=-200_000,
        end_year=-20_000,
        description=(
            "As bands grow and become more sedentary, experienced elders accumulate "
            "disproportionate social influence. Councils of respected older Smurfs "
            "make major decisions by deliberation. The oldest voice carries the most weight."
        ),
        decision_mechanism="Elder council deliberation",
        leader_selection="Age + accumulated social capital",
        conflict_resolution="Elder mediation; appeal to precedent",
        stability=0.55,
        characteristics=[
            "Emerging age-hierarchy",
            "Oral tradition for knowledge storage",
            "Collective memory in council",
            "Band size grows to 20-40",
        ],
    ),

    GovernanceStage(
        name="Proto-Papa Smurf Chieftaincy",
        start_year=-20_000,
        end_year=-5_000,
        description=(
            "The oldest Smurf is formally recognized as supreme authority. The "
            "red-hat tradition emerges. Communities are large enough that informal "
            "dominance no longer works -- formal title and ceremony are needed. "
            "The Papa Smurf institution is born."
        ),
        decision_mechanism="Papa Smurf decree with elder council advisory",
        leader_selection="Strictly oldest surviving individual",
        conflict_resolution="Papa Smurf ruling; binding arbitration",
        stability=0.70,
        characteristics=[
            "Red hat as authority symbol",
            "Knowledge concentrated in Papa Smurf",
            "Other elders serve as advisors",
            "Succession automatic on Papa's death",
            "Village size: 30-80",
        ],
    ),

    GovernanceStage(
        name="Mature Gerontocracy",
        start_year=-5_000,
        end_year=-500,
        description=(
            "The Papa Smurf institution is fully formalized with written protocols, "
            "investiture ceremonies, and defined scope of authority. Papa Smurf "
            "rules on magic, defense, and inter-village affairs. Role-specialized "
            "councils handle day-to-day governance. A stable, effective, and "
            "surprisingly robust system emerges."
        ),
        decision_mechanism="Papa Smurf supreme with specialized role councils",
        leader_selection="Strictly oldest surviving individual; red-hat investiture",
        conflict_resolution=(
            "Tiered: role disputes to role council, escalation to Papa Smurf, "
            "inter-village disputes to Grand Elder Council"
        ),
        stability=0.85,
        characteristics=[
            "Written laws and protocols",
            "Role councils for specialized governance",
            "Inter-village Grand Council on annual basis",
            "Formal magical office under Papa Smurf",
            "Village size: 80-120",
        ],
    ),

    GovernanceStage(
        name="Classical Theocratic Gerontocracy",
        start_year=-500,
        end_year=2026,
        description=(
            "The current system: Papa Smurf as philosopher-king-magician. Five "
            "centuries of refinement have produced an extremely stable governance "
            "model well-adapted to Smurf biology. The average Papa Smurf reigns "
            "for 150-200 years, accumulating unparalleled institutional knowledge. "
            "The system handles even unprecedented events like the Smurfette emergence "
            "via adaptation rather than collapse."
        ),
        decision_mechanism=(
            "Papa Smurf decree; role specialization councils; magical Grand Council; "
            "annual Festival consensus for non-urgent matters"
        ),
        leader_selection=(
            "Strictly oldest surviving individual. Red-hat investiture ceremony. "
            "No appeal process. The system has never been successfully challenged."
        ),
        conflict_resolution=(
            "Comprehensive dispute resolution: role councils, Papa Smurf appeals, "
            "inter-village arbitration, magical binding agreements"
        ),
        stability=0.92,
        characteristics=[
            "Papa Smurf as supreme magical and temporal authority",
            "14 formal role councils",
            "Smurfic legal code (written since -500 BCE)",
            "Inter-village Grand Smurf Council every 10 years",
            "Stork messaging for inter-village communication",
            "Village size: 90-110 (stable equilibrium)",
            "Female Integration Protocols (post-1966)",
            "Human Awareness Protocols (post-1981)",
        ],
    ),
]


# ---------------------------------------------------------------------------
# Village templates
# ---------------------------------------------------------------------------

VILLAGE_TEMPLATES: List[VillageTemplate] = [

    VillageTemplate(
        era_name="Nomadic Camp",
        start_year=-1_500_000,
        end_year=-300_000,
        typical_population=12,
        description="Temporary camp: a cluster of leaf-shelters around a cold-ash fire pit.",
        physical_layout="Linear along a water source; moves seasonally",
        key_structures=["leaf shelters", "food cache pit", "fire pit"],
        defense_features=["proximity to dense thicket", "low profile"],
        notable_spaces=["communal eating area"],
    ),

    VillageTemplate(
        era_name="Semi-Permanent Camp",
        start_year=-300_000,
        end_year=-10_000,
        typical_population=35,
        description=(
            "Repeated use of the same site across seasons; hollow log dwellings; "
            "stork nest platform; communal hearth."
        ),
        physical_layout="Radial around central hearth",
        key_structures=[
            "hollow log dwellings",
            "communal hearth",
            "stork nesting platform",
            "underground food cache",
        ],
        defense_features=["thorn hedge perimeter", "escape tunnels (shallow)"],
        notable_spaces=["hearth circle", "berry garden"],
    ),

    VillageTemplate(
        era_name="Agricultural Village",
        start_year=-10_000,
        end_year=-3_000,
        typical_population=70,
        description=(
            "First permanent villages with mushroom-house clusters, dedicated "
            "cultivation zones, and proper underground networks."
        ),
        physical_layout="Radial with Papa Smurf's house at center; cultivation zone at perimeter",
        key_structures=[
            "mushroom-cap houses (15-20)",
            "Papa Smurf's larger central mushroom-house",
            "communal hall (giant flat mushroom cap)",
            "mushroom cultivation cave",
            "Smurfberry orchard",
            "stork landing zone",
            "underground tunnel network",
        ],
        defense_features=[
            "thorn maze perimeter",
            "concealment bushes",
            "tunnel escape network",
            "perimeter alarm (hollow reed wind triggers)",
        ],
        notable_spaces=[
            "village square",
            "orchard",
            "Papa Smurf's laboratory (rudimentary)",
        ],
    ),

    VillageTemplate(
        era_name="Fortified Village (Wizard Age)",
        start_year=-3_000,
        end_year=-500,
        typical_population=90,
        description=(
            "Heavily fortified against wizard threats: concealment wards, deep "
            "tunnel networks, magical alarms. The village is essentially invisible "
            "to human senses from more than 10 meters."
        ),
        physical_layout=(
            "Irregular to avoid geometric detection; Papa Smurf's tower-mushroom at center; "
            "defensive ring of cultivated camouflage plants at outer edge"
        ),
        key_structures=[
            "mushroom-cap houses (25-35)",
            "Papa Smurf's laboratory tower (tallest structure: 25cm)",
            "communal hall and festival ground",
            "mushroom cultivation complex",
            "Smurfberry distillery",
            "deep tunnel network (3 levels)",
            "magical relay crystal node",
            "stork way-station",
            "armory (tiny but functional)",
        ],
        defense_features=[
            "active concealment ward (Papa Smurf maintained)",
            "3-level underground tunnel system",
            "magical perimeter alarms",
            "thorn labyrinth outer ring",
            "scout observation posts (3)",
            "emergency scatter protocol",
        ],
        notable_spaces=[
            "central village square with fountain",
            "Papa Smurf's potion laboratory",
            "communal kitchen",
            "library (pre-writing: oral archive room)",
            "music pavilion",
        ],
    ),

    VillageTemplate(
        era_name="Classical Smurf Village",
        start_year=-500,
        end_year=2026,
        typical_population=100,
        description=(
            "The mature Smurf village as depicted in the canonical records: "
            "~100 Smurfs, 90+ mushroom-cap houses in a clearing, Papa Smurf's "
            "distinctive red-top mushroom house at center, full magical infrastructure, "
            "concealment wards active, all defensive and governance systems mature."
        ),
        physical_layout=(
            "Organic radial: Papa Smurf's house at center, surrounded by "
            "mushroom-cap houses in irregular clusters, cultivation zones at "
            "south edge, stork platform at north, tunnel entrances concealed "
            "throughout"
        ),
        key_structures=[
            "~90 standard mushroom-cap houses",
            "Papa Smurf's red-mushroom house + laboratory",
            "Grand Communal Hall (festival space)",
            "Library and scroll archive",
            "Mushroom cultivation complex (underground)",
            "Smurfberry orchard and distillery",
            "Healer's workshop",
            "Brainy Smurf's study",
            "Harmony Smurf's music pavilion",
            "Village bakery",
            "Handy Smurf's workshop",
            "Magic relay crystal tower",
            "Stork way-station",
            "Deep tunnel network (5 levels, 200m radius)",
        ],
        defense_features=[
            "Full-spectrum concealment ward",
            "5-level tunnel evacuation system",
            "12 magical perimeter alarm nodes",
            "Scout post network (5 stations)",
            "Hefty Smurf's defender patrol schedule",
            "Emergency scatter protocol (30-second full village evacuation)",
            "Anti-Gargamel countermeasure suite (specific to current threat)",
        ],
        notable_spaces=[
            "Central village square with Smurfberry fountain",
            "Papa Smurf's potion laboratory (most advanced magical space in village)",
            "Festival ground (annual Great Smurf Day celebration)",
            "The Grand Library (15,000 scrolls on mushroom-paper)",
            "Communal kitchen (Baker Smurf's domain)",
            "Smurfette's garden (post-1966)",
        ],
    ),
]


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def governance_at_year(year: int) -> Optional[GovernanceStage]:
    for stage in GOVERNANCE_STAGES:
        if stage.start_year <= year <= stage.end_year:
            return stage
    return None


def village_template_at_year(year: int) -> Optional[VillageTemplate]:
    for vt in VILLAGE_TEMPLATES:
        if vt.start_year <= year <= vt.end_year:
            return vt
    return None


def active_roles_at_year(year: int, unlocked_techs: List[str]) -> List[SocialRole]:
    """Return all roles whose prerequisites are satisfied at the given year."""
    roles = []
    for role in SOCIAL_ROLES:
        if role.emergence_year <= year:
            if all(p in unlocked_techs for p in role.prerequisites):
                roles.append(role)
    return roles


def social_snapshot(year: int, unlocked_techs: List[str]) -> Dict:
    """Full social organization snapshot at a given year."""
    gov = governance_at_year(year)
    village = village_template_at_year(year)
    roles = active_roles_at_year(year, unlocked_techs)

    return {
        "year": year,
        "governance": {
            "name": gov.name if gov else "Unknown",
            "mechanism": gov.decision_mechanism if gov else "N/A",
            "stability": gov.stability if gov else 0,
            "characteristics": gov.characteristics if gov else [],
        },
        "village": {
            "template": village.era_name if village else "N/A",
            "typical_population": village.typical_population if village else 0,
            "key_structures": village.key_structures if village else [],
            "defense_features": village.defense_features if village else [],
        },
        "active_roles": [
            {"name": r.display_name, "frequency": r.frequency, "prestige": r.prestige}
            for r in sorted(roles, key=lambda x: -x.prestige)
        ],
        "role_count": len(roles),
    }


from typing import Dict, List, Optional
