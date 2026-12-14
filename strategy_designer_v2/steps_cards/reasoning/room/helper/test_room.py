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
    n = {"share_falls": 0.1, "share_rest": 0.2, "points_falls": -1.0, "points_rest": 2.0}
    n.update(kw)
    return n


@pytest.mark.parametrize("position", ["hedge", "both ways"])
def test_hedge_and_both_ways_need_a_loss_in_the_falls(position):
    assert room.verdict(position, numbers(points_falls=-0.01))[0] is True
    assert room.verdict(position, numbers(points_falls=0.0))[0] is False
    assert room.verdict(position, numbers(points_falls=3.0))[0] is False


def test_rise_without_cost_needs_the_box_rarer_in_the_falls():
    assert room.verdict("rise without cost", numbers(share_falls=0.05, share_rest=0.06))[0] is True
    assert room.verdict("rise without cost", numbers(share_falls=0.06, share_rest=0.06))[0] is False
    assert room.verdict("rise without cost", numbers(share_falls=0.2, share_rest=0.1))[0] is False


def test_rise_with_cost_is_never_refused_and_carries_its_bar():
    assert room.verdict("rise with cost", numbers(points_falls=-50, points_rest=-3))[0] is True
    p = {"portfolio": "P", "coin_days_falls": 6, "coin_days_rest": 7, "boxes": room.place(obs())["boxes"]}
    v = room.judge_hypothesis({"id": "H001", "box": "falling calm, long", "position": "rise with cost"}, p)
    assert v["verdict"] == "supported" and "+0.30 points the rest of the time" in v["bar"] and "-4.50 points" in v["bar"]
    assert v["numbers"]["coin_days_falls_all_boxes"] == 6


def test_a_box_the_portfolio_never_had_has_no_loss_and_no_share():
    p = {"portfolio": "P", "coin_days_falls": 6, "coin_days_rest": 6, "boxes": {}}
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
