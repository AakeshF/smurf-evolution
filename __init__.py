"""
smurf_evolution -- Homo smurficus Evolutionary Simulation

A scientifically-grounded simulation of the Smurf race from ~1.5 million BCE
to the present day, covering:

  - Evolutionary biology (blue pigmentation, miniaturization, longevity)
  - Population dynamics (extreme male bias, stork reproduction, bottlenecks)
  - Technology tree (from foraging to magical computation)
  - Social organization (gerontocracy, Papa Smurf institution, role specialization)
  - Cultural evolution (language, religion, art, conflict)
  - Visualization (ASCII charts and matplotlib plots)

Quick start:
    from smurf_evolution.simulation import SmurfSimulation
    sim = SmurfSimulation()
    sim.run()
    state = sim.query(-3000)

    from smurf_evolution.narrative import full_report
    print(full_report(state))
"""

from .simulation import SmurfSimulation
from .narrative import full_report, brief_narrative, epoch_narrative, full_history
from .visualization import ascii_full_dashboard, matplotlib_full_dashboard

__version__ = "1.0.0"
__author__ = "Smurf Institute of Evolutionary Studies, Smurf Village"
