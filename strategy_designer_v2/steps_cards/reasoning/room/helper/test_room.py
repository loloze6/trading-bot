"""Tests of step 3, room (../card.md): the place of a box computed by hand on a small book, and the rule of each
position (a sign or a comparison). No records read."""
import json, sys
from pathlib import Path

import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import room  # noqa: E402

D = pd.Timestamp("2024-01-01")


def obs():
    """Two coins, two strategies, 6 days. Days 1-3 are fall 1, days 4-6 outside. Values are returns (x100 = points)."""
    rows = []
    def add(day, coin, strat, value, fall, box):
        rows.append({"day": D + pd.Timedelta(days=int(day)), "coin": coin, "strategy": strat, "value": value, "fall": fall,
                     "box": box, "regime": box.rsplit(", ", 1)[0]})
    # fall 1: A is falling calm long on days 1-3 (loses), B is rising calm long on day 1 only; on day 1, s2 is flat on B
    # (another box on the same coin-day: a coin-day is in every box one of its strategies holds it in)
    for d in (1, 2, 3):
        add(d, "A", "s1", -0.01, "fall 1", "falling calm, long")
        add(d, "A", "s2", -0.005, "fall 1", "falling calm, long")
    add(1, "B", "s1", 0.002, "fall 1", "rising calm, long")
    add(1, "B", "s2", 0.0, "fall 1", "rising calm, flat")
    add(2, "B", "s1", 0.0, "fall 1", "falling calm, flat")
    add(3, "B", "s1", 0.0, "fall 1", "falling calm, flat")
    # outside: rising calm long dominates
    for d in (4, 5, 6):
        add(d, "A", "s1", 0.01, "outside", "rising calm, long")
        add(d, "B", "s2", 0.004, "outside", "rising calm, long")
    add(6, "C", "s2", 0.003, "outside", "falling calm, long")
    return pd.DataFrame(rows)


def test_the_place_by_hand():
    p = room.place(obs())
    assert p["coin_days_falls"] == 6 and p["coin_days_rest"] == 7
    fc = p["boxes"]["falling calm, long"]
    assert fc["coin_days_falls"] == 3 and fc["coin_days_rest"] == 1           # A on days 1-3 (two strategies: one coin-day each); C on day 6
    assert fc["share_falls"] == 0.5 and fc["share_rest"] == pytest.approx(1 / 7, abs=1e-6) and fc["points_falls"] == pytest.approx(-4.5) and fc["falls_lost_in"] == 1
    assert fc["points_rest"] == pytest.approx(0.3)
    assert fc["strategies"]["s1"] == {"falls": -3.0, "rest": 0.0} and fc["strategies"]["s2"] == {"falls": -1.5, "rest": 0.3}
    rc = p["boxes"]["rising calm, long"]
    assert rc["coin_days_falls"] == 1 and rc["share_falls"] == pytest.approx(1 / 6, abs=1e-6) and rc["points_falls"] == pytest.approx(0.2)
    assert rc["points_rest"] == pytest.approx(4.2)
    assert p["boxes"]["rising calm, flat"]["coin_days_falls"] == 1          # (B, day 1) counted in both its boxes


def numbers(**kw):
    """A box's numbers; the rules read its market type's strengths (`state`: every side the portfolio holds there)."""
    n = {"falls_count": 5, "falls_lost_in": 0, "falls_rarer": 0, "points_falls": -1.0, "points_rest": 2.0}
    n["state"] = {"loss_strength": kw.pop("loss_strength", 0.3), "away_strength": kw.pop("away_strength", 0.5),
                  "falls_lost_in": 3, "falls_rarer": 3, "points_falls": kw.get("points_falls", -1.0)}
    n.update(kw)
    return n


@pytest.mark.parametrize("position", ["hedge", "both ways"])
def test_hedge_and_both_ways_need_a_loss_strength_above_zero(position):
    assert room.verdict(position, numbers(loss_strength=0.3))[0] is True
    assert room.verdict(position, numbers(loss_strength=0.0, points_falls=-50.0))[0] is False   # pooled loss does not count
    assert room.strength(position, numbers(loss_strength=0.02)) == 0.02                       # a borderline need weighs little


def test_rise_without_cost_needs_an_away_strength_above_zero():
    assert room.verdict("rise without cost", numbers(away_strength=0.03))[0] is True
    assert room.verdict("rise without cost", numbers(away_strength=-0.3))[0] is False
    assert room.strength("rise without cost", numbers(away_strength=-0.3)) == 0.0
    assert room.strength("rise with cost", numbers()) is None


def test_the_strengths_are_medians_across_the_periods():
    """The median of 5 periods: its sign is the 3-of-5 majority; one long or large period does not decide alone."""
    st = {"points_by_fall": {"f1": -10.0, "f2": 0.0, "f3": -1.0, "f4": -2.0, "f5": 0.0},
          "share_by_fall": {"f1": 0.5, "f2": 0.0, "f3": 0.0, "f4": 0.2, "f5": 0.1}, "share_rest": 0.2}
    total = {"f1": -20.0, "f2": -5.0, "f3": -4.0, "f4": -4.0, "f5": -10.0}
    x = room.strengths(st, total, ["f1", "f2", "f3", "f4", "f5"])
    assert x["loss_by_period"] == [0.5, 0.0, 0.25, 0.5, 0.0] and x["loss_strength"] == 0.25
    assert x["away_by_period"] == [-1.5, 1.0, 1.0, 0.0, 0.5] and x["away_strength"] == 0.5


