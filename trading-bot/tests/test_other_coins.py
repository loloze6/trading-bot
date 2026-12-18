"""The other coins of the run's list, raw (data/other_coins.py, data/fetchers/other_coins_fetcher.py, the feed family
OTHER_COINS of data/feed_registry.py, BacktestEngine.load_data; 2026-12-18; design:
strategy_designer_v2/steps_cards/runs/NIGHT_20261218_MARKET_RAW_RUN.md).

  1. the frame: one row per bar of the grid, the other coins in the list's order without the traded coin, each one's
     candle as its own bars; empty before its 91st day
  2. the components' measures, by hand (the market's move, the rank, the coins moving together, the gap to leaders)
  3. no lookahead: cutting the OTHER coins' files after a day D changes no value before D, and no decision of a
     strategy that reads them before D
  4. a row does not depend on where the run starts
  5. registration: the family is given the run's bar and list, each column registered with a one-bar window; a
     strategy reading it with no list is refused; a strategy that reads no other coin registers nothing and its run is
     unchanged; the manifest says which coin each k is
  6. the batched per-bar join equals one join per column (values and refusals)
The real-data tests read trading-bot/local_data (Kraken files).
"""
import datetime
import json
import logging
import os

import numpy as np
import pandas as pd
import pytest

from data import other_coins as O
from data.fetchers import other_coins_fetcher as OF
from data.feed_registry import BAR, FEED_FAMILIES, FEED_REGISTRY, FEED_WINDOW_SECONDS, OTHER_COINS

HERE = os.path.dirname(os.path.abspath(__file__))
READS_OTHER_COINS = os.path.join(HERE, "fixtures", "other_coins", "reads_the_other_coins_1d.json")
NO_FEED = os.path.join(HERE, "fixtures", "no_aux_feed_check_config.json")
T = pd.Timestamp
LIST = ["BTCUSD", "ETHUSD", "XRPUSD", "LTCUSD", "PEPEUSD"]


# ---------------------------------------------------------------------------
# 1. the frame
# ---------------------------------------------------------------------------

def test_the_frame_holds_each_other_coin_as_its_own_bars_in_the_lists_order():
    f = O.other_coins_frame("ETHUSD", LIST, "2023-05-01", "2023-05-31", 86400, "kraken")
    assert list(f.columns) == ["timestamp"] + O.columns(4)
    assert list(f["timestamp"]) == list(pd.date_range("2023-05-01", "2023-05-31", freq="D"))   # every bar of the grid
    for k, coin in enumerate(["BTCUSD", "XRPUSD", "LTCUSD", "PEPEUSD"], start=1):
        own = O.coin_bars(coin, "2023-05-01", "2023-05-31", 86400, "kraken").set_index("timestamp")
        got = f.set_index("timestamp")[[O.column(x, k) for x in O.FIELDS]]
        got.columns = list(O.FIELDS)
        if coin == "PEPEUSD":       # listed 2023-05-16 on Kraken: its first 90 days are never used
            assert got.isna().all().all()
        else:
            pd.testing.assert_frame_equal(got, own.reindex(got.index), check_names=False)


def test_a_coin_has_values_from_its_91st_day():
    since = O.first_used_day("PEPEUSD", "kraken")
    assert since == O.first_day("PEPEUSD", "kraken") + datetime.timedelta(days=90)
    f = O.other_coins_frame("BTCUSD", ["BTCUSD", "PEPEUSD"], str((since - datetime.timedelta(days=3)).date()),
                            str((since + datetime.timedelta(days=3)).date()), 86400, "kraken").set_index("timestamp")
    assert f.loc[f.index < since, "other_close_1"].isna().all()
    assert f.loc[f.index >= since, "other_close_1"].notna().all()


def test_the_traded_coin_need_not_be_in_the_list_and_a_list_of_one_has_no_other_coin():
    assert O.others("SOLUSD", LIST) == LIST
    assert O.others("BTCUSD", ["BTCUSD"]) == []
    f = O.other_coins_frame("BTCUSD", ["BTCUSD"], "2023-05-01", "2023-05-03", 86400, "kraken")
    assert list(f.columns) == ["timestamp"] and len(f) == 3


