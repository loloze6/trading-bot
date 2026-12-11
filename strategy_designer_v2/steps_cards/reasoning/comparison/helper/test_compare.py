"""comparison's tests on hand-made records (seconds): each split, baseline and test against numbers computed by hand;
the same specification gives the same result; an invalid value is refused with its allowed values."""
import json
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

import compare as C

D = pd.Timestamp


@pytest.fixture(autouse=True, scope="module")
def leave_imports_as_found():
    """common/portfolio_book.py puts live_preparation's helper first on sys.path when imported (the fall tests import
    it): restored after this module, so a later test's `import backtest` finds what it found before."""
    import sys
    path, mods = list(sys.path), set(sys.modules)
    yield
    sys.path[:] = path
    for m in set(sys.modules) - mods:
        if m in ("backtest", "coin_choice", "portfolio_book", "combine", "sizing", "coins"):
            del sys.modules[m]


def records():
    """Two coins (A old, B new), two strategies, four days across 2022-01-01, two windows."""
    rows = [  # day, coin, strategy, part, position, side
        ("2021-12-30", "A", "s1", 0.01, 0.5, "long"), ("2021-12-30", "A", "s2", -0.02, 0.5, "long"),
        ("2021-12-31", "A", "s1", 0.02, 0.5, "long"), ("2021-12-31", "B", "s2", -0.01, 0.25, "short"),
        ("2022-01-01", "A", "s1", -0.03, 0.5, "long"), ("2022-01-01", "B", "s2", 0.01, 0.25, "short"),
        ("2022-01-02", "A", "s1", 0.01, 0.0, "flat"), ("2022-01-02", "B", "s2", 0.02, 0.25, "short")]
    obs = pd.DataFrame(rows, columns=["day", "coin", "strategy", "value", "position", "side"])
    obs["day"] = pd.to_datetime(obs.day)
    hold = pd.Series([0.05, 0.01, -0.02, -0.04, 0.03, 0.0, -0.01],
                     index=pd.MultiIndex.from_tuples([(D("2021-12-30"), "A"), (D("2021-12-31"), "A"),
                                                      (D("2021-12-31"), "B"), (D("2022-01-01"), "A"),
                                                      (D("2022-01-01"), "B"), (D("2022-01-02"), "A"),
                                                      (D("2022-01-02"), "B")], names=["day", "coin"]))
    days = pd.to_datetime(["2021-12-30", "2021-12-31", "2022-01-01", "2022-01-02"])
    mreg = pd.DataFrame({"trend": ["rising", "rising", "falling", "unknown"], "agitation": ["calm"] * 4,
                         "regime": ["rising calm", "rising calm", "falling calm", "unknown"]}, index=days)
    creg = obs[["day", "coin"]].drop_duplicates().assign(trend=lambda d: np.where(d.coin == "A", "choppy", "falling"),
                                                         agitation="agitated")
    creg["regime"] = creg.trend + " agitated"
    data = SimpleNamespace(hold=hold, windows=[(1, D("2021-12-30"), D("2021-12-31")), (2, D("2022-01-01"), D("2022-01-02"))],
                           market_regime=mreg, coin_regime=creg, sources={"s1": ["trend"], "s2": ["trend", "reversal"]},
                           old={"A"}, checks={}, portfolio_day=obs.groupby("day").value.sum())
    return obs, data


def run(spec, subject_obs=None):
    obs, data = records()
    s = C.read_spec(spec)
    o = subject_obs if subject_obs is not None else obs.assign(member="portfolio" if s["subject"] == "portfolio" else obs.strategy)
    return C.compare(s, o, data)


def rows(res, table="all"):
    return res["tables"][table]["rows"]


def one(res, **where):
    hit = [r for r in rows(res) if all(r.get(k) == v for k, v in where.items())]
    assert len(hit) == 1, (where, hit)
    return hit[0]


# ---- splits ------------------------------------------------------------------------------------------------------
def test_portfolio_mean_by_period():
    r = run({"subject": "portfolio", "measure": "mean", "split": ["period"]})
    # daily sums: -0.01, +0.01 before; -0.02, +0.03 from
    assert one(r, period="before")["measure"] == pytest.approx(0.0)
    assert one(r, period="from")["measure"] == pytest.approx(0.005)
    assert one(r, period="from")["days"] == 2 and one(r, period="from")["episodes"] == 1


