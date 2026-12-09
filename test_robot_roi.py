"""Tests: every number must reproduce the slides, within rounding."""
from robot_roi import (
    slide_example,
    slide_team_table,
    viability_bars,
    volume_check,
)


def test_deployment_example():
    c = slide_example()
    assert c.baseline.tasks_per_year() == 68_544
    assert round(c.with_si.tasks_per_year()) == 99_636  # 99,636.48 unrounded
    assert round(c.baseline.cost_per_task(), 2) == 3.06
    assert round(c.with_si.cost_per_task(), 2) == 2.71
    # Break-even uses the unrounded $3.0637, hence 88,128 not 88,235.
    assert round(c.breakeven_tasks()) == 88_128
    assert round(c.breakeven_uplift(), 3) == 0.286
    assert round(c.uplift(), 3) == 0.454
    assert c.pays_for_itself() is True


def test_team_table():
    rows = {r["level"]: r for r in slide_team_table()}
    assert rows["field_ai"] == {
        "level": "field_ai", "team_cost": 1_900_000,
        "gross_robots": 105, "net_robots": 180,
    }
    assert rows["dexmate"]["gross_robots"] == 112
    assert rows["dexmate"]["net_robots"] == 192
    assert rows["sharpa"]["gross_robots"] == 208
    assert rows["sharpa"]["net_robots"] == 358


def test_volume_check():
    assert volume_check(30, 4)["robots"] == 120
    assert volume_check(30, 4)["gross_bar"] == 105
    assert volume_check(30, 4)["net_bar"] == 180
    assert volume_check(30, 4)["net_all_bar"] == 358
    assert volume_check(30, 4)["clears_gross"] is True
    assert volume_check(30, 4)["clears_net"] is False
    assert volume_check(60, 3)["clears_net"] is True
    assert volume_check(90, 4)["clears_net_all_levels"] is True


def test_bars_follow_team_cost():
    # A 5-person Field AI team halves the cost, then rounds up.
    assert viability_bars(950_000) == {"gross": 53, "net": 90}
    # So its volume bar is lower than the 10-person bar.
    assert volume_check(30, 4, yearly_team_cost=950_000)["clears_net"] is True
