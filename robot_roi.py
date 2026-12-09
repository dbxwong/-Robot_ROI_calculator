"""Robot ROI calculator for embodied AI (EAI).

Two questions, two models. Nothing else is in this file.

1. Deployment: does an EAI system integrator (EAI-SI) pay for itself?
   Compare cost per completed task with and without the SI.
2. Team viability: can robot sales carry a Singapore team?
   Compare yearly team cost with profit per robot sold.

Formulas and worked numbers come from the source slides supplied with
this repo (see README.md, Sources). All money is SGD unless stated.
"""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass


# ---------------------------------------------------------------- deployment

@dataclass(frozen=True)
class Deployment:
    """One deployment case: how many tasks get done, and at what cost."""

    tasks_per_hour: float      # R
    hours_per_day: float       # H
    days_per_year: float       # D
    productive_share: float    # U: share of scheduled time actually working
    availability: float        # A: share of time running without faults
    success_rate: float        # S: share of tasks done right first time
    yearly_cost: float         # C_robot + C_integration + C_operations
                               #   + C_financing + C_risk (see README)

    def tasks_per_year(self) -> float:
        """Q = R x H x D x U x A x S."""
        return (
            self.tasks_per_hour
            * self.hours_per_day
            * self.days_per_year
            * self.productive_share
            * self.availability
            * self.success_rate
        )

    def cost_per_task(self) -> float:
        """C_task = yearly cost / Q."""
        return self.yearly_cost / self.tasks_per_year()


@dataclass(frozen=True)
class DeploymentComparison:
    baseline: Deployment
    with_si: Deployment

    def uplift(self) -> float:
        """Extra completed tasks with the SI, as a share of baseline."""
        return self.with_si.tasks_per_year() / self.baseline.tasks_per_year() - 1

    def breakeven_tasks(self) -> float:
        """Tasks the SI case must complete to match the baseline cost/task.

        Uses the unrounded baseline cost per task, so this is 88,128 in
        the slide example, not 88,235 (which comes from rounding $3.06).
        """
        return self.with_si.yearly_cost / self.baseline.cost_per_task()

    def breakeven_uplift(self) -> float:
        """Extra output, as a share, needed for the SI to break even."""
        return self.breakeven_tasks() / self.baseline.tasks_per_year() - 1

    def pays_for_itself(self) -> bool:
        return self.with_si.cost_per_task() < self.baseline.cost_per_task()


def slide_example() -> DeploymentComparison:
    """The illustrative one-robot example from the slides.

    Base workload: 30 tasks/hour x 16 hours/day x 300 days = 144,000
    attempted tasks a year, before U, A and S are applied.
    """
    baseline = Deployment(30, 16, 300, 0.70, 0.85, 0.80, 210_000)
    with_si = Deployment(30, 16, 300, 0.80, 0.93, 0.93, 270_000)
    return DeploymentComparison(baseline, with_si)


# -------------------------------------------------------------- team viability

def team_cost(headcount: int, tbe_per_employee: float) -> float:
    """Yearly team cost = headcount x total business expenditure per head."""
    return headcount * tbe_per_employee


def profit_per_robot(price_sgd: float, margin: float) -> float:
    return price_sgd * margin


def robots_needed(yearly_team_cost: float, profit: float) -> int:
    """Robot sales a year needed to cover the team, rounded up."""
    return math.ceil(yearly_team_cost / profit)


# TBE per employee, reported, SGD a year (see README).
TBE = {"field_ai": 190_000, "dexmate": 202_000, "sharpa": 378_000}

# Unitree 2025 humanoid: revenue RMB 867.83m over >5,500 units, so price
# is AT MOST RMB 867.83m / 5,500 = RMB 157,787, about S$30,169 at
# S$0.1912/RMB. Profit per robot is therefore also an upper bound,
# and robots needed is a lower bound.
UNITREE_PRICE_SGD = 30_169
GROSS_MARGIN = 0.6027
NET_MARGIN = 0.35


def slide_team_table() -> list[dict]:
    """Robots a year for a 10-person team, at each reported cost level."""
    rows = []
    for name, tbe in TBE.items():
        cost = team_cost(10, tbe)
        rows.append(
            {
                "level": name,
                "team_cost": cost,
                "gross_robots": robots_needed(cost, profit_per_robot(UNITREE_PRICE_SGD, GROSS_MARGIN)),
                "net_robots": robots_needed(cost, profit_per_robot(UNITREE_PRICE_SGD, NET_MARGIN)),
            }
        )
    return rows


def viability_bars(yearly_team_cost: float) -> dict:
    """Gross and net robot bars for one team, derived from its cost."""
    return {
        "gross": robots_needed(yearly_team_cost, profit_per_robot(UNITREE_PRICE_SGD, GROSS_MARGIN)),
        "net": robots_needed(yearly_team_cost, profit_per_robot(UNITREE_PRICE_SGD, NET_MARGIN)),
    }


def volume_check(sites: int, robots_per_site: int,
                 yearly_team_cost: float = 1_900_000) -> dict:
    """Does a pooled rollout clear the bars for the given team?

    Default team is the slide example: 10 people at Field AI cost level
    (S$1.90m a year), gross bar 105, net bar 180. The third bar, 358,
    is the net bar at the highest reported cost level (Sharpa, S$3.78m),
    derived the same way, not hard-coded.
    """
    bars = viability_bars(yearly_team_cost)
    net_all = viability_bars(team_cost(10, max(TBE.values())))["net"]
    total = sites * robots_per_site
    return {
        "robots": total,
        "gross_bar": bars["gross"],
        "net_bar": bars["net"],
        "net_all_bar": net_all,
        "clears_gross": total >= bars["gross"],
        "clears_net": total >= bars["net"],
        "clears_net_all_levels": total >= net_all,
    }


# ------------------------------------------------------------------------ CLI

def _show_example() -> None:
    c = slide_example()
    print("Deployment: one robot, illustrative example from the slides")
    print(f"  Tasks a year: {c.baseline.tasks_per_year():,.0f} without SI, "
          f"{c.with_si.tasks_per_year():,.0f} with SI "
          f"(uplift {c.uplift():.1%})")
    print(f"  Cost per completed task: ${c.baseline.cost_per_task():.2f} "
          f"without SI, ${c.with_si.cost_per_task():.2f} with SI")
    print(f"  Break-even: {c.breakeven_tasks():,.0f} tasks "
          f"({c.breakeven_uplift():.1%} uplift). "
          f"SI pays for itself: {c.pays_for_itself()}")
    print()
    print("Team viability: 10-person Singapore team, Unitree 2025 margins")
    for row in slide_team_table():
        print(f"  {row['level']}: team ${row['team_cost']:,.0f}/yr, "
              f"{row['gross_robots']} robots (gross), "
              f"{row['net_robots']} robots (net)")
    print()
    print("Volume check: pooled rollout (sites x robots per site), "
          "10-person Field AI team")
    for sites, per_site in [(30, 4), (60, 3), (90, 4)]:
        v = volume_check(sites, per_site)
        print(f"  {sites} x {per_site} = {v['robots']} robots: "
              f"go/no-go ({v['gross_bar']}+) {v['clears_gross']}, "
              f"net ({v['net_bar']}+) {v['clears_net']}, "
              f"net-all ({v['net_all_bar']}+) {v['clears_net_all_levels']}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Robot ROI calculator for embodied AI. "
        "Run with no arguments for the slide example.")
    parser.add_argument("--example", action="store_true",
                        help="print the worked slide example")
    args = parser.parse_args()
    _show_example()


if __name__ == "__main__":
    main()