def test_one_long_fall_does_not_decide_alone():
    """Fall 1 long and crowded with the box, falls 2 to 5 short and without it: rarer in 4 of 5 falls -> room, though
    the pooled share of the falls is above the rest of the time's (the night's success box on v8, 2026-12-14)."""
    rows = []
    D0 = pd.Timestamp("2024-01-01")
    def add(d, coin, fall, box):
        rows.append({"day": D0 + pd.Timedelta(days=d), "coin": coin, "strategy": "s1", "value": 0.0, "fall": fall,
                     "box": box, "regime": box.rsplit(", ", 1)[0]})
    for d in range(10):                                  # fall 1: 10 coin-days, 5 in the box (50 %)
        add(d, "A", "fall 1", "falling agitated, long" if d % 2 else "rising calm, long")
    for k, d in enumerate((20, 30, 40, 50), 2):          # falls 2 to 5: one coin-day each, not in the box
        add(d, "A", f"fall {k}", "rising calm, long")
    for d in range(60, 70):                              # the rest: 10 coin-days, 3 in the box (30 %)
        add(d, "A", "outside", "falling agitated, long" if d < 63 else "rising calm, long")
    p = {"portfolio": "P", **room.place(pd.DataFrame(rows))}
    n = room.numbers_of("falling agitated, long", p)
    assert n["share_falls"] == pytest.approx(5 / 14, abs=1e-6) and n["share_rest"] == pytest.approx(0.3)
    assert n["share_by_fall"]["fall 1"] == 0.5 and n["falls_rarer"] == 4 and n["falls_count"] == 5
    assert n["state"]["falls_rarer"] == 4
    assert room.verdict("rise without cost", n)[0] is True


def test_the_votes_read_the_market_type_every_side_together():
    """The operator's summary (room card, section 0): a loss place is a market type where the portfolio loses (every
    side it holds there); a box takes its market type's verdict, so a short box gets the hedge room of the longs' loss,
    and the need sentence names the market type, its count and its numbers."""
    p = {"portfolio": "P", **room.place(obs()), "falls": [{"peak": "2024-01-01", "trough": "2024-01-04"}]}
    n = room.numbers_of("falling calm, short", p)
    assert n["coin_days_falls"] == 0 and n["state"]["falls_lost_in"] == 1 and n["state"]["points_falls"] == pytest.approx(-4.5)
    assert room.verdict("hedge", n)[0] is True
    v = room.judge_hypothesis({"id": "H1", "box": "falling calm, short", "position": "hedge"}, p)
    assert v["need"].startswith("I need: a short strategy that earns in falling calm markets while the portfolio is falling. "
                                "Because: in falling calm markets the portfolio carried a median ")
    w = room.judge_hypothesis({"id": "H2", "box": "falling calm, short", "position": "rise without cost"}, p)
    assert w["verdict"] == "rejected" and w["need"] is None      # falling calm: 5 of 6 coin-days in the fall, 1 of 7 outside
    u = room.judge_hypothesis({"id": "H3", "box": "rising calm, short", "position": "rise without cost"}, p)
    assert u["verdict"] == "supported" and "less present than usual during a loss period (16.7 %" in u["need"]


def test_the_pairs_are_every_box_by_every_position():
    p = {"portfolio": "P", **room.place(obs())}
    ps = room.pairs(p)
    assert len(ps) == 48 and len({(x["box"], x["position"]) for x in ps}) == 48
    assert all(x["room"] for x in ps if x["position"] == "rise with cost")


def test_rise_with_cost_is_never_refused_and_carries_its_bar():
    assert room.verdict("rise with cost", numbers(points_falls=-50, points_rest=-3))[0] is True
    p = {"portfolio": "P", **room.place(obs())}
    v = room.judge_hypothesis({"id": "H001", "box": "falling calm, long", "position": "rise with cost"}, p)
    assert v["verdict"] == "supported" and "+0.30 points the rest of the time" in v["bar"] and "-4.50 points in its 1 deepest" in v["bar"]
    assert v["numbers"]["coin_days_falls_all_boxes"] == 6


def test_a_box_the_portfolio_never_had_has_no_loss_and_no_share():
    p = {"portfolio": "P", "coin_days_falls": 6, "coin_days_rest": 6, "fall_names": ["fall 1"], "boxes": {}, "states": {}}
    assert room.judge_hypothesis({"id": "H1", "box": "choppy agitated, short", "position": "hedge"}, p)["verdict"] == "rejected"
    assert room.judge_hypothesis({"id": "H1", "box": "choppy agitated, short", "position": "rise without cost"}, p)["verdict"] == "rejected"


def test_main_gives_a_verdict_to_each_open_hypothesis_once(tmp_path, monkeypatch):
    camp = "unit_test_room"
    hd = tmp_path / "hypotheses" / f"{camp}_run"
    hd.mkdir(parents=True)
    for i, (pos, box, st) in enumerate([("hedge", "falling calm, long", "open"), ("rise without cost", "falling calm, long", "open"),
                                        ("hedge", "rising calm, long", "needs information")], 1):
        (hd / f"H00{i}.json").write_text(json.dumps({"id": f"H00{i}", "position": pos, "box": box, "status": st, "statement": "s"}))
    monkeypatch.setattr(room, "HYPOTHESES", tmp_path / "hypotheses")
    monkeypatch.setattr(room, "STEP", tmp_path / "room")
    monkeypatch.setattr(room, "observations", lambda portfolio: (obs(), []))
    out = room.main(["--campaign", camp, "--portfolio", "P"])
    assert [(v["hypothesis"], v["verdict"]) for v in out] == [("H001", "supported"), ("H002", "rejected")]
    assert room.main(["--campaign", camp, "--portfolio", "P"]) == []          # kept: not judged twice
    v = room.main(["--campaign", camp, "--portfolio", "P", "--check", "falling calm, long", "rise without cost"])[0]
    assert v["verdict"] == "rejected" and (tmp_path / "room" / f"{camp}_run" / "check_falling_calm_long_rise_without_cost.json").exists()
