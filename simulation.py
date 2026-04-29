"""
simulation.py -- Smurf Evolution Simulation Engine

The central orchestrator. Combines population dynamics, evolutionary biology,
technology tree, and social organization into a unified simulation state
that can be stepped forward or queried at arbitrary time points.

Usage:
    sim = SmurfSimulation()
    sim.run()
    state = sim.query(year=-3000)
    print(sim.narrative(year=-3000))
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
import math

from biology import (
    smurf_biology_snapshot,
    trait_penetrance_at_year,
    CORE_TRAITS,
    TYPICAL_LIFESPAN_YEARS,
)
from epochs import (
    EPOCHS,
    TURNING_POINTS,
    epoch_at_year,
    turning_points_in_range,
    Epoch,
    TurningPoint,
)
from population import (
    simulate_population,
    PopulationRecord,
    PopulationState,
    population_summary,
    carrying_capacity_at,
)
from technology import (
    techs_unlocked_by,
    tech_tree_summary,
    tech_names_unlocked_by,
    TECHNOLOGIES,
)
from social import (
    governance_at_year,
    village_template_at_year,
    active_roles_at_year,
    social_snapshot,
    GOVERNANCE_STAGES,
    VILLAGE_TEMPLATES,
)


@dataclass
class SimulationState:
    """Complete state of the Smurf simulation at a single point in time."""
    year: int
    year_label: str            # "3000 BCE" or "2026 CE"
    epoch: Optional[Epoch]
    population: Optional[PopulationState]
    biology: Dict
    technology: Dict
    social: Dict
    nearby_events: List[TurningPoint]
    summary_line: str


class SmurfSimulation:
    """
    The Smurf Evolutionary Simulation.

    Simulates the full arc of Smurf history from the emergence of
    proto-Smurf hominids (~1.5 million BCE) through the present day (2026 CE).

    Attributes
    ----------
    record : PopulationRecord
        Full population time series, populated after run().
    is_run : bool
        Whether run() has been called.
    """

    # Simulation time range
    START_YEAR = -1_500_000
    END_YEAR = 2026
    STEP_YEARS = 1_000    # 1,000-year time steps for prehistoric; refined near present

    def __init__(self):
        self.record: Optional[PopulationRecord] = None
        self.is_run: bool = False
        self._cache: Dict[int, SimulationState] = {}

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def run(self, verbose: bool = False) -> "SmurfSimulation":
        """
        Execute the full simulation from dawn of time to present.

        Parameters
        ----------
        verbose : run with progress output

        Returns self for chaining.
        """
        if verbose:
            print("Running Smurf Evolutionary Simulation...")
            print(f"  Time range: {abs(self.START_YEAR):,} BCE to {self.END_YEAR} CE")
            print(f"  Step size: {self.STEP_YEARS:,} years")
            print()

        self.record = simulate_population(
            start_year=self.START_YEAR,
            end_year=self.END_YEAR,
            step_years=self.STEP_YEARS,
            initial_population=50,
        )

        self.is_run = True
        if verbose:
            print(f"  Simulation complete: {len(self.record.states)} time steps recorded.")
        return self

    def query(self, year: int) -> SimulationState:
        """
        Query the simulation state at a given year.

        If the simulation hasn't been run yet, runs it automatically.
        Year can be negative (BCE) or positive (CE).
        """
        if not self.is_run:
            self.run()

        if year in self._cache:
            return self._cache[year]

        # Clamp to simulation range
        year = max(self.START_YEAR, min(self.END_YEAR, year))

        pop_state = self.record.at_year(year) if self.record else None
        epoch = epoch_at_year(year)
        bio = smurf_biology_snapshot(year)
        tech = tech_tree_summary(year)
        unlocked = tech_names_unlocked_by(year)
        soc = social_snapshot(year, unlocked)
        nearby = turning_points_in_range(year - 5_000, year + 5_000)

        year_label = self._format_year(year)
        summary = self._one_line_summary(year, epoch, pop_state)

        state = SimulationState(
            year=year,
            year_label=year_label,
            epoch=epoch,
            population=pop_state,
            biology=bio,
            technology=tech,
            social=soc,
            nearby_events=nearby,
            summary_line=summary,
        )

        self._cache[year] = state
        return state

    def all_epochs(self) -> List[Epoch]:
        """Return all defined epochs in chronological order."""
        return sorted(EPOCHS, key=lambda e: e.start_year)

    def all_turning_points(self) -> List[TurningPoint]:
        """Return all turning points in chronological order."""
        return sorted(TURNING_POINTS, key=lambda tp: tp.year)

    def population_at(self, year: int) -> Optional[PopulationState]:
        """Return population state at given year (runs simulation if needed)."""
        if not self.is_run:
            self.run()
        return self.record.at_year(year) if self.record else None

    def population_series(self, start: int, end: int) -> List[PopulationState]:
        """Return population states between start and end years."""
        if not self.is_run:
            self.run()
        return self.record.between(start, end) if self.record else []

    def timeline(self, start: int = -1_500_000, end: int = 2026) -> List[Dict]:
        """
        Return a simplified timeline of events between start and end.
        Includes epoch transitions and turning points.
        """
        events = []

        # Epoch boundaries
        for epoch in EPOCHS:
            if start <= epoch.start_year <= end:
                events.append({
                    "year": epoch.start_year,
                    "year_label": self._format_year(epoch.start_year),
                    "type": "epoch_start",
                    "name": epoch.name,
                    "description": epoch.description[:200] + "...",
                })

        # Turning points
        for tp in turning_points_in_range(start, end):
            events.append({
                "year": tp.year,
                "year_label": self._format_year(tp.year),
                "type": "crisis" if tp.crisis else "event",
                "name": tp.name,
                "description": tp.description[:200] + "...",
                "population_change": f"{tp.population_delta_pct:+.0%}",
            })

        return sorted(events, key=lambda e: e["year"])

    def run_forward(
        self,
        from_year: int,
        steps: int = 10,
        step_size: int = 1_000,
        print_output: bool = True,
    ) -> List[SimulationState]:
        """
        Step the simulation forward from a given year, printing state at each step.

        Parameters
        ----------
        from_year  : starting year
        steps      : number of steps to take
        step_size  : years per step
        print_output : whether to print each state
        """
        if not self.is_run:
            self.run()

        states = []
        year = from_year
        for _ in range(steps):
            year = min(year, self.END_YEAR)
            state = self.query(year)
            states.append(state)
            if print_output:
                self._print_state_brief(state)
            if year >= self.END_YEAR:
                break
            year += step_size

        return states

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _format_year(year: int) -> str:
        if year < 0:
            return f"{abs(year):,} BCE"
        elif year == 0:
            return "1 CE"
        else:
            return f"{year} CE"

    @staticmethod
    def _one_line_summary(
        year: int,
        epoch: Optional[Epoch],
        pop: Optional[PopulationState],
    ) -> str:
        epoch_name = epoch.name if epoch else "Unknown Epoch"
        pop_str = f"{pop.total:,} Smurfs" if pop else "population unknown"
        return f"[{SmurfSimulation._format_year(year)}] {epoch_name} | {pop_str}"

    @staticmethod
    def _print_state_brief(state: SimulationState) -> None:
        pop = state.population
        pop_str = (
            f"{pop.total:,} Smurfs (K: {pop.at_capacity_fraction:.0%})"
            if pop else "pop unknown"
        )
        epoch_name = state.epoch.name if state.epoch else "?"
        crisis_str = ""
        if pop and pop.active_crises:
            crisis_str = f" ** CRISIS: {', '.join(pop.active_crises)} **"
        print(f"  {state.year_label:<20} | {epoch_name:<35} | {pop_str}{crisis_str}")

    # ------------------------------------------------------------------
    # Rich state access
    # ------------------------------------------------------------------

    def dominant_traits_at(self, year: int) -> List[Dict]:
        """Return traits with penetrance > 0.5 at the given year."""
        snap = smurf_biology_snapshot(year)
        return [
            {"name": name, **data}
            for name, data in snap["traits"].items()
            if data["penetrance"] > 0.5
        ]

    def tech_unlocks_in_epoch(self, epoch: Epoch) -> List[str]:
        """Return technologies first unlocked during the given epoch."""
        start_techs = set(tech_names_unlocked_by(epoch.start_year - 1))
        end_techs = set(tech_names_unlocked_by(epoch.end_year))
        return list(end_techs - start_techs)

    def peak_population_year(self) -> tuple:
        """Return (year, population) of the highest population state."""
        if not self.is_run:
            self.run()
        best = max(self.record.states, key=lambda s: s.total)
        return (best.year, best.total)

    def lowest_population_year(self) -> tuple:
        """Return (year, population) of the lowest population state."""
        if not self.is_run:
            self.run()
        worst = min(self.record.states, key=lambda s: s.total)
        return (worst.year, worst.total)
