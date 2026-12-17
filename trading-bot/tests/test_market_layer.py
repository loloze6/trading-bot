"""The market layer (data/market.py, data/fetchers/market_fetcher.py, the market feeds of data/feed_registry.py,
2026-12-17; design: strategy_designer_v2/steps_cards/runs/NIGHT_20261217_MARKET_LAYER_RUN.md).

  1. the definition, by hand: the equal-weight average move, the count, the rank (ties half, the coin itself left
     out), the 91st day, the 30-day limit of a move, no coin counted -> empty
  2. no lookahead: cutting the OTHER coins' data after a day D changes no market value before D, and no decision of a
     strategy that reads the market before D
  3. the market at a bar does not depend on where the run starts
  4. registration: a feed on the run's bar (BAR) is told the run's bar and declared with a window of one bar; a
     strategy that reads no market column registers no market feed and its run is unchanged
  5. config/market.yaml holds 25 distinct coins (that they are the portfolio group, never a final coin, is checked on
     the cards' side: strategy_designer_v2/steps_cards/common/test_market_coins.py)
The real-data tests read trading-bot/local_data (Kraken daily files to 2026-11-26).
"""
import json
import os

import numpy as np
import pandas as pd
import pytest

from data import market as M
from data.fetchers import market_fetcher as MF
from data.feed_registry import BAR, FEED_REGISTRY, FEED_WINDOW_SECONDS, MARKET_FEEDS

HERE = os.path.dirname(os.path.abspath(__file__))
READS_THE_MARKET = os.path.join(HERE, "fixtures", "market", "reads_the_market_1d.json")
T = pd.Timestamp


def _moves(values, start="2024-01-01", freq="D"):
    return pd.Series(values, index=pd.date_range(start, periods=len(values), freq=freq), dtype=float)


# ---------------------------------------------------------------------------
# 1. the definition, by hand
# ---------------------------------------------------------------------------

def test_the_market_is_the_equal_weight_average_and_the_rank_compares_with_the_others():
    members = {"AUSD": _moves([np.nan, 0.10, -0.02]), "BUSD": _moves([np.nan, 0.00, -0.02]),
               "CUSD": _moves([np.nan, 0.02, 0.04])}
    since = {k: T("2023-01-01") for k in members}
    own = members["AUSD"]                                  # the traded coin is one of the market's coins
    out = M.market_columns(members, since, own, "AUSD")
    assert np.isnan(out["market_return"].iloc[0]) and out["market_coins"].iloc[0] == 0
    assert out["market_return"].iloc[1] == pytest.approx((0.10 + 0.00 + 0.02) / 3)
    assert out["market_coins"].iloc[1] == 3
    assert out["coin_rank"].iloc[1] == pytest.approx(1.0)              # above both others
    assert out["coin_rank"].iloc[2] == pytest.approx(0.25)             # tie with B (half), below C: 0.5 / 2
    assert np.isnan(out["coin_rank"].iloc[0])                          # no move of its own


def test_a_coin_outside_the_market_is_compared_with_all_of_its_coins():
    members = {"AUSD": _moves([np.nan, 0.01]), "BUSD": _moves([np.nan, 0.03])}
    out = M.market_columns(members, {k: T("2023-01-01") for k in members}, _moves([np.nan, 0.02]), "XUSD")
    assert out["coin_rank"].iloc[1] == pytest.approx(0.5) and out["market_coins"].iloc[1] == 2


def test_a_coin_counts_from_its_91st_day_only():
    members = {"AUSD": _moves([0.0, 0.01, 0.01, 0.01]), "BUSD": _moves([0.0, 0.05, 0.05, 0.05])}
    since = {"AUSD": T("2023-01-01"), "BUSD": T("2024-01-03")}        # B counts from the third bar
    out = M.market_columns(members, since, members["AUSD"], "AUSD")
    assert list(out["market_coins"]) == [1, 1, 2, 2]
    assert out["market_return"].iloc[1] == pytest.approx(0.01)
    assert out["market_return"].iloc[2] == pytest.approx(0.03)
    assert np.isnan(out["coin_rank"].iloc[1])                          # no other coin counts yet
    assert M.market_columns(members, {"AUSD": None, "BUSD": None}, members["AUSD"], "AUSD")["market_coins"].sum() == 0