@pytest.mark.parametrize("dim, cell, member, value", [
    ("year", "2021", "s2", -0.015), ("window", "w2", "s1", -0.01), ("market", "up", "s1", 0.015),
    ("market", "down", "s2", 0.015), ("market_regime.trend", "falling", "s1", -0.03),
    ("market_regime", "unknown", "s2", 0.02), ("coin_regime.trend", "falling", "s2", 0.00666667),
    ("coin_regime", "choppy agitated", "s2", -0.02), ("strategy", "s1", "s1", 0.0025), ("coin", "B", "s2", 0.00666667),
    ("side", "short", "s2", 0.00666667), ("side", "flat", "s1", 0.01), ("source_of_return", "reversal", "s2", 0.0),
    ("source_of_return", "trend", "s1", 0.0025)])
def test_each_split_strategies_mean(dim, cell, member, value):
    r = run({"subject": "strategies", "measure": "mean", "split": [dim]})
    assert one(r, **{dim: cell, "member": member})["measure"] == pytest.approx(value, abs=1e-8)


def test_market_is_the_windows_holding_return():
    # window 1: holding days 0.05, (0.01 - 0.02) / 2 -> up; window 2: (-0.04 + 0.03) / 2, (0 - 0.01) / 2 -> down
    r = run({"subject": "portfolio", "measure": "mean", "split": ["market"]})
    assert [x["market"] for x in rows(r)] == ["down", "up"]


def test_fall_split_and_two_dimensions():
    r = run({"subject": "portfolio", "measure": "return", "split": ["fall", "period"]})
    # equity 0.99, 0.9999, 0.979902, 1.009299, its peak read from the first day (portfolio_book.falls): one fall,
    # 2022-01-01 (peak 2021-12-31); every other day outside
    assert [(f["peak"], f["trough"]) for f in r["tables"]["all"]["falls"]] == [("2021-12-31", "2022-01-01")]
    assert one(r, fall="fall 1", period="from")["measure"] == pytest.approx(-0.02)
    assert one(r, fall="outside", period="before")["measure"] == pytest.approx(0.99 * 1.01 - 1)
    assert one(r, fall="outside", period="from")["measure"] == pytest.approx(0.03)


# ---- measures ----------------------------------------------------------------------------------------------------
def test_share_of_losses_and_positions():
    r = run({"subject": "strategies", "measure": "share_of_losses", "split": ["window"]})
    # w1: s1 +0.03, s2 -0.03 -> s2 carries all losses; positions s1 1.0, s2 0.75
    assert one(r, window="w1", member="s2")["measure"] == 1.0 and one(r, window="w1", member="s1")["measure"] == 0.0
    assert one(r, window="w1", member="s2")["share_of_positions"] == pytest.approx(0.75 / 1.75)


def test_day_measures():
    x = pd.Series([0.01, -0.02, 0.03], index=pd.date_range("2020-01-01", periods=3))
    eq = np.cumprod([1.01, 0.98, 1.03])
    assert C.day_measure(x, "return") == pytest.approx(eq[-1] - 1)
    assert C.day_measure(x, "worst_fall") == pytest.approx(0.02)
    assert C.day_measure(x, "sharpe") == pytest.approx(x.mean() / x.std() * np.sqrt(365))
    assert C.day_measure(x, "calmar") == pytest.approx((eq[-1] ** (365 / 3) - 1) / 0.02)
    assert C.day_measure(x.iloc[:1], "sharpe") is None


# ---- baselines and tests -----------------------------------------------------------------------------------------
def test_holding_baseline_and_difference_test():
    r = run({"subject": "portfolio", "measure": "mean", "split": ["window"], "baseline": "holding", "test": "difference"})
    w1 = one(r, window="w1")
    assert w1["baseline"] == pytest.approx((0.05 + (0.01 - 0.02) / 2) / 2)
    t = r["tables"]["all"]["tests"][0]
    assert t["window"] == "w1" and t["difference"] == pytest.approx(w1["difference"]) and t["n"] == 2


