# Smurf Evolution Simulator

A scientifically-grounded evolutionary simulation of *Homo smurficus* from **1,500,000 BCE** to **2026 CE**.

Applies real evolutionary biology, demographic modelling, and anthropological frameworks to the Smurf species — tracking population dynamics, trait fixation, technological development, cultural evolution, and major historical turning points across 1.5 million years.

```
╔══════════════════════════════════════════════════════════════════════╗
║        HOMO SMURFICUS  —  EVOLUTIONARY SIMULATION                   ║
║        1,500,000 BCE  ▸▸▸  2026 CE                                  ║
║        Powered by the Smurf Institute of Evolutionary Studies        ║
╚══════════════════════════════════════════════════════════════════════╝

  Peak population  : 499,994 Smurfs  (2000 CE)
  Lowest point     : 50 Smurfs       (Toba bottleneck, 74,000 BCE)
  Epochs covered   : 9
  Turning points   : 16
```

---

## Features

### Evolutionary Biology
- **13 heritable traits** modelled with sigmoid penetrance curves — blue pigmentation (copper-based haemocyanin), miniaturisation, extreme longevity (550-year lifespan), 1:4999 female sex ratio, stork oviposition, magical aptitude, and more
- Trait fixation driven by selection pressure, drift, and era-specific bottlenecks
- Two-phase reproductive model: female-mediated birth (pre-Stork Pact) transitioning to stork-mediated delivery post-300,000 BCE

### Population Dynamics
- **Analytical logistic growth** (`N(t) = K / (1 + (K/N₀ − 1) · e^(−rt))`) — numerically stable across 1,000-year time steps
- Era-specific mortality schedules (megafaunal predation → wizard persecution → modern stability)
- Carrying capacity schedule across 9 eras (2,000 → 500,000)
- Crisis multipliers for 4 catastrophic events including the Toba near-extinction (−98.5% population)

### Technology Tree
- **37 technologies** across 6 categories: Subsistence, Shelter, Craft, Magic, Social, Knowledge
- Prerequisite chains, unlock years, and flavour descriptions calibrated to Smurf scale
- Includes Mushroom-Cap Architecture, Concealment Magic, Quantum Mushroom Computing, and the Smurf-Human Internet Bridge

### Cultural Development
- 6 language stages from pre-linguistic gestures to Modern Smurf (18,000-word vocabulary)
- Governance evolution: Fission-Fusion Bands → Extended Family Councils → Classical Theocratic Gerontocracy
- Art traditions, religious developments, inter-species relations, conflict records

### Historical Turning Points
| Year | Event | Effect |
|------|-------|--------|
| 800,000 BCE | The Great Shrinking (crisis) | pop −35% |
| 420,000 BCE | The First Blue | blue pigmentation sweeps |
| 300,000 BCE | Stork Pact | birth model shifts |
| 74,000 BCE | Toba Bottleneck (crisis) | pop −98.5% |
| 60,000 BCE | The First Fire Circle | fire_control unlocked |
| 45,000 BCE | The Language Leap | Proto-Smurf language |
| 30,000 BCE | Role Differentiation Crisis | social stress event |
| 20,000 BCE | First Elder Council | Papa Smurf institution |
| 9,000 BCE | Mushroom Domestication | Smurf Neolithic Revolution |
| 3,000 BCE | The First Wizard War (crisis) | pop −40% |
| 1,500 BCE | The Mushroom City Period | urban villages |
| 500 BCE | The Smurf Renaissance | Smurfic writing system |
| 1964 CE | The Smurfette Emergence | female integration protocols |
| 1981 CE | Great Smurf-Human Detente | human awareness protocols |

---

## Installation

Requires **Python 3.9+**. No external dependencies for the core simulation.

```bash
git clone https://github.com/YOUR_USERNAME/smurf-evolution.git
cd smurf-evolution
python smurf_evolution_simulator.py --epochs 20
```

Optional — matplotlib for graphical dashboard:

```bash
pip install matplotlib
python main.py --plot
```

---

## Usage

### Quick start — epoch snapshots

```bash
# 20 evenly-spaced snapshots across all 1.5M years
python smurf_evolution_simulator.py --epochs 20

# Denser prehistoric coverage
python smurf_evolution_simulator.py --epochs 100
```

