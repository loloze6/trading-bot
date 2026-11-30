"""Tests of check_profitability on hand-made records (not market data): the numbers are recomputed here independently,
and the status follows the rule. Run: python -m pytest test_check_profitability.py -q"""
import gzip, json, math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import yaml

import check_profitability as m

RULE = yaml.safe_load((Path(m.__file__).parent / "rule.yaml").read_text())


def write_record(root, books, closes, trades_per_window=5, forced_last=True):
    """books/closes: {coin: [array of daily values per window]}. One bar per day."""
    for coin in books:
        for k, (b, c) in enumerate(zip(books[coin], closes[coin]), 1):
            d = root / coin / f"w{k}"
            d.mkdir(parents=True)
            ts = pd.date_range(f"2001-0{k}-01", periods=len(b), freq="D")
            pd.DataFrame({"timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"), "close": c, "postRebalance_total_value": b,
                          "postRebalance_current_allocation": 1.0}).to_csv(
                d / "bars.csv.gz", index=False, compression="gzip")
            exits = [ts[i].isoformat() for i in range(1, 1 + trades_per_window)]
            if forced_last:
                exits.append(ts[-1].isoformat())
            with gzip.open(d / "trades.json.gz", "wt") as g:
                json.dump([{"exit_time": e} for e in exits], g)


def independent(books, closes):
    """The same definitions, written again without the helper: equal-weight daily returns per window."""
    r, h = [], []
    for k in range(len(next(iter(books.values())))):
        r += list(np.mean([np.diff(books[c][k]) / books[c][k][:-1] for c in books], axis=0))
        h += list(np.mean([np.diff(closes[c][k]) / closes[c][k][:-1] for c in closes], axis=0))
    s = lambda x: np.mean(x) / np.std(x, ddof=1) * math.sqrt(365)
    return np.array(r), np.array(h), s


def test_a_steady_book_is_worth_acting_on(tmp_path):
    rng = np.random.default_rng(1)
    books = {c: [1000 * np.cumprod(1 + 0.002 + rng.normal(0, 0.005, 60)) for _ in range(3)] for c in ("AAA", "BBB")}
    closes = {c: [100 * np.cumprod(1 + rng.normal(0, 0.03, 60)) for _ in range(3)] for c in ("AAA", "BBB")}
    write_record(tmp_path, books, closes)
    rows, facts = m.check(tmp_path, RULE)
    v = {x["measure"]: x["value"] for x in rows}
    r, h, s = independent(books, closes)
    assert v["sharpe_min"] == pytest.approx(s(r))
    assert v["sharpe_vs_hold_min"] == pytest.approx(s(r) - s(h))
    assert facts["mean_daily_return_on_days_in_a_position"] == pytest.approx(r.mean())   # information only (A18)
    assert "avg_daily_return_min" not in v and len(rows) == 5
    assert facts["trades"] == 2 * 3 * 5            # the forced close on each window's last bar is not counted
    assert v["trade_frequency_min"] == pytest.approx(30 / (2 * 3 * 60))
    assert all(x["passed"] for x in rows)


def test_a_losing_book_is_not_worth_acting_on(tmp_path):
    rng = np.random.default_rng(2)
    books = {c: [1000 * np.cumprod(1 - 0.001 + rng.normal(0, 0.01, 60)) for _ in range(3)] for c in ("AAA",)}
    closes = {c: [100 * np.cumprod(1 + rng.normal(0, 0.03, 60)) for _ in range(3)] for c in ("AAA",)}
    write_record(tmp_path, books, closes)
    rows, _ = m.check(tmp_path, RULE)
    passed = {x["measure"]: x["passed"] for x in rows}
    assert not passed["sharpe_min"]