def test_other_part_and_sign_across():
    r = run({"subject": "strategies", "measure": "mean", "baseline": "other_part", "test": "sign_across"})
    assert one(r, member="s1")["measure"] == pytest.approx(-0.01) and one(r, member="s1")["baseline"] == pytest.approx(0.015)
    assert one(r, member="s2")["measure"] == pytest.approx(0.015) and one(r, member="s2")["baseline"] == pytest.approx(-0.015)
    assert r["tables"]["all"]["tests"] == [{"lower": 1, "higher": 1, "ties": 0, "higher_share": 0.5, "p": 1.0, "members": 2}]


def test_sign_test_and_clustered_difference():
    assert C.sign_test(16, 1) == pytest.approx(0.000274658, rel=1e-4)   # EXPIRY_17: 16 of 17, p 0.0003
    assert C.sign_test(0, 0) == 1.0
    y, x, g = [1.0, 2.0, 3.0, 5.0], [0, 0, 1, 1], ["a", "b", "a", "b"]
    diff, t = C.clustered_diff(y, x, g)
    assert diff == pytest.approx(2.5)


def test_difference_without_baseline_is_the_cell_against_the_rest():
    r = run({"subject": "portfolio", "measure": "mean", "split": ["period"], "test": "difference"})
    t = [x for x in r["tables"]["all"]["tests"] if x["period"] == "from"][0]
    assert t["difference"] == pytest.approx(0.005 - 0.0)


def trades():
    t = pd.DataFrame({"day": pd.to_datetime(["2021-12-30", "2021-12-31", "2022-01-01", "2022-01-02"]),
                      "coin": ["A", "A", "B", "B"], "strategy": ["s1", "s1", "s1", "s1"], "side": ["long", "long", "short", "long"],
                      "realised": [1.0, -1.0, 2.0, 0.5], "best_gain": [2.0, -0.5, 4.0, 1.0], "bars_held": [1, 2, 4, 7],
                      "pl_realised": [0.0, 0.0, 1.0, 1.0], "pl_best_gain": [1.0, 1.0, 1.0, 2.0]})
    return t.assign(member=t.strategy + " " + t.side)


def test_trades_kept_random_entry_and_sign():
    r = run({"subject": "trades", "measure": "kept", "split": ["period"], "baseline": "random_entry", "test": "sign_across"},
            trades())
    b = one(r, period="before", member="s1 long")
    assert b["measure"] == pytest.approx(0.0 / 2.0) and b["baseline"] == pytest.approx(0.0 / 2.0) and b["trades"] == 2
    f = one(r, period="from", member="s1 short")
    assert f["measure"] == pytest.approx(0.5) and f["baseline"] == pytest.approx(1.0)
    g = one(r, period="from", member="s1 long")
    assert g["measure"] == pytest.approx(0.5) and g["baseline"] == pytest.approx(0.5)
    tests = {x["period"]: x for x in r["tables"]["all"]["tests"]}
    assert (tests["from"]["lower"], tests["from"]["higher"], tests["from"]["ties"]) == (1, 0, 1)


def test_trades_best_gain_other_part_and_mean():
    r = run({"subject": "trades", "measure": "best_gain", "baseline": "other_part", "filter": {"sides": "long"}}, trades())
    assert one(r, member="s1 long")["measure"] == pytest.approx(1.0) and one(r, member="s1 long")["baseline"] == pytest.approx(0.75)
    r = run({"subject": "trades", "measure": "mean", "split": ["coin"]}, trades())
    assert one(r, coin="B", member="s1 short")["measure"] == pytest.approx(2.0)


def test_best_close_and_random_entry_are_seeded():
    ts = pd.date_range("2021-01-01", periods=30, freq="D")
    px = pd.DataFrame({"timestamp": ts, "close": np.linspace(100, 129, 30)})
    t = pd.DataFrame({"entry_time": [ts[2]], "exit_time": [ts[5]], "entry_price": [102.0], "direction": ["long"]})
    best, held = C.best_close(t, px)
    assert best[0] == pytest.approx(100 * (105 / 102 - 1)) and held[0] == 3
    t["bars_held"] = held
    bounds = (np.array([ts[0].to_datetime64()]), np.array([(ts[-1] + pd.Timedelta("1D")).to_datetime64()]))
    a = C.random_entry(t, px, bounds, np.random.default_rng(0))
    b = C.random_entry(t, px, bounds, np.random.default_rng(0))
    assert np.array_equal(a, b) and a[0, 1] >= a[0, 0]


