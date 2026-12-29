"""Tests of coin_choice's pure parts: the book's spread and slippage, the cost in Sharpe units, the greedy ranking, the
source rule (fix 2), the traded share, units and the cost charge (fixes 1 and 3).   VENV_PYTHON -m pytest -q ."""
import json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ranking as R  # noqa: E402
import backtest as B  # noqa: E402
import fake_records  # noqa: E402  (common/fake_records.py)


def test_book_spread_and_slippage():
    bids, asks = [[99.0, 1.0], [98.0, 10.0]], [[101.0, 1.0], [102.0, 10.0]]
    s = R.book_stats(bids, asks, 50)                  # 50 USD fits in the first level on each side
    assert math.isclose(s["spread"], 0.02) and math.isclose(s["buy"], 0, abs_tol=1e-12) and math.isclose(s["sell"], 0, abs_tol=1e-12)
    s = R.book_stats(bids, asks, 201)                 # walks into the second level: slippage beyond half the spread
    assert s["buy"] > 0 and s["sell"] > 0
    assert R.book_stats(bids, asks, 10 ** 6)["buy"] is None                       # the stored levels cannot fill it
    assert R.book_stats([], asks, 10) is None and R.book_stats([[101, 1]], [[100, 1]], 10) is None


def test_cost_in_sharpe_units_counts_funding_only_as_a_cost():
    one = R.trade_cost(0.001, 0.0005, 0.0005)        # half the spread + slippage + fee
    assert math.isclose(one, 0.0015)
    assert math.isclose(R.sharpe_cost(187, one, 0.05, 0.5), 187 * 0.0015 / 0.5 + 0.1)
    assert math.isclose(R.sharpe_cost(187, one, -0.05, 0.5), 187 * 0.0015 / 0.5)  # funding received: not income


def test_greedy_takes_the_best_then_the_coin_that_raises_the_score_most():
    net = [1.0, 0.9, 0.8]
    Rm = np.array([[1, 0.9, 0.0], [0.9, 1, 0.0], [0.0, 0.0, 1]])
    order, scores = R.greedy(net, Rm)
    assert order == [0, 2, 1]                        # the uncorrelated coin before the better but correlated one
    assert math.isclose(scores[1], 1.8 / math.sqrt(2)) and math.isclose(scores[0], 1.0)


def test_source_rule_takes_the_venues_futures_when_they_cover_else_the_longest():
    h = {"futures": {"days": 1400}, "kraken_spot": {"days": 3000}, "binance": {"days": 2000}}
    assert R.source_rule(h) == ("futures", True)
    h["futures"]["days"] = 1200                       # the futures do not cover the warm-up plus a year
    assert R.source_rule(h) == ("kraken_spot", True)
    assert R.source_rule({"futures": {"days": 900}, "binance": {"days": 1000}}) == ("binance", False)
    assert R.source_rule({"futures": None, "kraken_spot": None}) == (None, False)
    assert R.source_rule({"kraken_spot": {"days": 500}, "binance": {"days": 500}}) == ("kraken_spot", False)  # a tie: the venue first


def test_traded_share_excludes_the_price_drift_of_a_held_position():
    close = pd.Series([100.0, 110.0, 110.0])
    value = pd.Series([1000.0, 1050.0, 1050.0])      # half the equity in the coin: +10 % on the coin, +5 % on the equity
    pos = pd.Series([0.5, 0.5 * 1.10 / 1.05, 0.0])   # held unchanged, then sold
    t = B.traded(pos, pos.shift(1), close.pct_change(), value.pct_change())
    assert math.isclose(t.iloc[1], 0.0, abs_tol=1e-12) and math.isclose(t.iloc[2], 0.5 * 1.10 / 1.05) and t.iloc[0] == 0.5


def test_units_and_the_charge_on_rounded_trades():
    alloc = pd.Series([0.30, 0.04, 0.0])             # shares of the coin's money
    u, ratio = B.units(alloc, money=10.0, unit=1.0)
    assert list(u) == [3.0, 0.0, 0.0] and math.isclose(ratio.iloc[0], 1.0) and ratio.iloc[1] == 0 and ratio.iloc[2] == 0
    u, ratio = B.units(pd.Series([0.25]), money=10.0, unit=1.0)
    assert u.iloc[0] == 2.0 and math.isclose(ratio.iloc[0], 0.8)                   # 2.5 units rounded to 2 (half to even)
    gross, turn = pd.Series([0.01, 0.02]), pd.Series([0.5, 0.0])
    r = B.charge(gross, turn, pd.Series([0.8, 1.0]), 0.001)
    assert math.isclose(r.iloc[0], 0.008 - 0.5 * 0.8 * 0.001) and math.isclose(r.iloc[1], 0.02)


def test_order_size_is_the_smallest_measured_size_at_or_above_the_order():
    assert B.order_size(9) == 25 and B.order_size(25) == 25 and B.order_size(40) == 250 and B.order_size(900) == 250


def test_measures():
    day = pd.Series([0.01, -0.01, 0.02, 0.0])
    m = B.measures(day)
    eq = (1 + day).cumprod()
    assert m["days"] == 4 and math.isclose(m["worst_fall"], round(float((1 - eq / eq.cummax()).max()), 4))


def test_a_record_cut_before_its_last_file_or_incomplete_is_not_a_record(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "RECORDS", tmp_path); monkeypatch.setattr(B, "JOINED", True)
    row = {"run": "r", "id": "i"}
    for c in ("BTC", "SOL", "ETH", "ADA"):
        (tmp_path / "r" / "i" / c / f"{c}USD" / "w1").mkdir(parents=True)
    for c in ("BTC", "ETH", "ADA"):                          # SOL: cut before its last file
        pd.DataFrame({"coin": [f"{c}USD"], "window": "w1"}).to_csv(tmp_path / "r" / "i" / c / "chart_bars.csv.gz", index=False)
    for c in ("BTC", "ETH"):                                 # ADA: made before the completeness file existed
        fake_records.complete(tmp_path / "r" / "i" / c)
    f = tmp_path / "r" / "i" / "ETH" / "completeness.json"
    d = json.loads(f.read_text()); d["coins"]["ETHUSD"]["missing"] = {"the engine stopped": [2]}; f.write_text(json.dumps(d))
    assert B.has_record(row, "BTC") and not any(B.has_record(row, c) for c in ("SOL", "ETH", "ADA"))