def test_live_rows_build_the_same_frame_as_the_files():
    start, end = "2024-03-01", "2024-03-05"
    hourly = {c: O.coin_bars(c, "2024-02-28", end, 3600, "kraken") for c in LIST}
    files = O.other_coins_frame("ETHUSD", LIST, start, end, 14400, "kraken")
    rows = O.other_coins_frame("ETHUSD", LIST, start, end, 14400, "kraken", rows_of=hourly.get)
    pd.testing.assert_frame_equal(files, rows)


# ---------------------------------------------------------------------------
# 2. the components' measures, by hand
# ---------------------------------------------------------------------------

def _frame(own, others):
    d = {"timestamp": pd.date_range("2024-01-01", periods=len(own), freq="D"), "close": np.array(own, float)}
    for k, c in enumerate(others, start=1):
        d[f"other_close_{k}"] = np.array(c, float)
    return pd.DataFrame(d)


def _value(cls, data, period):
    c = cls(parameters={"period": period})
    c.update(data)
    return c._raw_value


def test_the_market_move_the_rank_and_the_coin_against_the_market_by_hand():
    from strategies import strategy_components as S
    data = _frame([100, 110, 99], [[10, 10, 11], [100, 110, np.nan]])   # the same closes: an exact tie
    m1 = (np.log(1.1) + 0 + np.log(1.1)) / 3                 # row 1: the three coins
    m2 = (np.log(0.9) + np.log(1.1)) / 2                     # row 2: the third coin has no close: not counted
    assert _value(S.MarketMoveComponent, data, 2) == pytest.approx(m1 + m2)
    assert _value(S.CoinAgainstMarketComponent, data, 2) == pytest.approx(np.log(0.99) - (m1 + m2))
    r1, r2 = (1 + 0.5) / 2, 0.0 / 1                          # row 1: above one, tie with one; row 2: below the one
    assert _value(S.CoinRankAmongCoinsComponent, data, 2) == pytest.approx((r1 + r2) / 2 - 0.5)
    t1, t2 = (2 - 0) / 3, (1 - 1) / 2                        # rising minus falling over counted (unchanged: neither)
    assert _value(S.CoinsMovingTogetherComponent, data, 2) == pytest.approx((t1 + t2) / 2)


def test_the_gap_to_the_leaders_is_the_top_third_of_the_other_coins():
    from strategies import strategy_components as S
    data = _frame([100, 101], [[10, 13], [10, 12], [10, 11], [10, 9], [10, np.nan]])
    k = 2                                                    # 4 other coins moved: ceil(4 / 3)
    leaders = (np.log(1.3) + np.log(1.2)) / k
    assert _value(S.CoinBehindLeadersComponent, data, 1) == pytest.approx(leaders - np.log(1.01))


def test_a_row_where_no_coin_counts_gives_nan_and_no_other_coin_gives_a_nan_rank():
    from strategies import strategy_components as S
    data = _frame([100, np.nan, 100], [[10, np.nan, 10]])
    assert np.isnan(_value(S.MarketMoveComponent, data, 2))
    alone = _frame([100, 110, 121], [])
    assert _value(S.MarketMoveComponent, alone, 2) == pytest.approx(2 * np.log(1.1))   # a market of one coin
    assert np.isnan(_value(S.CoinRankAmongCoinsComponent, alone, 2))
    assert np.isnan(_value(S.CoinBehindLeadersComponent, alone, 2))


def test_the_components_read_the_other_coins_by_place_never_by_name():
    from strategies import strategy_components as S
    data = _frame([100, 110], [[10, 12], [10, 9]])
    other = data.rename(columns={"other_close_1": "other_close_2", "other_close_2": "other_close_1"})
    for cls in (S.MarketMoveComponent, S.CoinRankAmongCoinsComponent, S.CoinsMovingTogetherComponent,
                S.CoinBehindLeadersComponent, S.CoinAgainstMarketComponent):
        assert cls.consumes_feeds == (OTHER_COINS,)
        assert _value(cls, data, 1) == pytest.approx(_value(cls, other, 1))   # the order of the coins changes nothing


# ---------------------------------------------------------------------------
# 3. no lookahead: cut the other coins after D
# ---------------------------------------------------------------------------

D = T("2022-07-01")


