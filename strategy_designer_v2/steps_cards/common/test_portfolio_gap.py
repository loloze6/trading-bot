"""The portfolio's gap (common/portfolio_gap.md) on a hand-made result: by state, the loss, the falls, the gap size."""
import portfolio_gap as g


def result(rows):
    return {"tables": {"all": {"rows": rows}}}


FALLS = result([
    {"fall": "fall 1", "box": "rising calm, long", "measure": -10.0},
    {"fall": "fall 1", "box": "rising calm, short", "measure": 1.0},
    {"fall": "fall 2", "box": "rising calm, long", "measure": -4.0},
    {"fall": "fall 2", "box": "falling agitated, short", "measure": 2.0},
    {"fall": "fall 1", "box": "falling agitated, long", "measure": -1.0},
    {"fall": "outside", "box": "rising calm, long", "measure": 50.0}])       # outside the falls: not read
DAYS = result([{"portfolio_day": "loss day", "box": "rising calm, long", "measure": -30.0},
               {"portfolio_day": "gain day", "box": "rising calm, long", "measure": 40.0}])
FACTS = {"comparisons": [{"name": "falls_by_box", "result": FALLS}, {"name": "loss_days_by_box", "result": DAYS}]}


def test_by_state_adds_the_falls_cells_largest_loss_first():
    rows = g.by_state(FALLS, DAYS)
    assert [r["state"] for r in rows] == ["rising calm", "falling agitated"]
    rc = rows[0]
    assert rc["loss_points"] == 13.0 and rc["falls_lost"] == 2 and rc["falls"] == 2
    assert rc["by_side"] == {"long": -14.0, "short": 1.0} and rc["loss_day_points"] == -30.0
    assert rows[1]["loss_points"] == 0.0 and rows[1]["falls_lost"] == 1            # gained over the falls: no loss


def test_gap_points_counts_the_sides_other_than_the_direction_s_own():
    assert g.gap_points(FACTS, "rising calm, short") == 14.0     # the longs' loss: a short strategy can offset it
    assert g.gap_points(FACTS, "rising calm, long") == 0.0       # a long strategy falls with the longs held
    assert g.gap_points(FACTS, "rising calm") == 13.0            # no side named: every side
    assert g.gap_points(FACTS, "choppy calm, long") == 0.0       # a state the portfolio held nothing in during its falls
    assert g.gap_points(FACTS, None) is None and g.gap_points({}, "rising calm, short") is None
    assert "lost 13.00 points" in g.gap_line(FACTS, "rising calm, short") and "offset 14.00" in g.gap_line(FACTS, "rising calm, short")
    assert g.table_md(FALLS, DAYS)[2].startswith("| rising calm | 13.00 | 2 of 2 |")
