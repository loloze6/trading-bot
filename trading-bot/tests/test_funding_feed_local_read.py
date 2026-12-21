"""
Funding on the Kraken venue, read by a backtest (2026-12-17, the data map: local_data/README.md 3.3b,
strategy_designer_v2/steps_cards/common/data_map.md).

Pins:
  (1) a feed fetched from outside (funding, fear & greed) declares `outside_source`; one computed from local files
      (the market, the whale features) does not;
  (2) a backtest reads the funding feed's stored file and never calls the exchange (BacktestEngine.load_data sets
      `remote` False), on the Kraken venue's file (krakenfutures_<SYMBOL>_funding_1h.csv);
  (3) a window (warm-up included) outside the file's coverage stops with DataNotFetched, never a fetch;
  (4) no lookahead: a bar decides at its close and reads the last rate stamped before it, never one stamped at or
      after its close; cutting the file after a day D changes no bar's funding value and no decision before D;
  (5) the Kraken venue drops no feed (funding as information), and still says funding is not a cost.

Synthetic values only; no network (the exchange call raises if reached).
"""
import json
import math
import sys
from pathlib import Path

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.backtester import BacktestEngine  # noqa: E402
from data import coverage  # noqa: E402
from data.coverage import DataNotFetched  # noqa: E402
from data.feed_registry import FEED_REGISTRY  # noqa: E402
from data.fetchers.funding_rate_fetcher import FundingRateFetcher  # noqa: E402

SYMBOL = "BTCUSD"
INTERVAL = 3600
N_BARS = 300
START = pd.Timestamp("2024-04-01")
FILE = f"krakenfutures_{SYMBOL}_funding_1h.csv"

_READS_FUNDING = {
    "regime_detector": {"mode": "threshold_rules", "components": [], "rules": [], "default_regime": "unknown"},
    "strategies": {
        "warmup": 51,
        "regimes": {
            "unknown": {"components": [{
                "id": "funding", "class": "strategies.strategy_components.FundingRateComponent", "params": {},
                "weight": 1.0, "lookback": 24, "transforms": [{"op": "identity"}],
            }]},
            "trending": None, "mean_reversion": None, "chop": None,
        },
    },
    "aux_feeds": [],
}


def _bars() -> pd.DataFrame:
    close = [100.0 + 8.0 * math.sin(i / 11.0) + 0.05 * i for i in range(N_BARS)]
    return pd.DataFrame({"timestamp": pd.date_range(START, periods=N_BARS, freq="1h"), "open": close,
                         "high": [c * 1.001 for c in close], "low": [c * 0.999 for c in close], "close": close,
                         "volume": [10.0] * N_BARS})


def _funding_file(data_dir: Path, cut=None, cover_from=None) -> None:
    """An hourly funding file stamped at :30 past each hour (inside a bar, never on its start), its sign changing,
    and its coverage; `cut`: rows after it are left out (the coverage is unchanged)."""
    stamps = pd.date_range(START - pd.Timedelta(days=3) + pd.Timedelta(minutes=30), periods=(N_BARS + 96), freq="1h")
    df = pd.DataFrame({"timestamp": stamps, "funding_rate": [1e-5 * ((i % 7) - 3) for i in range(len(stamps))],
                       "mark_price": [None] * len(stamps)})
    if cut is not None:
        df = df[df["timestamp"] <= cut]
    df.to_csv(data_dir / FILE, index=False)
    coverage.record(data_dir, FILE, cover_from or stamps[0], stamps[-1], "synthetic (test)")


@pytest.fixture
def no_exchange(monkeypatch):
    calls = []

    def _refuse(self, symbol, start, end):
        calls.append((symbol, start, end))
        raise AssertionError("the backtest called the exchange")

    monkeypatch.setattr(FundingRateFetcher, "_fetch_remote", _refuse)
    return calls


