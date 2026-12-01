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


def test_the_supply_and_the_direction_follow_target_box_s_rule():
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
    shares = {p: 0.1 for p in A.REGIMES}
    shares["falling calm"] = 0.4
    d = A.direction(shares, paying, {"read_on": "the weak windows"}, sup)
    assert (d["regime"], d["side"]) == ("falling calm", "short")       # 0.4 / (1 + 0) beats 0.4 / (1 + 1) on the long side
    assert "trend" in d["kinds"]["source_of_return"]["values"] and "carry" in d["kinds"]["source_of_return"]["values"]
    assert A.IC.NO_SOURCE not in d["kinds"]["source_of_return"]["values"]
    long_ = A.direction({**shares, "falling calm": 0.4}, paying[1:], {}, A.supply(tried, paying[1:], set()))
    assert (long_["regime"], long_["side"]) == ("falling calm", "long")    # nothing named: the tie goes to the map's order