def _cut_others(monkeypatch, traded):
    real = O.coin_bars

    def cut(symbol, start, end, bar_seconds, exchange, data_dir=O.DATA_DIR, file_bar_seconds=None):
        bars = real(symbol, start, end, bar_seconds, exchange, data_dir, file_bar_seconds)
        return bars if symbol == traded else bars[bars["timestamp"] < D].reset_index(drop=True)

    monkeypatch.setattr(O, "coin_bars", cut)
    OF._LAST.clear()


@pytest.mark.timeout(300)
@pytest.mark.parametrize("bar, start, end", [(86400, "2022-01-01", "2022-12-31"), (3600, "2022-06-20", "2022-07-10")])
def test_cutting_the_other_coins_after_a_day_changes_no_value_before_it(monkeypatch, bar, start, end):
    full = O.other_coins_frame("ETHUSD", LIST, start, end, bar, "kraken")
    _cut_others(monkeypatch, "ETHUSD")
    cut = O.other_coins_frame("ETHUSD", LIST, start, end, bar, "kraken")
    before = full["timestamp"] < D
    assert before.sum() > 0
    pd.testing.assert_frame_equal(full[before], cut[cut["timestamp"] < D])
    assert cut.loc[~before].drop(columns="timestamp").isna().all().all()      # the cut is real
    assert full.loc[~before].drop(columns="timestamp").notna().any().any()


def _run(tmp_path, name, symbol, start, end, config=READS_OTHER_COINS, bar=86400, coin_list=LIST):
    from core.launcher import run_backtest
    root = tmp_path / name
    root.mkdir()
    OF._LAST.clear()
    rd = run_backtest(config, symbol, start, end, results_root=str(root), runs_root=str(root), interval_seconds=bar,
                      warmup_prefetch=True, exchange="kraken", market_type="futures", coin_list=coin_list)
    return pd.read_csv(os.path.join(rd, "bars.csv")), rd


@pytest.mark.timeout(600)
def test_cutting_the_other_coins_after_a_day_changes_no_decision_before_it(tmp_path, monkeypatch):
    full, rd_full = _run(tmp_path, "full", "ETHUSD", "2022-01-01", "2022-12-31")
    _cut_others(monkeypatch, "ETHUSD")
    cut, rd_cut = _run(tmp_path, "cut", "ETHUSD", "2022-01-01", "2022-12-31")
    ts_full, ts_cut = pd.to_datetime(full["timestamp"]), pd.to_datetime(cut["timestamp"])
    a, b = full[ts_full < D].reset_index(drop=True), cut[ts_cut < D].reset_index(drop=True)
    assert len(a) > 100 and "other_close_1" in a.columns
    # Two columns of bars.csv and portfolio_states.csv hold the run's FINAL cash balance on every row (a pre-existing
    # defect, reported 2026-12-17, not patched: the same value on all rows, so it differs as soon as the end differs).
    final_state = ["balances.USDT.free", "postRebalance_balances.USDT.free"]
    assert all(full[c].nunique() == 1 for c in final_state)
    pd.testing.assert_frame_equal(a.drop(columns=final_state), b.drop(columns=final_state))   # every other column
    ps_a, ps_b = (pd.read_csv(os.path.join(rd, "portfolio_states.csv")) for rd in (rd_full, rd_cut))
    time_col = ps_a.columns[0]
    before = lambda ps: ps[pd.to_datetime(ps[time_col]) < D].drop(columns=final_state).reset_index(drop=True)
    assert len(before(ps_a)) > 100
    pd.testing.assert_frame_equal(before(ps_a), before(ps_b))          # the portfolio, bar by bar, before D
    assert full["forecast"].ne(cut["forecast"]).any()                  # and the cut did reach the decisions after D


# ---------------------------------------------------------------------------
# 4. a row does not depend on where the run starts
# ---------------------------------------------------------------------------

@pytest.mark.timeout(300)
@pytest.mark.parametrize("bar", [86400, 3600])
def test_a_row_does_not_depend_on_the_windows_start(bar):
    late = O.other_coins_frame("BTCUSD", LIST, "2023-03-01", "2023-03-20", bar, "kraken")
    early = O.other_coins_frame("BTCUSD", LIST, "2023-01-15", "2023-03-20", bar, "kraken")
    early = early[early["timestamp"] >= late["timestamp"].min()].reset_index(drop=True)
    pd.testing.assert_frame_equal(early, late)