def _replay(tmp_dir: Path, data_dir: Path):
    from core.launcher import DEFAULT_INITIAL_BALANCE, Launcher, TradingParams
    from strategies.main_strategy import AdvancedStrategy

    config_path = tmp_dir / "strategy_config.json"
    config_path.write_text(json.dumps(_READS_FUNDING))
    launcher = Launcher()
    params = TradingParams(symbols=[SYMBOL], interval=INTERVAL, check_interval=INTERVAL, test_mode=True)
    stack = launcher._build_mock_stack(params, DEFAULT_INITIAL_BALANCE,
                                       trades_log_file=str(tmp_dir / "interim_trades.json"))
    stack.portfolio_state_tracker.output_dir = str(tmp_dir / "results")
    bars = _bars()
    stack.data_manager.fetch_historical_data = lambda symbol, start_date, end_date, exchange="binance", **kw: bars.copy()
    engine = BacktestEngine(
        data_manager=stack.data_manager, strategy=AdvancedStrategy(config_path=str(config_path)),
        execution_handler=stack.execution_handler, logger=launcher.logger, portfolio_info=stack.portfolio_info,
        portfolio_state_tracker=stack.portfolio_state_tracker, forecast_manager=stack.forecast_manager,
        risk_manager=stack.risk_manager, performance_tracker=stack.performance_tracker,
        price_fetch_interval=INTERVAL, candle_interval_seconds=INTERVAL, test_mode=True, symbols=[SYMBOL],
        initial_capital=DEFAULT_INITIAL_BALANCE, exchange="kraken", drop_feeds=[],
    )
    # The registry's own factory (the Kraken venue routes to krakenfutures), on the test's data folder.
    real = FEED_REGISTRY["funding_rate"]
    menu = {"funding_rate": lambda symbols, start, end, data_dir, exchange="binance", **kw:
            real(symbols, start, end, str(data_dir_), exchange, **kw)}
    data_dir_ = data_dir
    engine.load_data(start_date="2024-04-01", end_date="2024-04-12", extra_feeds=menu)
    fetcher = engine.data_manager._aux_feeds["funding_rate"].fetcher
    engine.simulate_on_loaded_data()
    run_dir = Path(engine._last_run_dir)
    return fetcher, pd.read_csv(run_dir / "bars.csv"), json.loads((run_dir / "manifest.json").read_text())


def test_outside_source_is_declared_by_each_fetcher():
    from data.fetchers import (FearGreedFetcher, KrakenFuturesAnalyticsFetcher, OtherCoinsFetcher, TakerVolumeFetcher,
                               WhaleFootprintFetcher)
    assert FundingRateFetcher.outside_source is True
    assert TakerVolumeFetcher.outside_source is True
    assert KrakenFuturesAnalyticsFetcher.outside_source is True
    from data.fetchers import MacroFetcher
    assert MacroFetcher.outside_source is True
    assert FearGreedFetcher.outside_source is True
    assert OtherCoinsFetcher.outside_source is False   # the run's other coins, from local files (2026-12-18)
    assert WhaleFootprintFetcher.outside_source is False


def test_backtest_reads_the_venue_file_never_the_exchange(tmp_path, no_exchange):
    data = tmp_path / "data"
    data.mkdir()
    _funding_file(data)
    fetcher, bars, manifest = _replay(tmp_path, data)
    assert no_exchange == []
    assert fetcher.remote is False and fetcher.exchange_id == "krakenfutures"
    assert fetcher.cache_key(SYMBOL) == FILE[:-4]
    assert bars["funding_rate"].notna().sum() > N_BARS * 0.9
    assert manifest["feeds"]["registered"] == ["funding_rate"] and manifest["feeds"]["dropped"] == []


def test_window_outside_coverage_stops_not_fetched(tmp_path, no_exchange):
    data = tmp_path / "data"
    data.mkdir()
    _funding_file(data, cover_from=START + pd.Timedelta(days=2))     # covered only from 2 days after the window opens
    with pytest.raises(DataNotFetched, match=f"{FILE}.*capture_krakenfutures_funding"):   # names its own data tool
        _replay(tmp_path, data)
    assert no_exchange == []


@pytest.mark.timeout(240)
def test_no_lookahead_a_rate_is_read_from_the_next_bar_and_a_cut_changes_nothing_before(tmp_path, no_exchange):
    full_dir, cut_dir = tmp_path / "full", tmp_path / "cut"
    full_dir.mkdir()
    cut_dir.mkdir()
    day = START + pd.Timedelta(days=6)
    _funding_file(full_dir)
    _funding_file(cut_dir, cut=day)
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    _, full, _ = _replay(tmp_path / "a", full_dir)
    _, cut, _ = _replay(tmp_path / "b", cut_dir)
    file = pd.read_csv(full_dir / FILE, parse_dates=["timestamp"])
    full["timestamp"] = pd.to_datetime(full["timestamp"])
    # A bar stamped T covers [T, T + 1 h) and decides at its close, T + 1 h. A funding rate accrues (2026-12-17,
    # FEED_AGG 'accrue'): the bar carries the rates in force during it, each weighted by the share of its hour it held
    # there (here the rows stamped T - 30 min and T + 30 min, half each), never a rate stamped at or after the close.
    for _, row in full.iloc[60:70].iterrows():
        start = row["timestamp"]
        close = start + pd.Timedelta(hours=1)
        s = file["timestamp"].tolist() + [file["timestamp"].iloc[-1] + pd.Timedelta(hours=1)]
        expected = sum(r * max(0.0, (min(s[k + 1], close) - max(s[k], start)) / pd.Timedelta(hours=1))
                       for k, r in enumerate(file["funding_rate"]) if s[k] < close)
        after = file[file["timestamp"] >= close]["funding_rate"].iloc[0]
        assert row["funding_rate"] == pytest.approx(expected)
        assert row["funding_rate"] != pytest.approx(after)
    # Cutting the file after D changes nothing before D: the funding values and the strategy's forecasts.
    before = pd.to_datetime(cut["timestamp"]) < day
    cols = [c for c in full.columns if c == "funding_rate" or "forecast" in c.lower()]
    assert cols and before.sum() > 100
    pd.testing.assert_frame_equal(full.loc[before.to_numpy(), cols].reset_index(drop=True),
                                  cut.loc[before.to_numpy(), cols].reset_index(drop=True))