# ---- filters, parts, expected --------------------------------------------------------------------------------------
def test_filters():
    r = run({"subject": "strategies", "measure": "mean", "filter": {"coins": "old"}})
    assert [x["member"] for x in rows(r)] == ["s1", "s2"] and one(r, member="s2")["days"] == 1
    r = run({"subject": "strategies", "measure": "mean", "filter": {"sides": "short"}})
    assert [x["member"] for x in rows(r)] == ["s2"]


def test_parts_choose_and_judge():
    r = run({"subject": "portfolio", "measure": "mean",
             "parts": {"choose": ["2021-12-30", "2021-12-31"], "judge": ["2022-01-01", "2022-01-02"]}})
    assert set(r["tables"]) == {"choose", "judge"}
    assert rows(r, "judge")[0]["measure"] == pytest.approx(0.005)


def test_expected_outcomes_read_by_rule():
    expected = [
        {"outcome": "rises from 2022", "when": [{"where": {"period": "from"}, "column": "measure", "op": ">", "value": 0},
                                                {"where": {"period": "from"}, "column": "days", "op": "==", "value": 2}]},
        {"outcome": "no such cell", "when": [{"where": {"period": "never"}, "column": "measure", "op": "within", "value": [0, 1]}]},
        {"outcome": "no condition"}]
    r = run({"subject": "portfolio", "measure": "mean", "split": ["period"], "expected": expected})
    assert "expected" not in r and "expected" not in r["spec"]          # the plan's; ignored by the tool
    e = C.read_expected(expected, r["tables"])                          # read by validation/check_expected.py
    assert [o["met"] for o in e] == [True, False, None]
    assert e[0]["conditions"][0]["actual"] == pytest.approx(0.005)


# ---- same specification, same file; invalid values refused -------------------------------------------------------
def test_same_spec_same_result():
    spec = {"subject": "strategies", "measure": "sharpe", "split": ["window", "side"], "baseline": "holding", "test": "difference"}
    assert json.dumps(run(spec), default=str) == json.dumps(run(spec), default=str)


@pytest.mark.parametrize("spec, says", [
    ({"subject": "coins", "measure": "mean"}, "allowed: portfolio, strategies, trades"),
    ({"subject": "portfolio", "measure": "kept"}, "allowed: mean, sharpe, correlation, calmar, worst_fall, return, share_of_losses"),
    ({"subject": "trades", "measure": "sharpe"}, "allowed: mean, best_gain, kept"),
    ({"subject": "portfolio", "measure": "mean", "split": ["weekday"]}, "allowed: period, year, window"),
    ({"subject": "portfolio", "measure": "mean", "split": ["year", "coin", "side"]}, "none, one or two"),
    ({"subject": "portfolio", "measure": "mean", "baseline": "random_entry"}, "allowed: none, holding, other_part"),
    ({"subject": "portfolio", "measure": "mean", "test": "t"}, "allowed: none, sign_across, difference"),
    ({"subject": "portfolio", "measure": "mean", "filter": {"coins": "new"}}, "allowed: all, old"),
    ({"subject": "portfolio", "measure": "mean", "filter": {"sides": "flat"}}, "allowed: all, long, short"),
    ({"subject": "portfolio", "measure": "mean", "parts": "half"}, "allowed: \"all\""),
    ({"subject": "portfolio", "measure": "mean", "colour": "red"}, "allowed: subject, portfolio, measure"),
    ({"subject": "portfolio", "measure": "mean", "period_split": "soon"}, "allowed: a date"),
    ({"subject": "portfolio", "measure": "mean", "split": ["bars_held"]}, "invalid split for portfolio 'bars_held'"),
    ({"subject": "portfolio", "measure": "mean", "filter": {"period": "2022"}}, "allowed: all, before, from"),
])
def test_invalid_values_refused_with_allowed_list(spec, says):
    with pytest.raises(C.Invalid, match=None) as e:
        C.read_spec(spec)
    assert says in str(e.value)


