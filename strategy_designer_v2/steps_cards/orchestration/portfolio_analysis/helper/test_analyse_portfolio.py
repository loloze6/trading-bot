"""The portfolio's analysis (analyse_portfolio.py) on hand-made records: contributions add up to the portfolio's daily
returns and fall in the box of the position held at the previous close; a weak window by step 6's two window checks;
stretches; the ranking; the supply and the direction by target_box's rule."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "combine" / "helper"))
import analyse_portfolio as A  # noqa: E402
from test_update import world, add_book, N  # noqa: E402,F401


def test_contributions_add_up_to_the_portfolio_and_fall_in_a_box(world, monkeypatch):
    a, b = add_book(world, 1), add_book(world, 2)
    rows = {r["key"]: r for r in A.json.loads((world["reg"] / "books.json").read_text())}
    monkeypatch.setattr(A.bx, "DATA", world["data"])
    weights = {a: 0.5, b: 0.25}
    c = A.contributions(weights, rows, world["root"])
    port = A.cb.per_coin(weights, rows, A.up.COMMON)[0].groupby(level="day").mean().dropna()
    assert abs(c.contribution.sum() - port.sum()) < 1e-12
    by_day = c.groupby("day").contribution.sum()
    assert np.allclose(by_day.reindex(port.index).to_numpy(), port.to_numpy())
    assert set(c.group) <= set(A.GROUPS) and A.NO_BOX in set(c.group)              # the first 475 days: no regime
    assert all(g.endswith(" long") for g in set(c.group) - {A.NO_BOX})              # every position is long
    d = pd.read_csv(world["data"] / "kraken_AUSD_1d.csv")                          # the rule, on the coin's own file
    reg = A.bx.R.coin_regime(pd.Series(d.close.to_numpy(), index=pd.to_datetime(d.timestamp))).regime
    row = c[(c.coin == "AUSD") & (c.group != A.NO_BOX)].iloc[0]
    assert row.group == f"{reg[row.day - pd.Timedelta(days=1)]} long"              # the regime at the previous close


def daily(rets):
    """Hand-made daily returns, one list per window."""
    out = []
    for w, r in enumerate(rets, 1):
        for x in r:
            out.append({"day": pd.Timestamp("2020-01-01") + pd.Timedelta(days=len(out)), "ret": x, "w": w})
    return pd.DataFrame(out)


def test_a_weak_window_fails_step_6_s_sharpe_or_calmar_on_the_window():
    rng = np.random.default_rng(1)
    up_ = list(0.002 + 0.005 * rng.standard_normal(120))
    down = list(-0.002 + 0.005 * rng.standard_normal(120))
    flat = [-0.01] * 60 + [0.0105] * 60                         # Sharpe above 0, Calmar under 0.75 (a deep fall)
    d = daily([up_, down, down, up_, flat])
    hold = pd.Series(0.001, index=d.day)
    per = A.periods(d, hold, {"sharpe": 0.0, "calmar": 0.75})
    assert [p["weak"] for p in per] == [False, True, True, False, True]
    assert [p["stretch"] for p in per] == ["", 1, 1, "", 2]                       # two windows in a row: one stretch
    f = per[4]
    assert f["sharpe"] > 0 and f["calmar"] <= 0.75 and f["sharpe_passes"] and not f["calmar_passes"]
    assert abs(f["return"] - (np.prod(1 + np.array(flat)) - 1)) < 1e-12 and abs(f["gap"] - (f["return"] - sum(flat))) < 1e-12
    r = A.ranked(per)
    assert [p["window"] for p in r][:3] in ([2, 3, 5], [3, 2, 5]) and r[-1]["window"] in (1, 4)


def test_the_supply_counts_ideas_named_exactly():
    cat = lambda s, h: {"source_of_return": s, "horizon": h}
    tried = [{"regime": "falling calm", "side": "long", "verdict": "confirmed", "category": cat("trend", "days")},
             {"regime": "falling calm", "side": "both", "verdict": "no effect", "category": cat("reversal", "days")},
             {"regime": "falling calm", "side": None, "verdict": "confirmed", "category": cat("trend", "days")}]
    paying = [{"key": "k1", "named": "falling calm", "side": "long", "category": cat("trend + seasonality", "days")},
              {"key": "k2", "named": "rising calm", "side": "long", "category": cat("trend", "weeks")}]
    sup = A.supply(tried, paying, {"k1"})
    cell = lambda b, q, v: next(r for r in sup if r["box"] == b and r["question"] == q and r["value"] == v)
    assert cell("falling calm long", "source_of_return", "trend") == {"box": "falling calm long", "question": "source_of_return",
                                                                      "value": "trend", "tried": 1, "confirmed": 1, "paying": 1, "in_portfolio": 1}
    assert cell("falling calm long", "source_of_return", "reversal")["tried"] == 1        # tried and failed
    assert cell("falling calm short", "source_of_return", "reversal")["tried"] == 1       # a "both" idea counts on each side
    assert cell("falling calm long", "source_of_return", "carry")["tried"] == 0           # empty


# --- the direction by the money (common/direction.md, 2026-12-02) ---------------------------------------------------

DAY = pd.Timestamp("2021-01-01")


def hand_portfolio(rows):
    """A hand-made portfolio: rows (coin, day offset, window, regime at the previous close, the coin's return, [(book,
    weight x its return, side or None, source, horizon)]). Returns (hcd, c) as the analysis builds them."""
    hcd, c = [], []
    for coin, k, w, regime, hold, books in rows:
        day = DAY + pd.Timedelta(days=k)
        hcd.append({"coin": coin, "day": day, "hold": hold, "regime": regime, "w": w})
        for key, wr, side, src, hor in books:
            g = A.NO_BOX if regime is None else (A.NO_POSITION if side is None else f"{regime} {side}")
            c.append({"key": key, "coin": coin, "day": day, "w": w, "group": g, "wr": wr, "regime": regime,
                      "source_of_return": src, "horizon": hor})
    c = pd.DataFrame(c)
    c["contribution"] = c.wr / c.day.map(c.groupby("day").coin.nunique())
    return pd.DataFrame(hcd), c


def test_need_is_a_full_position_on_the_portfolio_s_coin_days_in_the_box_and_supply_what_it_took():
    hcd, c = hand_portfolio([
        # day 0: two coins (N = 2); A falls 10 % in falling calm, the book short there took +0.05 (half weight)
        ("A", 0, 1, "falling calm", -0.10, [("k1", 0.05, "short", "trend", "days")]),
        ("B", 0, 1, "rising calm", 0.04, [("k1", 0.02, "long", "trend", "days")]),
        # day 1: one coin; A falls 4 % in falling calm; a book naming no market, long, lost 0.01; no box day ignored
        ("A", 1, 2, "falling calm", -0.04, [("k2", -0.01, "long", "reversal", "weeks")]),
        ("A", 2, 2, None, -0.50, [("k2", -0.20, "long", "reversal", "weeks")]),
        # window 3: not read
        ("A", 3, 3, "falling calm", 0.30, [("k1", 0.10, "long", "trend", "days")]),
    ])
    need, sup, take = A.money(hcd, c, [1, 2])
    # need: holding / N, in points, signed by the side: (-0.10 / 2 + -0.04 / 1) = -0.09 -> long -9, short +9
    assert abs(need[("falling calm", "long")] + 9.0) < 1e-9 and abs(need[("falling calm", "short")] - 9.0) < 1e-9
    assert abs(need[("rising calm", "long")] - 2.0) < 1e-9 and need[("choppy calm", "long")] == 0.0
    # supply: the contributions in the box, every strategy (k2 names no market, still counted): short +2.5, long -1
    assert abs(sup[("falling calm", "short")] - 2.5) < 1e-9 and abs(sup[("falling calm", "long")] + 1.0) < 1e-9
    assert abs(take[("falling calm", "short")]["source_of_return"]["trend"] - 2.5) < 1e-9
    assert take[("falling calm", "short")]["source_of_return"]["reversal"] == 0.0
    d = A.direction(need, sup, take, {"read_on": "the weak windows"}, [])
    assert (d["regime"], d["side"]) == ("falling calm", "short")            # +9 - 2.5 = +6.5, the most money left
    assert d["table"][0]["score"] == 6.5 and d["table"][0]["need"] == 9.0 and d["table"][0]["supply"] == 2.5
    # the kinds: the box's need minus what the strategies of that kind took there; every untaken value ties at +9
    src = d["kinds"]["source_of_return"]
    assert src["score"] == 9.0 and "trend" not in src["values"] and "reversal" in src["values"]
    assert A.IC.NO_SOURCE not in src["values"]
    assert set(d["kinds"]["horizon"]["values"]) == set(A.IC.HORIZONS) - {"days"}


def test_the_money_rule_ties_and_the_all_negative_case():
    need = {(p, s): 0.0 for p in A.REGIMES for s in A.SIDES}
    need.update({("rising calm", "short"): 5.0, ("rising calm", "long"): -5.0,
                 ("choppy calm", "long"): 4.0, ("choppy calm", "short"): -4.0})
    sup = {("choppy calm", "long"): -1.0}                                   # the portfolio lost 1 there: 5 left
    m = A.TB.by_money(need, sup)
    assert m["box"] == ("rising calm", "short")                              # 5 = 5: the larger need wins
    assert [(r["regime"], r["side"], r["score"]) for r in m["table"][:2]] == [("rising calm", "short", 5.0), ("choppy calm", "long", 5.0)]
    m = A.TB.by_money({("falling calm", "long"): 3.0, ("rising calm", "long"): 3.0}, {})
    assert m["box"] == ("rising calm", "long")                               # equal need too: the map's order
    m = A.TB.by_money({("falling calm", "short"): 3.0, ("falling calm", "long"): -3.0}, {("falling calm", "short"): 3.0})
    assert m["box"] is None and m["table"][0]["score"] == 0.0               # nothing left anywhere: no box
    d = A.direction({("falling calm", "short"): 3.0}, {("falling calm", "short"): 4.0}, {}, {"read_on": "x"}, [])
    assert d["regime"] is None and d["kinds"] == {} and "0 or less" in d["none"]
    assert A.box_or_none(d) == "none" and "No box recommended" in "\n".join(A.direction_text(d, None))


def test_the_need_is_split_by_its_label_s_later_verdict_beside_the_score():
    """need_by_label (common/direction.md): each box's need, split by whether the label it was read under held or was
    late; the parts add up to the need; the score is not touched (money's need unchanged)."""
    days = pd.date_range("2020-01-01", periods=4, freq="D")
    hcd = pd.DataFrame({"coin": ["A", "B", "A", "B"], "day": [days[0], days[0], days[1], days[1]],
                        "hold": [0.02, -0.01, 0.03, 0.01], "regime": ["falling calm"] * 3 + ["rising calm"], "w": 1,
                        "hindsight_trend": ["held", "late", "late", "held"], "hindsight_agitation": ["held"] * 4,
                        "hindsight_regime": ["held", "late", "late", "held"]})
    c = pd.DataFrame({"coin": ["A", "B", "A", "B"], "day": hcd.day, "w": 1, "group": "no box", "contribution": 0.0,
                      "source_of_return": "trend", "horizon": "days"})
    nb = A.need_by_label(hcd, c, [1])
    need, _, _ = A.money(hcd, c, [1])
    for box, parts in nb.items():
        p, s = box.rsplit(" ", 1)
        for el in ("trend", "agitation", "regime"):
            assert abs(sum(parts[el].values()) - need[(p, s)]) < 1e-9
    assert nb["falling calm long"]["trend"] == {"held": 1.0, "late": 1.0, "undetermined": 0.0}      # 100 x 0.02 / 2 coins
    assert nb["falling calm short"]["trend"] == {"held": -1.0, "late": -1.0, "undetermined": 0.0}
    assert nb["rising calm long"]["regime"]["held"] == 0.5
