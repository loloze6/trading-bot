"""Tests of the why step (card: ../card.md) on small frames whose answer is known."""
import gzip
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chain as C  # noqa: E402
import decisions as D  # noqa: E402
import why as W  # noqa: E402


def toy(n_days=400, seed=0, step_aside=False, hold=False, costs=0.0):
    """Two strategies on three coins. 'a' is long a fixed share of the time whatever follows (or steps aside before the
    market's falls when step_aside); 'b' is flat. The market's move drives every coin."""
    rng = np.random.default_rng(seed)
    days = pd.date_range("2016-01-02", periods=n_days, freq="D")
    rows = []
    market = rng.normal(0.002, 0.03, n_days)
    for c in ("AAA", "BBB", "CCC"):
        move = market + rng.normal(0, 0.01, n_days)
        for s in ("a", "b"):
            pos = np.where(rng.random(n_days) < 0.5, 1.0, 0.0) if s == "a" else np.zeros(n_days)
            if s == "a" and step_aside:
                pos = np.where(market < -0.02, 0.0, pos)
            sig = pos * (0.0 if hold else 1.0)
            hld = pos - sig
            rest = -costs * np.abs(pos)
            rows.append(pd.DataFrame({"day": days, "coin": c, "short": s, "strategy": s, "move": move, "pos": pos,
                                      "signal": sig, "hold": hld, "gate": 0.0, "c:comp": sig, "rest": rest,
                                      "ret": pos * move + rest, "weight": 1.0}))
    x = pd.concat(rows, ignore_index=True)
    x["scale"] = 1.0 / 3
    x["value"] = x.scale * x.ret
    x["market"] = x.day.map(x.drop_duplicates(["day", "coin"]).groupby("day").move.mean())
    usual = x.drop_duplicates(["day", "coin"]).assign(a=lambda t: t.move.abs()).groupby("coin").a.median()
    x["move_vs_usual"] = x.move / x.coin.map(usual)
    return x


def test_the_terms_of_level_1_add_up_to_the_result():
    x = toy()
    l1 = C.level1(x)
    for r in l1["by_market"]:
        assert abs(r["side"] + r["coins chosen"] + r["costs and within-day"] - r["points"]) < 0.02
    assert "fell hard" in l1["costly"] and "rose hard" in l1["opposite"]


def test_the_loss_by_part_adds_up_to_the_loss_in_the_costly_moves():
    x = toy(hold=True, costs=0.001)
    l1 = C.level1(x)
    for r in C.parts_of_loss(x, l1["costly"]):
        parts = sum(v for k, v in r.items() if k not in ("strategy", "points"))
        assert abs(parts - r["points"]) < 0.02


def test_a_strategy_that_holds_whatever_follows_does_not_tell_the_moves_apart():
    x = toy()
    l1 = C.level1(x)
    a = next(r for r in C.level2(x, l1["costly"], l1["opposite"]) if r["strategy"] == "a")
    assert not C.tells_apart(a["t"]) and 0.8 < a["ratio"] < 1.25


def test_a_strategy_that_steps_aside_before_falls_tells_them_apart():
    x = toy(step_aside=True)
    l1 = C.level1(x)
    a = next(r for r in C.level2(x, l1["costly"], l1["opposite"]) if r["strategy"] == "a")
    assert C.tells_apart(a["t"]) and a["ratio"] < 0.8


def test_each_why_repeats_the_previous_because_word_for_word():
    x = toy(hold=True)
    chain = W.build(x, ELEMENTS)
    for prev, nxt in zip(chain, chain[1:]):
        assert nxt["why"] == f'Why "{prev["claim"]}"?'


def test_nothing_is_filtered_every_strategy_is_in_the_measures():
    chain = W.build(toy(hold=True), ELEMENTS)
    assert {r["strategy"] for r in chain[2]["measures"]["every strategy"]} == {"a", "b"}


def test_the_exposure_by_kind_adds_up_to_the_exposure():
    x = toy(hold=True)
    l1 = C.level1(x)
    ek = C.exposure_by_kind(x, l1["costly"], l1["opposite"])
    shares = [ek[k]["share of the exposure before the costly moves"] for k in ("signals", "holding periods", "the trade gate")]
    assert abs(sum(shares) - 1.0) < 0.02


ELEMENTS = {"a": {"components": {"comp": {"class": "SomeComponent", "params": {}, "acts in": "every market"}},
                   "holding_bars": 5, "bar": "1d", "id": "000-01_some-idea_1d"},
            "b": {"components": {}, "holding_bars": None, "bar": "1d", "id": "000-02_other_1d"}}


def test_the_chain_stops_at_level_3_on_an_element_of_the_config():
    chain = W.build(toy(hold=True), ELEMENTS)
    assert len(chain) == 3 and chain[0]["term"] == "side"
    assert "held by holding periods" in chain[2]["claim"]           # toy: every position is a holding period's
    assert "config" in chain[2]["stop"]


