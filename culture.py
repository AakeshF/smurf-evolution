"""
culture.py -- Smurf Cultural Evolution

Models the development of Smurf culture across deep time:
  - Language evolution (Proto-Smurf through Modern Smurf)
  - Religion and philosophy (animism -> ancestor worship -> magical theism)
  - Art traditions (cave painting -> music -> literature)
  - Inter-species relations (humans, forest creatures, wizards)
  - Internal conflict patterns and resolution mechanisms
  - Warfare and its absence
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class CulturalDevelopment:
    """A discrete cultural achievement or shift."""
    name: str
    category: str     # 'language'|'religion'|'art'|'conflict'|'diplomacy'|'philosophy'
    year: int
    description: str
    significance: int  # 1-10
    prerequisites: List[str] = field(default_factory=list)


@dataclass
class ConflictRecord:
    """A documented conflict or tension in Smurf history."""
    name: str
    year: int
    duration_years: int
    conflict_type: str   # 'internal'|'external_human'|'external_wizard'|'external_creature'
    description: str
    resolution: str
    population_impact: float  # fractional population change
    cultural_legacy: str


@dataclass
class LanguageStage:
    """A stage of Smurf language evolution."""
    name: str
    year: int
    phonemes: int
    vocabulary_estimate: int
    key_features: List[str]
    sample: str   # example utterance with translation


# ---------------------------------------------------------------------------
# Language evolution
# ---------------------------------------------------------------------------
LANGUAGE_STAGES: List[LanguageStage] = [

    LanguageStage(
        name="Proto-Smurf Gestural",
        year=-500_000,
        phonemes=0,
        vocabulary_estimate=0,
        key_features=[
            "Entirely gesture and touch-based",
            "~40 distinct communicative gestures",
            "No displacement (cannot discuss absent objects)",
            "Emotional contagion via mirror-neuron cascade",
        ],
        sample="[Hand-slap on ground] = 'food here now'",
    ),

    LanguageStage(
        name="Click-Whistle Proto-Language",
        year=-200_000,
        phonemes=12,
        vocabulary_estimate=80,
        key_features=[
            "Click consonants + whistled vowels",
            "Displacement emerging: can reference yesterday",
            "First personal pronouns (self vs. other)",
            "Emotional intensifiers via pitch",
        ],
        sample="*tk* *whii* *tk* = 'big danger came' (warning call)",
    ),

    LanguageStage(
        name="Early Smurf Creole",
        year=-50_000,
        phonemes=22,
        vocabulary_estimate=800,
        key_features=[
            "Full displacement: past, present, future",
            "Proto-smurf-substitution emerging (one root morpheme covers many nouns)",
            "Narrative capacity: can tell stories",
            "Dialectal variation between bands",
            "Musical tone system (4 tones modify meaning)",
        ],
        sample="'Smurf the smurf to the smurfing smurf' = 'Bring the berries to the store'",
    ),

    LanguageStage(
        name="Classical Proto-Smurf",
        year=-10_000,
        phonemes=28,
        vocabulary_estimate=3_000,
        key_features=[
            "Full smurf-substitution grammar codified",
            "Context-dependent parsing via shared world-model",
            "Abstract concepts: justice, spirit, time",
            "Poetic register distinct from everyday speech",
            "Inter-dialect standardization via trade",
        ],
        sample="'Papa smurfs the village' = 'The elder governs the community'",
    ),

    LanguageStage(
        name="Written Classical Smurf",
        year=-500,
        phonemes=28,
        vocabulary_estimate=12_000,
        key_features=[
            "34-glyph syllabary (Smurfic script) standardized",
            "Literary register vs. colloquial register distinct",
            "Legal, technical, poetic subcodes",
            "Loanwords from human languages (via observation)",
            "Smurf-substitution documented formally in grammar texts",
        ],
        sample="[Smurfic script: 5 glyphs] = 'May your smurfs smurf smurfily' (formal blessing)",
    ),

    LanguageStage(
        name="Modern Smurf",
        year=1800,
        phonemes=28,
        vocabulary_estimate=18_000,
        key_features=[
            "Stable for 2,000 years with vocabulary expansion",
            "Human-contact register (simplified, gesture-augmented)",
            "Magical technical vocabulary (alchemical terms)",
            "Written and oral traditions richly developed",
            "First Smurf-to-human dictionary (Papa Smurf, c. 1823, unpublished)",
        ],
        sample="'Smurftastic!' = context-dependent intensifier (joy, surprise, excellence)",
    ),
]


# ---------------------------------------------------------------------------
# Religious / philosophical development
# ---------------------------------------------------------------------------
RELIGIOUS_STAGES: List[CulturalDevelopment] = [

    CulturalDevelopment(
        name="Animism and Forest Spirits",
        category="religion",
        year=-500_000,
        description=(
            "Proto-Smurfs attribute intentionality to natural phenomena: the wind "
            "has desires, the river makes choices. Ritual appeasement of trees and "
            "water sources is practiced. Storks are worshipped as divine messengers."
        ),
        significance=8,
    ),

    CulturalDevelopment(
        name="Ancestor Veneration",
        category="religion",
        year=-50_000,
        description=(
            "With longevity extending to 300+ years, Smurfs who outlive their "
            "companions develop ancestor cults: the living elderly are venerated as "
            "bridges to the dead. Papa Smurf's role is proto-priestly. "
            "Burial practices emerge: honored Smurfs interred in specially grown "
            "mushroom mounds."
        ),
        significance=9,
    ),

    CulturalDevelopment(
        name="The Great Smurf Spirit",
        category="religion",
        year=-20_000,
        description=(
            "Emergence of a unified pantheon centered on a 'Great Smurf' -- an "
            "idealized elder-ancestor who created the world by naming it. The "
            "smurf-substitution property of language is retrospectively mythologized: "
            "in the beginning was the word 'smurf,' and from it all things sprang. "
            "This provides the theological foundation for gerontocratic governance."
        ),
        significance=10,
    ),

    CulturalDevelopment(
        name="Magical Theism",
        category="religion",
        year=-3_000,
        description=(
            "The wizard persecution crisis reframes Smurf theology: the Great Smurf "
            "Spirit is now actively protective, channeled through Papa Smurf's magic. "
            "Religion and governance fully merge. The red hat is simultaneously a "
            "political and priestly symbol. Anti-wizard liturgy becomes a major "
            "religious tradition."
        ),
        significance=9,
    ),

    CulturalDevelopment(
        name="Smurf Humanism",
        category="philosophy",
        year=-500,
        description=(
            "The Renaissance produces the first Smurf philosophy that questions "
            "gerontocratic authority on rational rather than religious grounds. "
            "Quickly suppressed but leaves a lasting skeptical tradition within "
            "the Scholar Smurf lineage."
        ),
        significance=7,
    ),

    CulturalDevelopment(
        name="The Smurfette Theology Question",
        category="philosophy",
        year=1966,
        description=(
            "Smurfette's integration provokes the deepest theological crisis in "
            "1,000 years: if the Great Smurf Spirit created only male Smurfs, what "
            "is a female Smurf? Brainy Smurf's 400-page treatise 'On the Nature of "
            "Smurfette' is the most-read Smurf text of the 20th century. "
            "No consensus has been reached."
        ),
        significance=8,
    ),
]


# ---------------------------------------------------------------------------
# Art traditions
# ---------------------------------------------------------------------------
ART_TRADITIONS: List[CulturalDevelopment] = [

    CulturalDevelopment(
        name="Ochre Body Decoration",
        category="art",
        year=-300_000,
        description=(
            "The earliest Smurf art: application of red and yellow ochre to enhance "
            "the blue skin contrast. Patterns encode band membership, status, and "
            "seasonal ritual state. Some patterns are stable for 50,000 years, "
            "implying cultural transmission across hundreds of generations."
        ),
        significance=7,
    ),

    CulturalDevelopment(
        name="Bark Miniature Painting",
        category="art",
        year=-50_000,
        description=(
            "Systematic production of tiny paintings (2-4 cm) on bark using "
            "berry juice and charcoal. Subjects: forest scenes, hunts, stork "
            "deliveries, elder portraits. The Azur Cave site contains 2,000+ "
            "such paintings across 8 square meters of bark surface."
        ),
        significance=8,
    ),

    CulturalDevelopment(
        name="Oral Epic Tradition",
        category="art",
        year=-20_000,
        description=(
            "Structured epic poetry memorized and performed by specialist bards. "
            "The 'Song of the First Papa' is the oldest reconstructable Smurf "
            "literary text, dating to ~18,000 BCE in its current form though "
            "certainly older. It runs to 8,000 lines."
        ),
        significance=9,
    ),

    CulturalDevelopment(
        name="Instrumental Music Theory",
        category="art",
        year=-5_000,
        description=(
            "Formalization of Smurf musical scales, modes, and compositional "
            "structures. The Smurf octave is divided into 11 microtones (not 12) "
            "due to the unique resonance properties of beetle-leg flutes. "
            "Harmony Smurf lineages have maintained unbroken musical apprenticeships "
            "for 5,000 years."
        ),
        significance=8,
    ),

    CulturalDevelopment(
        name="Written Literature",
        category="art",
        year=-500,
        description=(
            "Post-writing-system flourishing: epics transcribed, new poetry composed "
            "in writing-specific forms, first Smurf novels (loosely defined). "
            "The 'Smurfiad' is the great Smurf literary epic; Poet Smurf's "
            "'Fourteen Thousand Haiku' represents the other end of the quality spectrum."
        ),
        significance=9,
    ),

    CulturalDevelopment(
        name="The Smurfberry Festival Tradition",
        category="art",
        year=-8_000,
        description=(
            "Annual harvest festival combining music, competitive cooking, athletic "
            "games, storytelling, and ritual magic. The oldest continuous Smurf "
            "cultural tradition, uninterrupted for 8,000 years including through "
            "both major Wizard Wars."
        ),
        significance=10,
    ),
]


# ---------------------------------------------------------------------------
# Conflict records
# ---------------------------------------------------------------------------
CONFLICTS: List[ConflictRecord] = [

    ConflictRecord(
        name="The Band Wars",
        year=-50_000,
        duration_years=3_000,
        conflict_type="internal",
        description=(
            "As role specialization canalized, Smurfs with identical behavioral "
            "drives competed violently for territory and resources. Bands of "
            "all-Baker or all-Brainy Smurfs were non-viable; the conflict selected "
            "for mixed-role bands."
        ),
        resolution=(
            "Emergence of the Papa Smurf institution as conflict arbiter. "
            "The first gerontocratic councils successfully brokered inter-band "
            "role exchanges."
        ),
        population_impact=-0.10,
        cultural_legacy="Established the principle that role diversity is sacred.",
    ),

    ConflictRecord(
        name="The First Wizard War",
        year=-3_000,
        duration_years=200,
        conflict_type="external_wizard",
        description=(
            "Human alchemists discover the catalytic properties of smurfin extract. "
            "Organized extraction campaigns reduce the Smurf population by 40%. "
            "Villages burn. Entire bloodlines are lost."
        ),
        resolution=(
            "Development of concealment magic. Surviving Papa Smurfs coordinate "
            "an unprecedented inter-village magical defense network. The wizards "
            "eventually conclude that Smurfs are too costly to catch."
        ),
        population_impact=-0.40,
        cultural_legacy=(
            "Anti-wizard theology. Concealment as sacred duty. "
            "Inter-village Grand Council formalized. "
            "Papa Smurf's role permanently expanded to include military command."
        ),
    ),

    ConflictRecord(
        name="The Second Wizard War",
        year=-1_800,
        duration_years=80,
        conflict_type="external_wizard",
        description=(
            "A more sophisticated generation of human sorcerers develops tracking "
            "spells capable of defeating first-generation concealment wards. "
            "Several villages are discovered and destroyed."
        ),
        resolution=(
            "Underground tunnel networks expanded to full 5-level depth. "
            "Second-generation concealment magic (active deception vs. passive hiding). "
            "Formal Defender Smurf role established."
        ),
        population_impact=-0.15,
        cultural_legacy="Underground architecture becomes standard. Hefty Smurf archetype emerges.",
    ),

    ConflictRecord(
        name="The Schism of 800 BCE",
        year=-800,
        duration_years=50,
        conflict_type="internal",
        description=(
            "A philosophical dispute between two Papa Smurf lineages about the "
            "correct interpretation of the Great Smurf Spirit creates the only "
            "significant theological schism in Smurf history. One faction argues "
            "for more open relations with beneficial humans; the other for total "
            "concealment."
        ),
        resolution=(
            "The Grand Elder Council convenes for the first time in 500 years. "
            "A compromise 'cautious openness' doctrine is adopted, permitting "
            "observation of humans and limited non-contact interaction."
        ),
        population_impact=0.0,
        cultural_legacy=(
            "The 'cautious openness' doctrine remains official Smurf policy. "
            "It was this doctrine that permitted the 1981 animated documentary."
        ),
    ),

    ConflictRecord(
        name="The Gargamel Persistent Threat",
        year=1959,
        duration_years=67,  # ongoing
        conflict_type="external_wizard",
        description=(
            "Gargamel, a human alchemist, independently rediscovers the smurfin-catalyst "
            "formula and begins a sustained persecution campaign against a single Smurf "
            "village. Unlike historical wizard threats, he is persistent, inventive, "
            "and geographically close. However, he is also uniquely incompetent "
            "in execution."
        ),
        resolution="Ongoing. Current probability of Gargamel success: negligible but nonzero.",
        population_impact=-0.02,
        cultural_legacy=(
            "Gargamel becomes the archetypal villain figure in Smurf folk culture. "
            "Anti-Gargamel countermeasures have driven significant advances in "
            "magical defensive technology."
        ),
    ),

    ConflictRecord(
        name="The Smurfette Integration Crisis",
        year=1966,
        duration_years=3,
        conflict_type="internal",
        description=(
            "Smurfette's presence in the village triggers the first inter-Smurf "
            "reproductive competition in recorded history. Social protocols completely "
            "break down. Papa Smurf convenes emergency council. Brainy Smurf proposes "
            "14 different frameworks for managing the situation. 13 are rejected."
        ),
        resolution=(
            "Female Integration Protocols established by Papa Smurf decree. "
            "The 14th Brainy Smurf framework (modified) is adopted. "
            "It mostly works."
        ),
        population_impact=0.0,
        cultural_legacy=(
            "First formal governance protocol written specifically for female-presence "
            "scenarios. Smurfette becomes an irreplaceable village institution."
        ),
    ),
]


# ---------------------------------------------------------------------------
# Inter-species relations
# ---------------------------------------------------------------------------
SPECIES_RELATIONS: List[CulturalDevelopment] = [

    CulturalDevelopment(
        name="Forest Creature Diplomacy",
        category="diplomacy",
        year=-200_000,
        description=(
            "Smurfs develop stable non-aggression understandings with most forest "
            "creatures: deer, rabbits, foxes. Predator species (owls, weasels, cats) "
            "remain threats. The stork mutualism is the deepest inter-species bond."
        ),
        significance=7,
    ),

    CulturalDevelopment(
        name="First Human Observation",
        category="diplomacy",
        year=-8_000,
        description=(
            "First documented Smurf observation of Homo sapiens. Scouts report "
            "'large pale beings who smell of smoke and make too much noise.' "
            "Early assessment: not an immediate threat; potential future problem."
        ),
        significance=8,
    ),

    CulturalDevelopment(
        name="The Cautious Openness Doctrine",
        category="diplomacy",
        year=-800,
        description=(
            "Official Smurf policy on human contact: observation permitted, "
            "non-contact interaction with children permitted under strict protocols, "
            "no adult human may know of Smurf existence without Papa Smurf authorization."
        ),
        significance=9,
    ),

    CulturalDevelopment(
        name="The Animated Documentary Paradox",
        category="diplomacy",
        year=1981,
        description=(
            "A human filmmaker produces an accurate animated documentary of Smurf life "
            "broadcast globally. Rather than triggering the feared mass persecution, "
            "it generates widespread human affection. The Smurf Security Council "
            "debates whether this was a catastrophe narrowly averted or the greatest "
            "diplomatic coup in Smurf history. The debate is unresolved."
        ),
        significance=10,
    ),
]


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def culture_snapshot(year: int) -> Dict:
    """Return cultural state at a given year."""
    lang = _language_at(year)
    religion = [r for r in RELIGIOUS_STAGES if r.year <= year]
    arts = [a for a in ART_TRADITIONS if a.year <= year]
    conflicts = [c for c in CONFLICTS if c.year <= year]
    relations = [r for r in SPECIES_RELATIONS if r.year <= year]

    return {
        "year": year,
        "language": {
            "name": lang.name if lang else "Pre-linguistic",
            "phonemes": lang.phonemes if lang else 0,
            "vocabulary": lang.vocabulary_estimate if lang else 0,
            "features": lang.key_features if lang else [],
            "sample": lang.sample if lang else "N/A",
        },
        "religion": [r.name for r in religion],
        "current_religion": religion[-1].name if religion else "Animism",
        "art_traditions": len(arts),
        "active_traditions": [a.name for a in arts[-3:]],
        "major_conflicts": len(conflicts),
        "recent_conflicts": [c.name for c in conflicts[-2:]] if conflicts else [],
        "inter_species": [r.name for r in relations],
    }


def culture_narrative(year: int) -> str:
    """Rich narrative description of Smurf culture at a given year."""
    snap = culture_snapshot(year)
    lang = snap["language"]
    lines = [
        f"\n{'='*40} CULTURE ({_fmt_year(year)}) {'='*40}",
        f"\nLANGUAGE: {lang['name']}",
        f"  Phonemes: {lang['phonemes']} | Vocabulary: ~{lang['vocabulary']:,} words",
    ]
    for f in lang["features"]:
        lines.append(f"  * {f}")
    if lang["sample"] != "N/A":
        lines.append(f"  Example: {lang['sample']}")

    lines.append(f"\nRELIGION: {snap['current_religion']}")
    for r in snap["religion"]:
        lines.append(f"  - {r}")

    lines.append(f"\nART TRADITIONS ({snap['art_traditions']} total):")
    for a in snap["active_traditions"]:
        lines.append(f"  - {a}")

    lines.append(f"\nCONFLICT HISTORY ({snap['major_conflicts']} recorded):")
    for c in snap["recent_conflicts"]:
        lines.append(f"  - {c}")

    return "\n".join(lines)


def _language_at(year: int) -> Optional[LanguageStage]:
    stages = [l for l in LANGUAGE_STAGES if l.year <= year]
    return stages[-1] if stages else None


def _fmt_year(year: int) -> str:
    return f"{abs(year):,} BCE" if year < 0 else f"{year} CE"


from typing import Dict, Optional