def test_a_move_is_measured_over_30_days_at_most():
    bars = pd.DataFrame({"timestamp": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-20", "2024-03-01"]),
                         "close": [100.0, 110.0, 121.0, 50.0]})
    m = M.moves(bars)
    assert np.isnan(m.iloc[0])
    assert m.iloc[1] == pytest.approx(np.log(1.1)) and m.iloc[2] == pytest.approx(np.log(1.1))   # 18 days: kept
    assert np.isnan(m.iloc[3])                                         # 41 days after the last trade: starts again


# ---------------------------------------------------------------------------
# 2. no lookahead: cut the other coins after D
# ---------------------------------------------------------------------------

D = T("2022-07-01")


def _cut_others(monkeypatch, traded):
    real = M.coin_bars

    def cut(symbol, start, end, bar_seconds, exchange, data_dir=M.DATA_DIR):
        bars = real(symbol, start, end, bar_seconds, exchange, data_dir)
        return bars if symbol == traded else bars[bars["timestamp"] < D].reset_index(drop=True)

    monkeypatch.setattr(M, "coin_bars", cut)
    MF._LAST.clear()


@pytest.mark.timeout(300)
@pytest.mark.parametrize("bar, start, end", [(86400, "2022-01-01", "2022-12-31"), (3600, "2022-06-20", "2022-07-10")])
def test_cutting_the_other_coins_after_a_day_changes_no_market_value_before_it(monkeypatch, bar, start, end):
    full = M.market_frame("ETHUSD", start, end, bar, "kraken")
    _cut_others(monkeypatch, "ETHUSD")
    cut = M.market_frame("ETHUSD", start, end, bar, "kraken")
    before_full, before_cut = full[full["timestamp"] < D], cut[cut["timestamp"] < D]
    assert len(before_full) > 0
    pd.testing.assert_frame_equal(before_full.reset_index(drop=True), before_cut.reset_index(drop=True))
    after = full["timestamp"] >= D
    assert (cut.loc[after, "market_coins"] == 1).all()                 # after D only ETH itself (not cut) counts
    assert (full.loc[after, "market_coins"] > 0).all()


def _run(tmp_path, name, symbol, start, end, config=READS_THE_MARKET, bar=86400):
    from core.launcher import run_backtest
    root = tmp_path / name
    root.mkdir()
    MF._LAST.clear()
    rd = run_backtest(config, symbol, start, end, results_root=str(root), runs_root=str(root), interval_seconds=bar,
                      warmup_prefetch=True, exchange="kraken", market_type="futures")
    return pd.read_csv(os.path.join(rd, "bars.csv")), rd


@pytest.mark.timeout(600)
def test_cutting_the_other_coins_after_a_day_changes_no_decision_before_it(tmp_path, monkeypatch):
    full, rd_full = _run(tmp_path, "full", "ETHUSD", "2022-01-01", "2022-12-31")
    _cut_others(monkeypatch, "ETHUSD")
    cut, rd_cut = _run(tmp_path, "cut", "ETHUSD", "2022-01-01", "2022-12-31")
    ts_full, ts_cut = pd.to_datetime(full["timestamp"]), pd.to_datetime(cut["timestamp"])
    a, b = full[ts_full < D].reset_index(drop=True), cut[ts_cut < D].reset_index(drop=True)
    assert len(a) > 100
    # Two columns of bars.csv and portfolio_states.csv hold the run's FINAL cash balance on every row (a defect found here,
    # pre-existing and reported, not patched: the same value on all rows, so it differs as soon as the end differs).
    final_state = ["balances.USDT.free", "postRebalance_balances.USDT.free"]
    assert all(full[c].nunique() == 1 for c in final_state)
    pd.testing.assert_frame_equal(a.drop(columns=final_state), b.drop(columns=final_state))   # every other column:
    # the market's, the forecast, the allocation, the trades, the portfolio's value
    ps_a, ps_b = (pd.read_csv(os.path.join(rd, "portfolio_states.csv")) for rd in (rd_full, rd_cut))
    time_col = ps_a.columns[0]
    before = lambda ps: ps[pd.to_datetime(ps[time_col]) < D].drop(columns=final_state).reset_index(drop=True)
    assert len(before(ps_a)) > 100
    pd.testing.assert_frame_equal(before(ps_a), before(ps_b))          # the portfolio, bar by bar, before D
    assert full["forecast"].ne(cut["forecast"]).any()                  # and the cut did reach the decisions after D