# ---------------------------------------------------------------------------
# 5. registration
# ---------------------------------------------------------------------------

def test_the_family_is_declared_on_the_runs_bar():
    assert OTHER_COINS in FEED_REGISTRY and OTHER_COINS in FEED_FAMILIES
    assert FEED_WINDOW_SECONDS[OTHER_COINS] == BAR
    assert all(FEED_WINDOW_SECONDS[n] != BAR for n in ("funding_rate", "fear_greed"))
    assert not ({"market_return", "market_coins", "coin_rank"} & set(FEED_REGISTRY))   # the old market: removed


class _DM:
    historical_data = {}
    _aux_feeds = {}

    def __init__(self):
        self.registered = {}

    def fetch_historical_data(self, symbol, start, end, exchange="binance"):
        return pd.DataFrame({"timestamp": [T("2022-01-01")], "close": [1.0]})

    def register_feed(self, name, fetcher, window_seconds, **kw):
        self.registered[name] = (fetcher, window_seconds, kw)

    def initialize(self):
        pass


def _engine(coin_list):
    from core.backtester import BacktestEngine
    from strategies.main_strategy import AdvancedStrategy
    strategy = AdvancedStrategy(config_path=READS_OTHER_COINS, candle_interval_seconds=14400)
    return BacktestEngine(data_manager=_DM(), strategy=strategy, logger=logging.getLogger("t"),
                          candle_interval_seconds=14400, symbols=["ETHUSD"], exchange="kraken", coin_list=coin_list)


def test_load_data_gives_the_family_the_runs_bar_and_list_and_registers_each_column_with_a_one_bar_window():
    calls = []

    class Fetcher:
        coins = {1: "BTCUSD", 2: "XRPUSD"}
        columns = O.columns(2)

    def factory(symbols, start, end, data_dir, exchange="binance", **kw):
        calls.append(kw)
        return Fetcher()

    def plain(symbols, start, end, data_dir, exchange="binance"):     # a feed declared in seconds: called as before
        calls.append("plain")
        return object()

    engine = _engine(["BTCUSD", "ETHUSD", "XRPUSD"])
    engine.load_data("2022-01-01", "2022-01-02", extra_feeds={OTHER_COINS: factory, "fear_greed": plain})
    reg = engine.data_manager.registered
    assert list(reg) == O.columns(2)                                   # read by the strategy: its columns; others not
    assert all(w == 14400 and kw["agg"] == "last" and kw["fill"] == "none" and kw["delay_seconds"] == 0
               for _, w, kw in reg.values())
    assert calls == [{"bar_seconds": 14400, "coin_list": ["BTCUSD", "ETHUSD", "XRPUSD"], "file_bar_seconds": None}]
    assert engine.feed_family_coins == {OTHER_COINS: {1: "BTCUSD", 2: "XRPUSD"}}


def test_a_strategy_reading_the_other_coins_with_no_list_is_refused():
    from core.backtester import FeedRequirementError
    with pytest.raises(FeedRequirementError, match="list of coins"):
        _engine(None).load_data("2022-01-01", "2022-01-02", extra_feeds={OTHER_COINS: FEED_REGISTRY[OTHER_COINS]})


@pytest.mark.timeout(600)
def test_a_strategy_that_reads_no_other_coin_is_untouched(tmp_path, monkeypatch):
    """The family offered (FEED_REGISTRY, as every run) with a list, or removed with no list: the same files."""
    a, rd_a = _run(tmp_path, "offered", "BTCUSD", "2023-01-01", "2023-06-30", config=NO_FEED)
    import data.feed_registry as R
    monkeypatch.delitem(R.FEED_REGISTRY, OTHER_COINS)
    b, rd_b = _run(tmp_path, "removed", "BTCUSD", "2023-01-01", "2023-06-30", config=NO_FEED, coin_list=None)
    assert not any(c.startswith("other_") for c in a.columns)
    pd.testing.assert_frame_equal(a, b)
    for f in ("trades.json", "portfolio_states.csv"):
        assert open(os.path.join(rd_a, f)).read() == open(os.path.join(rd_b, f)).read()
    ma, mb = (json.load(open(os.path.join(rd, "manifest.json"))) for rd in (rd_a, rd_b))
    assert ma.get("feeds") == mb.get("feeds") and "other_coins" not in (ma.get("feeds") or {})