def test_kraken_venue_drops_no_feed_and_funding_is_not_a_cost():
    from backtest.venue_resolver import resolve
    r = resolve("kraken", "perp")
    assert r["drop_feeds"] == []
    assert r["venue"]["funding_modelled"] is False


# ---------------------------------------------------------------------------
# The taker volume feeds (the data map's series 2): one row a day holding [day, day + 1 day)
# ---------------------------------------------------------------------------

def _taker_dm(interval):
    from data.data_manager import DataManager
    from data.feed_registry import FEED_AGG, FEED_DELAY_SECONDS, FEED_FILL, FEED_WINDOW_SECONDS

    class _Days:
        exchange_id = "binance"

        def get_data(self, symbol=None):
            days = pd.date_range("2024-01-01", periods=10, freq="D")
            return pd.DataFrame({"timestamp": days, "taker_buy_volume": [float(i) for i in range(10)],
                                 "taker_total_volume": [10.0] * 10})

        def cache_key(self, symbol):
            return "stub"

    dm = DataManager(symbols=[SYMBOL], interval_seconds=interval, mode="backtest")
    for name in ("taker_buy_volume", "taker_total_volume"):
        dm.register_feed(name=name, fetcher=_Days(), window_seconds=FEED_WINDOW_SECONDS[name], agg=FEED_AGG[name],
                         fill=FEED_FILL[name], delay_seconds=FEED_DELAY_SECONDS[name])
    return dm


def test_taker_volume_a_day_is_read_by_that_days_daily_bar_and_on_hourly_bars_from_its_end():
    days = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=10, freq="D"), "close": 1.0})
    enriched = _taker_dm(86400)._premerge_aux_feeds(SYMBOL, days)
    assert list(enriched["taker_buy_volume"]) == [float(i) for i in range(10)]   # the bar D reads the day D, closed
    # D6 (2026-12-20; before: refused): on hourly bars, day D is read from the bar closing at D + 1 day (its end, its
    # publication) and by the next day's hours, never by an hour of day D itself
    hours = pd.DataFrame({"timestamp": pd.date_range("2024-01-02", periods=48, freq="h"), "close": 1.0})
    got = _taker_dm(3600)._premerge_aux_feeds(SYMBOL, hours).set_index("timestamp")["taker_buy_volume"]
    assert got[pd.Timestamp("2024-01-02 00:00")] == 0.0          # day 01-01 (0.0; read from its end, 01-02 00:00)
    assert got[pd.Timestamp("2024-01-02 22:00")] == 0.0
    assert got[pd.Timestamp("2024-01-02 23:00")] == 1.0          # the bar closing at 01-03 00:00 reads day 01-02
    assert (got[pd.Timestamp("2024-01-03 00:00"):pd.Timestamp("2024-01-03 22:00")] == 1.0).all()


def test_every_daily_feed_declares_its_day():
    """The taker volume's and the perpetual's feeds hold one day each: declared with a one-day window, so a shorter bar
    reads a day only from its end (D6; the test above shows it)."""
    from data.feed_registry import FEED_WINDOW_SECONDS, PERP_FEEDS, TAKER_FEEDS
    assert all(FEED_WINDOW_SECONDS[n] == 86400 for n in (*TAKER_FEEDS, *PERP_FEEDS))