### CLI — detailed queries

```bash
# Full state at a specific year (negative = BCE)
python main.py --year -3000

# One-paragraph summary
python main.py --brief -74000

# Full narrative for a named epoch
python main.py --epoch "Blue Dawn"

# All epoch narratives
python main.py --all-epochs

# Complete narrative history
python main.py --full-history

# ASCII population chart
python main.py --population

# ASCII trait penetrance timeline
python main.py --traits

# Technology unlock timeline
python main.py --tech

# Cultural evolution timeline
python main.py --culture-timeline

# Conflict history
python main.py --conflicts

# Full ASCII dashboard (all panels)
python main.py --dashboard

# Matplotlib multi-panel dashboard
python main.py --plot

# Save plot to file
python main.py --plot --save smurf_evolution.png

# Step forward from a year
python main.py --forward -100000 20

# Full chronological event timeline
python main.py --timeline

# All turning points with details
python main.py --turning-points

# Interactive REPL
python main.py --interactive
python main.py   # (no args also launches interactive mode)
```

### Interactive mode commands

```
smurf> year -3000        # Query year 3000 BCE
smurf> epoch Blue Dawn   # Epoch narrative
smurf> epochs            # List all epochs
smurf> events            # List all turning points
smurf> forward -50000 5  # Step forward 5x from 50,000 BCE
smurf> pop               # ASCII population chart
smurf> traits            # Trait penetrance chart
smurf> tech              # Technology timeline
smurf> culture 1964      # Culture snapshot for 1964 CE
smurf> conflicts         # Conflict timeline
smurf> history           # Full narrative history
smurf> dashboard         # Full ASCII dashboard
smurf> quit
```

---

## Module Structure

```
smurf-evolution/
├── smurf_evolution_simulator.py  # Main entry point (--epochs N)
├── main.py                       # Full CLI with all flags
├── simulation.py                 # Core SmurfSimulation class
├── population.py                 # Population dynamics & logistic growth
├── biology.py                    # 13 biological traits & penetrance curves
├── epochs.py                     # 9 epochs & 16 turning points
├── technology.py                 # 37-node technology tree
├── social.py                     # Governance, roles, village templates
├── culture.py                    # Language, religion, art, conflict
├── narrative.py                  # Text report generators
└── visualization.py              # ASCII charts & matplotlib dashboard
```

---

## Key Simulation Design

### Population model
Uses the **exact analytical logistic solution** rather than Euler integration, preventing numerical oscillation across 1,000-year time steps:

```
N(t) = K / (1 + (K/N₀ − 1) · exp(−r · t))
```

Intrinsic rate `r = birth_rate − mortality_rate` is computed each step from era-specific schedules and active crisis multipliers.

### Birth model (two phases)
- **Pre-Stork Pact (before 300,000 BCE):** female-mediated — `births = reproductive_females × 0.067/yr`
- **Post-Stork Pact:** stork-mediated — `births = population × 0.010/yr` (independent of female count, consistent with the 1:4999 sex ratio)

### Trait penetrance
Each trait uses a sigmoid function anchored to its evolutionary emergence year:

```
penetrance(t) = 1 / (1 + exp(−rate × (years_since_emergence − 200,000)))
```

---

## Sample Output

```
SNAPSHOT 20/20  ▸  2026 CE
Epoch: The Modern Age

  POPULATION DYNAMICS
  Total population :   499,994
  Females          :     7,032  (1.41%)
  Births / year    :    5,719.2
  Carrying cap.    :   500,000  (100.0%)

  EVOLUTIONARY BIOLOGY
  Blue pigmentation    ███████████████████░  95.3%
  Longevity            ████████████████████  100.0%
  Male sex bias        ███████████████████░  95.3%
  Magical aptitude     █░░░░░░░░░░░░░░░░░░░   6.4%

  TECHNOLOGY  37/37  [████████████████████] 100%

  Language   : Modern Smurf  (28 phonemes, ~18,000 words)
  Governance : Classical Theocratic Gerontocracy
  Civ score  : 88.4%
```

---

## License

MIT — do whatever you want with it, just don't let Gargamel get hold of it.