@pytest.mark.timeout(600)
def test_the_manifest_says_which_coin_each_place_is(tmp_path):
    bars, rd = _run(tmp_path, "m", "ETHUSD", "2023-01-01", "2023-02-28")
    feeds = json.load(open(os.path.join(rd, "manifest.json")))["feeds"]
    assert feeds["other_coins"] == {"1": "BTCUSD", "2": "XRPUSD", "3": "LTCUSD", "4": "PEPEUSD"}
    assert [c for c in bars.columns if c.startswith("other_close_")] == [f"other_close_{k}" for k in range(1, 5)]


# ---------------------------------------------------------------------------
# 6. the batched join
# ---------------------------------------------------------------------------

def test_the_batched_join_equals_one_join_per_column():
    from data.data_manager import (AuxFeedCausalityError, _asof_lookup_many_with_causality_guard,
                                   _asof_lookup_with_causality_guard)
    rng = np.random.default_rng(7)
    for _ in range(50):
        n = int(rng.integers(1, 40))
        src_ts = np.sort(np.datetime64("2024-01-01") + rng.choice(200, n, replace=False).astype("timedelta64[h]"))
        src_ts = src_ts.astype("datetime64[ns]")
        bars = pd.DataFrame({"timestamp": pd.to_datetime("2024-01-01")
                             + pd.to_timedelta(rng.choice(220, 30, replace=False), unit="h"), "close": 1.0})
        cols = [(f"c{j}", rng.normal(size=n), float(rng.choice([0, 3600, 7200])), f"c{j}") for j in range(4)]
        one, err_one = bars, None
        try:
            for name, values, w, label in cols:
                one = _asof_lookup_with_causality_guard(one, src_ts, values, name, w, 3600, label)
        except AuxFeedCausalityError as e:
            err_one = str(e)
        try:
            many, err_many = _asof_lookup_many_with_causality_guard(bars, src_ts, cols, 3600), None
        except AuxFeedCausalityError as e:
            err_many = str(e)
        assert err_one == err_many
        if err_one is None:
            pd.testing.assert_frame_equal(one, many)


# ---------------------------------------------------------------------------
# 7. hardening (2026-12-18)
# ---------------------------------------------------------------------------

def test_a_coin_listed_twice_is_refused():
    with pytest.raises(ValueError, match="twice"):
        O.others("ETHUSD", ["BTCUSD", "ETHUSD", "BTCUSD"])


def test_a_venue_with_hourly_files_only_reads_its_coins_from_their_first_file_row():
    """Binance's local files are 1h and 4h only: a coin's first day is its files' earliest first row (no daily file)."""
    assert O.first_day("AVAXUSDT", "binance") == pd.Timestamp("2023-11-27")
    f = O.other_coins_frame("SOLUSDT", ["SOLUSDT", "AVAXUSDT"], "2024-06-01", "2024-06-05", 14400, "binance")
    assert f["other_close_1"].notna().all()


def test_4h_bars_built_from_the_hourly_files_equal_the_4h_files_but_the_summed_volume_digits():
    a = O.other_coins_frame("ETHUSD", ["BTCUSD", "ETHUSD"], "2024-03-01", "2024-03-05", 14400, "kraken")
    b = O.other_coins_frame("ETHUSD", ["BTCUSD", "ETHUSD"], "2024-03-01", "2024-03-05", 14400, "kraken",
                            file_bar_seconds=3600)
    for f in ("open", "high", "low", "close"):
        assert (a[f"other_{f}_1"] == b[f"other_{f}_1"]).all()
    assert np.allclose(a["other_volume_1"], b["other_volume_1"], rtol=0, atol=1e-9)


def test_a_coin_of_the_list_without_files_has_no_values():
    f = O.other_coins_frame("ETHUSD", ["ETHUSD", "BTCUSD", "XYZUSD"], "2024-03-01", "2024-03-02", 86400, "kraken")
    assert f["other_close_1"].notna().all() and f["other_close_2"].isna().all()