def test_one_bad_window_fails_leave_one_out_and_calmar(tmp_path):
    good = 1000 * np.cumprod(np.full(60, 1.003))
    bad = 1000 * np.cumprod(np.full(60, 0.97))      # one window loses heavily
    up = 1000 * np.cumprod(np.full(60, 1.0005))
    books = {"AAA": [good, bad, up]}
    closes = {"AAA": [up, up, up]}
    write_record(tmp_path, books, closes)
    rows, facts = m.check(tmp_path, RULE)
    v = {x["measure"]: x for x in rows}
    r, _, s = independent(books, closes)
    curve = np.cumprod(1 + r)
    fall = np.max(1 - curve / np.maximum.accumulate(np.concatenate([[1.0], curve]))[1:])
    assert facts["deepest_fall"] == pytest.approx(fall)
    assert not v["calmar_min"]["passed"]
    assert v["leave_one_window_out_sharpe_min"]["value"] == pytest.approx(min(
        s(np.concatenate([np.diff(b) / b[:-1] for j, b in enumerate(books["AAA"]) if j != i])) for i in range(3)))


def test_too_few_trades_fails_the_frequency_bar(tmp_path):
    rng = np.random.default_rng(3)
    books = {"AAA": [1000 * np.cumprod(1 + 0.002 + rng.normal(0, 0.004, 120)) for _ in range(2)]}
    closes = {"AAA": [100 * np.cumprod(1 + rng.normal(0, 0.03, 120)) for _ in range(2)]}
    write_record(tmp_path, books, closes, trades_per_window=0)
    rows, _ = m.check(tmp_path, RULE)
    assert not {x["measure"]: x["passed"] for x in rows}["trade_frequency_min"]


def test_trades_are_counted_per_day_on_any_bar_size(tmp_path):
    """Hourly bars: 10 days of 24 bars per window, 5 trades per window (the forced close aside): 5 / 10 a day."""
    for k in (1, 2):
        d = tmp_path / "AUSD" / f"w{k}"
        d.mkdir(parents=True)
        ts = pd.date_range(f"2001-0{k}-01", periods=240, freq="h")
        v = np.linspace(1.0, 1.1, 240)
        pd.DataFrame({"timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"), "close": v, "postRebalance_total_value": v,
                      "postRebalance_current_allocation": 1.0}).to_csv(
            d / "bars.csv.gz", index=False, compression="gzip")
        with gzip.open(d / "trades.json.gz", "wt") as g:
            json.dump([{"exit_time": ts[i].isoformat()} for i in (5, 50, 100, 150, 200)] + [{"exit_time": ts[-1].isoformat()}], g)
    rows, facts = m.check(tmp_path, RULE)
    v = {x["measure"]: x["value"] for x in rows}
    assert v["trade_frequency_min"] == pytest.approx(10 / 20) and facts["bars"] == 480


def test_the_shown_values_follow_their_definitions_and_change_no_status(tmp_path):
    """Daily standard deviation: of all the daily returns (ddof 1). Yearly return: the chained curve compounded to a year.
    Neither enters the rule."""
    rng = np.random.default_rng(4)
    books = {c: [1000 * np.cumprod(1 + 0.001 + rng.normal(0, 0.01, 90)) for _ in range(3)] for c in ("AAA", "BBB")}
    closes = {c: [100 * np.cumprod(1 + rng.normal(0, 0.03, 90)) for _ in range(3)] for c in ("AAA", "BBB")}
    write_record(tmp_path / "rec", books, closes)
    rows, facts = m.check(tmp_path / "rec", RULE)
    r, _, _ = independent(books, closes)
    assert facts["daily_standard_deviation"] == pytest.approx(np.std(r, ddof=1))
    assert facts["annualised_return"] == pytest.approx(np.prod(1 + r) ** (365 / len(r)) - 1)
    assert {x["measure"] for x in rows} == {k for k, _, _ in m.MEASURES}     # the five measures of the rule (A18: the mean daily return is information), nothing added