# ---------------------------------------------------------------------------
# 3. the market does not depend on where the run starts
# ---------------------------------------------------------------------------

@pytest.mark.timeout(300)
@pytest.mark.parametrize("bar", [86400, 3600])
def test_the_market_at_a_bar_does_not_depend_on_the_windows_start(bar):
    late = M.market_frame("BTCUSD", "2023-03-01", "2023-03-20", bar, "kraken")
    early = M.market_frame("BTCUSD", "2023-01-15", "2023-03-20", bar, "kraken")
    early = early[early["timestamp"] >= late["timestamp"].min()].reset_index(drop=True)
    pd.testing.assert_frame_equal(early, late)


# ---------------------------------------------------------------------------
# 4. registration
# ---------------------------------------------------------------------------

def test_the_market_feeds_are_declared_on_the_runs_bar():
    assert set(MARKET_FEEDS) == {"market_return", "market_coins", "coin_rank"} <= set(FEED_REGISTRY)
    assert all(FEED_WINDOW_SECONDS[n] == BAR for n in MARKET_FEEDS)
    assert all(FEED_WINDOW_SECONDS[n] != BAR for n in ("funding_rate", "fear_greed"))


def test_load_data_gives_a_bar_feed_the_runs_bar_and_a_one_bar_window():
    from core.backtester import BacktestEngine
    from strategies.main_strategy import AdvancedStrategy

    calls, registered = [], {}

    class DM:
        historical_data = {}
        _aux_feeds = {}

        def fetch_historical_data(self, symbol, start, end, exchange="binance"):
            return pd.DataFrame({"timestamp": [T("2022-01-01")], "close": [1.0]})

        def register_feed(self, name, fetcher, window_seconds, **kw):
            registered[name] = window_seconds

        def initialize(self):
            pass

    def factory(symbols, start, end, data_dir, exchange="binance", **kw):
        calls.append(kw)
        return object()

    def plain(symbols, start, end, data_dir, exchange="binance"):     # a feed declared in seconds: called as before
        calls.append("plain")
        return object()

    strategy = AdvancedStrategy(config_path=READS_THE_MARKET, candle_interval_seconds=14400)
    import logging
    engine = BacktestEngine(data_manager=DM(), strategy=strategy, logger=logging.getLogger("t"),
                            candle_interval_seconds=14400, symbols=["ETHUSD"], exchange="kraken")
    engine.load_data("2022-01-01", "2022-01-02", extra_feeds={"market_return": factory, "coin_rank": factory,
                                                              "market_coins": factory, "fear_greed": plain})
    assert registered == {"market_return": 14400, "coin_rank": 14400}  # read by the strategy: registered; others not
    assert calls == [{"bar_seconds": 14400}, {"bar_seconds": 14400}]


NO_MARKET = os.path.join(HERE, "fixtures", "no_aux_feed_check_config.json")


@pytest.mark.timeout(600)
def test_a_strategy_that_reads_no_market_column_is_untouched(tmp_path, monkeypatch):
    """The market feeds offered (FEED_REGISTRY, as every run) or removed: the same files."""
    a, rd_a = _run(tmp_path, "offered", "BTCUSD", "2023-01-01", "2023-06-30", config=NO_MARKET)
    import data.feed_registry as R
    for n in MARKET_FEEDS:
        monkeypatch.delitem(R.FEED_REGISTRY, n)
    b, rd_b = _run(tmp_path, "removed", "BTCUSD", "2023-01-01", "2023-06-30", config=NO_MARKET)
    assert not any(c in a.columns for c in MARKET_FEEDS)
    pd.testing.assert_frame_equal(a, b)
    for f in ("trades.json", "portfolio_states.csv"):
        assert open(os.path.join(rd_a, f)).read() == open(os.path.join(rd_b, f)).read()


# ---------------------------------------------------------------------------
# 5. the coins
# ---------------------------------------------------------------------------

def test_the_market_has_25_distinct_coins_on_kraken_with_equal_weights():
    m = M.load_market()
    assert m.exchange == "kraken" and m.weights == "equal" and len(m.coins) == 25 == len(set(m.coins))
    assert m.days_before_counting == 90


def test_a_run_on_another_venue_is_refused():
    with pytest.raises(M.MarketUnavailableError):
        M.market_frame("BTCUSDT", "2024-01-01", "2024-01-10", 86400, "binance")