def test_main_refuses_before_reading_records(tmp_path, capsys):
    f = tmp_path / "spec.json"
    f.write_text(json.dumps({"subject": "portfolio", "measure": "median"}))
    assert C.main([str(f), "--out", str(tmp_path / "out.json")]) == 2
    assert "allowed: mean" in capsys.readouterr().err and not (tmp_path / "out.json").exists()


# ---- additions of 2026-12-10 (common/comparison.md: coin_age, bars_held, filter period, correlation) ----------------
def test_coin_age_split():
    r = run({"subject": "strategies", "measure": "mean", "split": ["coin_age"]})
    assert one(r, coin_age="old", member="s2")["measure"] == pytest.approx(-0.02)
    assert one(r, coin_age="new", member="s2")["measure"] == pytest.approx(0.02 / 3)


def test_bars_held_split():
    r = run({"subject": "trades", "measure": "mean", "split": ["bars_held"]}, trades())
    assert [x["bars_held"] for x in rows(r)] == ["1", "2", "3 to 5", "6 or more"]
    assert one(r, bars_held="3 to 5", member="s1 short")["measure"] == pytest.approx(2.0)


def test_period_filter():
    assert rows(run({"subject": "portfolio", "measure": "mean", "filter": {"period": "before"}}))[0]["measure"] == pytest.approx(0.0)
    assert rows(run({"subject": "portfolio", "measure": "mean", "filter": {"period": "from"}}))[0]["days"] == 2


def test_correlation_with_the_subject_and_with_holding():
    port = np.array([-0.01, 0.01, -0.02, 0.03])
    r = run({"subject": "strategies", "measure": "correlation", "split": ["strategy"]})
    s1 = np.array([0.01, 0.02, -0.03, 0.01])          # with the portfolio's day, not with itself (strategy names no days)
    assert one(r, strategy="s1", member="s1")["measure"] == pytest.approx(np.corrcoef(s1, port)[0, 1])
    r = run({"subject": "portfolio", "measure": "correlation", "baseline": "holding"})
    hold = np.array([0.05, -0.005, -0.005, -0.005])
    assert rows(r)[0]["measure"] == pytest.approx(np.corrcoef(port, hold)[0, 1]) and rows(r)[0]["baseline"] is None


def test_share_of_losses_is_taken_on_the_days_split():
    # portfolio by window x coin: each coin's share of the window's losses (not 100 % of its own cell)
    r = run({"subject": "portfolio", "measure": "share_of_losses", "split": ["window", "coin"]})
    assert one(r, window="w1", coin="B")["measure"] == 1.0 and one(r, window="w1", coin="A")["measure"] == 0.0
    assert one(r, window="w1", coin="B")["share_of_positions"] == pytest.approx(0.25 / 1.75)
    assert one(r, window="w2", coin="A")["measure"] == 1.0
    r = run({"subject": "strategies", "measure": "share_of_losses", "baseline": "other_part"})
    assert one(r, member="s1")["measure"] == 1.0 and one(r, member="s1")["baseline"] == 0.0


def test_points_by_box_and_portfolio_day():
    """The gap's measure (common/portfolio_gap.md): points of return added, by the coin's regime at the previous close
    and the side held (box), on the portfolio's days of loss and of gain; the cells sum to the portfolio's points."""
    res = run({"subject": "portfolio", "measure": "points", "split": ["portfolio_day", "box"]})
    rows = {(r["portfolio_day"], r["box"]): r["measure"] for r in res["tables"]["all"]["rows"]}
    assert rows[("loss day", "choppy agitated, long")] == pytest.approx(-4.0)        # 12-30 (0.01 - 0.02), 01-01 (-0.03)
    assert rows[("loss day", "falling agitated, short")] == pytest.approx(1.0)
    assert rows[("gain day", "choppy agitated, flat")] == pytest.approx(1.0)
    assert sum(rows.values()) == pytest.approx(100 * records()[0].value.sum())
    whole = run({"subject": "portfolio", "measure": "points", "split": []})["tables"]["all"]["rows"][0]["measure"]
    assert whole == pytest.approx(100 * records()[0].value.sum())