def test_a_loss_carried_by_costs_stops_at_level_1_as_a_hypothesis():
    x = toy(costs=0.05)
    chain = W.build(x, {"a": {"components": {}, "id": "a"}, "b": {"components": {}, "id": "b"}})
    assert chain[0]["claim"].startswith("its costs") and "hypothesis" in chain[0]["stop"]


def test_the_halves_keep_the_groups_of_the_whole():
    x = C.with_groups(toy(n_days=1500))
    l1 = C.level1(x)
    h = C.by_half(x, l1["costly"], l1["opposite"], "market", "a")
    assert set(h) == {"2016-2018", "2019-2021"} and all(v is not None for v in h.values())


def test_daily_splits_the_position_into_parts_that_add_up(tmp_path):
    """A record of two days: the parts (signal by component, hold, gate) add up to the position held into the day."""
    d = tmp_path / "toy" / "000-01_toy_1d" / "AAAUSD" / "w1"
    d.mkdir(parents=True)
    bars = pd.DataFrame({
        "timestamp": ["2016-01-01T00:00:00Z", "2016-01-02T00:00:00Z", "2016-01-03T00:00:00Z"],
        "close": [100.0, 102.0, 101.0], "forecast": [10.0, 4.0, 0.0],
        "postRebalance_current_allocation": [0.8, 0.8, 0.0], "postRebalance_total_value": [1000.0, 1016.0, 1008.0],
        "sizing_target_allocation": [0.5, 0.2, 0.0], "holding_target_allocation": [0.8, 0.8, 0.0], "regime": ["unknown"] * 3,
        "debug_info.components.x.weighted_contribution": [6.0, 4.0, 0.0],
        "debug_info.components.y.weighted_contribution": [4.0, 0.0, 0.0]})
    with gzip.open(d / "bars.csv.gz", "wt") as fh:
        bars.to_csv(fh, index=False)
    r = D.daily("000-01_toy_1d", ["AAA"], root=tmp_path)
    assert len(r) == 2
    assert np.allclose(r.signal + r["hold"] + r.gate, r.pos)
    assert np.allclose(r["c:x"] + r["c:y"], r.signal)
    first = r.iloc[0]                                  # held into 2016-01-02: the 2016-01-01 decision
    assert first.pos == 0.8 and first.signal == 0.5 and abs(first["hold"] - 0.3) < 1e-12 and first["c:x"] == 0.3


def test_components_add_up_to_the_signal_when_the_forecast_is_capped(tmp_path):
    """The contributions add up to the forecast before its cap of 20: each component's part is its share of their sum."""
    d = tmp_path / "toy" / "000-02_toy_1d" / "AAAUSD" / "w1"
    d.mkdir(parents=True)
    bars = pd.DataFrame({
        "timestamp": ["2016-01-01T00:00:00Z", "2016-01-02T00:00:00Z"], "close": [100.0, 101.0], "forecast": [20.0, 0.0],
        "postRebalance_current_allocation": [1.5, 0.0], "postRebalance_total_value": [1000.0, 1015.0],
        "sizing_target_allocation": [1.5, 0.0], "regime": ["unknown"] * 2,
        "debug_info.components.x.weighted_contribution": [30.0, 0.0],
        "debug_info.components.y.weighted_contribution": [10.0, 0.0]})
    with gzip.open(d / "bars.csv.gz", "wt") as fh:
        bars.to_csv(fh, index=False)
    r = D.daily("000-02_toy_1d", ["AAA"], root=tmp_path).iloc[0]
    assert abs(r["c:x"] - 1.125) < 1e-12 and abs(r["c:y"] - 0.375) < 1e-12 and abs(r["c:x"] + r["c:y"] - r.signal) < 1e-12


def test_the_coin_level_names_the_coins_that_carry_the_loss():
    """Coin AAA falls twice as far as the others when the market falls, and its 'follow' characteristic is low:
    the level names 'coins moving on their own'; every characteristic's split adds up to the position's points."""
    import coin_traits as K
    x = toy(n_days=600, seed=3)
    fall = x.market < -0.01
    a = (x.coin == "AAA") & fall
    x.loc[a, "move"] = 2 * x.loc[a, "move"]
    usual = x.drop_duplicates(["day", "coin"]).assign(m=lambda t: t.move.abs()).groupby("coin").m.median()
    x["move_vs_usual"] = x.move / x.coin.map(usual)
    for col in ("swing", "continuation", "volume", "age"):
        x[col] = np.random.default_rng(1).normal(size=len(x))
    x["follow"] = x.coin.map({"AAA": 0.1, "BBB": 0.6, "CCC": 0.9})
    x["box_regime"] = "rising calm"
    x = K.with_groups(x)
    cases = C.groups(x, "market").isin(["fell hard", "fell"])
    table, found = K.level(x, cases)
    total = 100 * float((x.scale * x.pos * x.move)[cases].sum())
    for rows in table.values():
        assert abs(sum(r["points"] for r in rows) - total) < 0.5
    assert found and found[0]["characteristic"] == "how closely it follows the market"
    assert K.phrase(found[0]) == "coins moving on their own"