def test_taker_volume_a_bar_of_two_days_adds_its_two_days():
    # 2-day bars on the engine's grid (from the epoch: 2024-01-02 starts one; the feed's days run 2024-01-01 to 01-10)
    two = pd.DataFrame({"timestamp": pd.date_range("2024-01-02", periods=4, freq="2D"), "close": 1.0})
    enriched = _taker_dm(172800)._premerge_aux_feeds(SYMBOL, two)
    assert list(enriched["taker_buy_volume"]) == [1.0 + 2.0, 3.0 + 4.0, 5.0 + 6.0, 7.0 + 8.0]
    assert list(enriched["taker_total_volume"]) == [20.0] * 4


def test_a_macro_close_is_stamped_when_fred_publishes_it():
    """Each FRED row is stamped at 23:00 UTC of the next trading day (when FRED has it), so the feed needs no delay;
    checked on the real files where present."""
    from data.feed_registry import FEED_DELAY_SECONDS, FEED_WINDOW_SECONDS, MACRO_FEEDS
    assert all(FEED_DELAY_SECONDS[n] == 0 and FEED_WINDOW_SECONDS[n] == 0 for n in MACRO_FEEDS)
    f = PROJECT_ROOT / "local_data" / "fred_SP500_1d.csv"
    if not f.exists():
        pytest.skip("no S&P 500 file here")
    x = pd.read_csv(f, parse_dates=["timestamp", "date"])
    assert (x["timestamp"].dt.hour == 23).all()
    assert (x["timestamp"] > x["date"] + pd.Timedelta(hours=23)).all()           # at least the next day
    assert (x["timestamp"].iloc[:-1].dt.normalize().to_numpy() == x["date"].iloc[1:].to_numpy()).all()   # = next row


def test_the_funding_files_say_which_days_are_krakens_own():
    """The real files (skipped where absent): each funding file's coverage names its sources, Kraken's own range
    after the stand-in's, so a result can be read on Kraken's own period alone; the ten coins where Binance is a poor
    stand-in (funding_overlap.json) say so in their stand-in's source."""
    data = PROJECT_ROOT / "local_data"
    files = coverage.load(data)
    btc = files.get(FILE)
    if not btc:
        pytest.skip("no funding file for BTCUSD here")
    kraken = [e for e in btc if e["source"].startswith("FundingRateFetcher")]
    stand_in = [e for e in btc if e["source"].startswith("Binance USD-M")]
    assert kraken and stand_in and min(e["start"] for e in kraken) >= max(e["start"] for e in stand_in)
    assert "POOR STAND-IN" not in stand_in[0]["source"]
    for coin in ("AAVE", "ALGO", "CRV", "FIL", "GRT", "INJ", "LDO", "LTC", "NEAR", "ONDO"):
        entries = files.get(f"krakenfutures_{coin}USD_funding_1h.csv", [])
        assert any("POOR STAND-IN" in e["source"] for e in entries if e["source"].startswith("Binance USD-M")), coin


# ---------------------------------------------------------------------------
# Bitcoin's DVOL (Deribit), market-wide: each day's value stamped at the day's end
# ---------------------------------------------------------------------------

def test_dvol_rows_are_stamped_at_their_days_end(monkeypatch):
    from data.fetchers import dvol_fetcher as D
    day = 1_700_006_400_000          # 2023-11-15 00:00 UTC, in ms
    pages = [{"result": {"data": [[day, 50.0, 52.0, 49.0, 51.0], [day + 86_400_000, 51.0, 53.0, 50.0, 52.5]],
                         "continuation": None}}]
    monkeypatch.setattr(D, "_get", lambda url, tries=4: pages[0])
    x = D.DvolFetcher("2023-11-01", "2023-12-01", feed="dvol")._fetch_remote("dvol", "2023-11-01", "2023-12-01")
    assert list(x["timestamp"]) == [pd.Timestamp("2023-11-16"), pd.Timestamp("2023-11-17")]   # the candles' closes
    assert list(x["date"]) == ["2023-11-15", "2023-11-16"] and list(x["dvol"]) == [51.0, 52.5]
    from data.feed_registry import FEED_AGG, FEED_DELAY_SECONDS, FEED_FILL, FEED_WINDOW_SECONDS
    assert (FEED_WINDOW_SECONDS["dvol"], FEED_DELAY_SECONDS["dvol"], FEED_AGG["dvol"], FEED_FILL["dvol"]) == \
        (0, 0, "last", "carry_forward")


def test_dvol_file_rows_close_their_day():
    import os
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "local_data",
                        "deribit_DVOL_BTC_1d.csv")
    if not os.path.exists(path):
        pytest.skip("the DVOL file is not on disk")
    x = pd.read_csv(path, parse_dates=["timestamp"])
    assert (x["timestamp"] == pd.to_datetime(x["date"]) + pd.Timedelta(days=1)).all()