def test_the_mean_daily_return_counts_only_the_days_in_a_position(tmp_path):
    """Operator, 2026-11-22: a book in a position on half its days and flat on the others is judged on the days it is on."""
    alloc = np.r_[np.ones(60), np.zeros(60)]                        # in a position for 60 days, then flat
    r = np.r_[np.full(60, 0.002), np.zeros(60)]                     # +0.2 % a day while in, 0 while flat
    value = 1000 * np.cumprod(1 + np.r_[0, r[:-1]])
    for k in (1, 2):                                                # two windows alike
        d = tmp_path / "rec" / "AAA" / f"w{k}"; d.mkdir(parents=True)
        ts = pd.date_range(f"2001-0{k}-01", periods=120, freq="D") if k == 1 else pd.date_range("2001-06-01", periods=120, freq="D")
        pd.DataFrame({"timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"), "close": 100.0, "postRebalance_total_value": value,
                      "postRebalance_current_allocation": alloc}).to_csv(d / "bars.csv.gz", index=False, compression="gzip")
        with gzip.open(d / "trades.json.gz", "wt") as g:
            json.dump([{"exit_time": ts[60].isoformat()}], g)
    rows, facts = m.check(tmp_path / "rec", RULE)
    v = {x["measure"]: x["value"] for x in rows}
    daily_all = np.diff(value) / value[:-1]
    assert facts["share_of_days_in_a_position"] == pytest.approx(61 / 120)     # 60 days held, and the day it sold
    assert facts["mean_daily_return_on_days_in_a_position"] == pytest.approx(daily_all.mean() / (61 / 120))


# A18 (2026-11-30): the days of the strategy's regime (common/regime.md, common/measures.md).
def fake_regime(root, days_in):
    """The record's regime columns (step 4 writes them; common/regime.md, the regime's contract): 'falling agitated'
    on the days in days_in[coin] (dates), 'rising calm' otherwise."""
    for f in Path(root).glob("*/w*/bars.csv.gz"):
        d = pd.read_csv(f)
        inside = pd.to_datetime(d.timestamp).dt.normalize().isin(pd.to_datetime(days_in[f.parent.parent.name]))
        d["regime_trend"] = np.where(inside, "falling", "rising")
        d["regime_agitation"] = np.where(inside, "agitated", "calm")
        d.to_csv(f, index=False, compression="gzip")


def test_a_named_regime_reads_only_its_days(tmp_path):
    """One coin, two windows of 60 days (write_record's windows overlap in dates: the regime is by date); in the regime
    from 2001-01-11 to 2001-02-09 and from 2001-03-11 to 2001-03-25. A day of the regime carries the return from its
    close to the next close. Every measure is read on those days; the trades per day of the regime."""
    rng = np.random.default_rng(5)
    books = {"AAA": [1000 * np.cumprod(1 + 0.001 + rng.normal(0, 0.01, 60)) for _ in range(2)]}
    closes = {"AAA": [100 * np.cumprod(1 + rng.normal(0, 0.03, 60)) for _ in range(2)]}
    write_record(tmp_path, books, closes)
    days = set(pd.date_range("2001-01-11", "2001-02-09")) | set(pd.date_range("2001-03-11", "2001-03-25"))
    fake_regime(tmp_path, {"AAA": sorted(days)})
    rows, facts = m.check(tmp_path, RULE, "falling agitated")
    v = {x["measure"]: x["value"] for x in rows}
    rr, hh, n_days, periods = [], [], 0, 0
    for k in range(2):
        b, c = books["AAA"][k], closes["AAA"][k]
        ts = pd.date_range(f"2001-0{k + 1}-01", periods=60, freq="D")
        inside = np.array([t in days for t in ts])
        n_days += inside.sum()
        periods += int((inside & ~np.r_[False, inside[:-1]]).sum())
        for i in range(59):
            if inside[i]:                                           # from day i's close to day i+1's
                rr.append(b[i + 1] / b[i] - 1)
                hh.append(c[i + 1] / c[i] - 1)
    rr, hh = np.array(rr), np.array(hh)
    s = lambda x: np.mean(x) / np.std(x, ddof=1) * math.sqrt(365)
    assert facts["days"] == len(rr) == 30 + 9 + 15
    assert v["sharpe_min"] == pytest.approx(s(rr))
    assert v["sharpe_vs_hold_min"] == pytest.approx(s(rr) - s(hh))
    assert v["trade_frequency_min"] == pytest.approx(2 * 5 / n_days)   # all the trades, over the days of the regime
    curve = np.cumprod(1 + rr)
    fall = np.max(1 - curve / np.maximum.accumulate(np.concatenate([[1.0], curve]))[1:])
    assert v["calmar_min"] == pytest.approx((curve[-1] ** (365 / len(rr)) - 1) / fall)   # 365 days of the regime = a year
    assert facts["share_of_days_of_the_regime"] == pytest.approx(n_days / 120)
    assert facts["regime_periods"] == periods == 3                 # w1: one; w2: Feb 1 to 9, then March 11 to 25


def test_a_day_of_the_book_is_the_mean_of_the_coins_in_the_regime(tmp_path):
    """Two coins, window 1 read: AAA in the regime on days 0..29, BBB on days 20..49 (window 2, from February, has
    AAA's days 0..8 in it). A day with one coin in it is that coin's return;
    a day with none is not a day of the book."""
    rng = np.random.default_rng(6)
    books = {c: [1000 * np.cumprod(1 + rng.normal(0, 0.01, 60)) for _ in range(2)] for c in ("AAA", "BBB")}
    closes = {c: [100 * np.cumprod(1 + rng.normal(0, 0.03, 60)) for _ in range(2)] for c in ("AAA", "BBB")}
    write_record(tmp_path, books, closes)
    ts = pd.date_range("2001-01-01", periods=60, freq="D")
    fake_regime(tmp_path, {"AAA": list(ts[0:30]), "BBB": list(ts[20:50])})
    _, facts = m.check(tmp_path, RULE, "falling agitated")
    book, _ = m.load(tmp_path, "falling agitated")[:2]
    ra = books["AAA"][0][1:] / books["AAA"][0][:-1] - 1               # ra[i]: from day i's close to day i+1's
    rb = books["BBB"][0][1:] / books["BBB"][0][:-1] - 1
    want = [ra[i] if i < 20 else (ra[i] + rb[i]) / 2 if i < 30 else rb[i] for i in range(0, 50)]
    assert book[1].to_numpy() == pytest.approx(want)
    assert facts["regime_periods"] == 2 + 1


def test_no_regime_named_reads_every_day(tmp_path, monkeypatch):
    """An idea that names no regime: the same values as before A18; every day is a day of the regime."""
    rng = np.random.default_rng(7)
    books = {c: [1000 * np.cumprod(1 + 0.001 + rng.normal(0, 0.01, 60)) for _ in range(2)] for c in ("AAA", "BBB")}
    closes = {c: [100 * np.cumprod(1 + rng.normal(0, 0.03, 60)) for _ in range(2)] for c in ("AAA", "BBB")}
    write_record(tmp_path, books, closes)
    monkeypatch.setattr(m.R, "with_columns", lambda *a: pytest.fail("no regime is read when the idea names none"))
    rows, facts = m.check(tmp_path, RULE)
    r, h, s = independent(books, closes)
    assert {x["measure"]: x["value"] for x in rows}["sharpe_min"] == pytest.approx(s(r))
    assert facts["share_of_days_of_the_regime"] == 1.0 and facts["regime_periods"] == 4 and facts["regime"] is None


def test_the_idea_regime_is_read_from_its_plan(tmp_path):
    plan = tmp_path / "plans" / "x.md"
    plan.parent.mkdir()
    rec = tmp_path / "backtests" / "x"
    rec.mkdir(parents=True)
    (rec / "run.md").write_text("# Backtest of x\n\n- Plan: `../../plans/x.md`\n")
    plan.write_text("data-bar: 1d\nRegime: falling agitated (the idea): no position outside it, by step 3's code (common/market_profile.md)\n")
    assert m.idea_regime(rec) == "falling agitated"
    plan.write_text("data-bar: 1d\n")
    assert m.idea_regime(rec) is None
