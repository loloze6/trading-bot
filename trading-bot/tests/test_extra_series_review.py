"""
The review of how the bot takes a series that is not its coin's own bars (2026-12-18, session C of the night:
strategy_designer_v2/steps_cards/common/extra_series.md, "The elements").

Pins, on the real local files where they exist:
  (1) every series read from outside is point in time through the WHOLE feed path (bucket, delay, agg, fill, the
      join): cutting its file at a day D changes no value on a bar that closes at or before D. One test for every
      such feed of FEED_REGISTRY (the per-feed tests pinned it for funding and the trade count only);
  (2) the four declarations exist for every feed of both registries (window, agg, fill, delay: deny by default);
  (3) the review's defects, each as an xfail(strict=True) naming the card's row: it starts passing (and so fails
      here) when the mechanism is fixed, and the fix then removes the mark:
      D1 a per-coin feed with no rows for a coin takes another coin's rows (DataManager._premerge_aux_feeds);
      D2 a rate that accrues, past its file's last row, carries the last bar's SUM (agg 'accrue' + 'carry_forward');
      D3 bars.csv rounds every column to 6 decimals: an hourly funding rate (about 1e-5) loses its digits;
      D4 the run's manifest hashes the prices only: two runs on different feed files cannot be told apart;
      D5 a rate row is in force until the next row: the last stand-in 8-hour row before a cut counts one hour.

Why this can't leak: it reads stored files and runs no strategy.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data.data_manager import DataManager, accrue_on_grid  # noqa: E402
from data.feed_registry import (BAR, FEED_AGG, FEED_DELAY_SECONDS, FEED_FILL, FEED_REGISTRY,  # noqa: E402
                                FEED_WINDOW_SECONDS, RESERVED_FEED_REGISTRY)

LOCAL = PROJECT_ROOT / "local_data"
SYMBOL = "BTCUSD"


def _view(feed, bar_s, start, end, cut=None):
    """{bar start: value of `feed`} as a strategy receives it at each bar's close (the engine's registration, pre-merge
    and per-bar attach); `cut`: the feed's rows stamped at or after it are dropped (the file as it was at that time)."""
    dm = DataManager([SYMBOL], interval_seconds=bar_s, mode="backtest")
    price = dm.fetch_historical_data(SYMBOL, start, end, exchange="kraken")
    f = FEED_REGISTRY[feed]([SYMBOL], start, end, data_dir=str(LOCAL), exchange="kraken")
    f.remote, f.localStorage = False, True
    if cut is not None:
        get = f.get_data

        def cut_get(symbol=None):
            d = get(symbol)
            if isinstance(d, dict):
                return {k: v[v["timestamp"] < cut] for k, v in d.items()}
            return d[d["timestamp"] < cut] if len(d) else d
        f.get_data = cut_get
    dm.register_feed(feed, f, window_seconds=FEED_WINDOW_SECONDS[feed], agg=FEED_AGG[feed], fill=FEED_FILL[feed],
                     delay_seconds=FEED_DELAY_SECONDS[feed], required=True)
    dm.historical_data = {SYMBOL: price}
    seen = {}
    dm._strategy_callback = lambda s, c: seen.__setitem__(
        pd.Timestamp(c.start_time), dm.get_data_history(s, 1).iloc[-1][feed])
    dm.initialize()
    while dm.has_more_data(SYMBOL):
        dm.process_next_tick(SYMBOL)
        dm._cursor[SYMBOL] += 1
    return seen


OUTSIDE_FEEDS = [n for n in FEED_REGISTRY if FEED_WINDOW_SECONDS[n] != BAR
                 and getattr(FEED_REGISTRY[n]([SYMBOL], "2024-01-01", "2024-01-02", str(LOCAL), exchange="kraken"),
                             "outside_source", False)]


D5 = pytest.mark.xfail(strict=True, reason="D5 (common/extra_series.md): a rate row is in force until the NEXT row, so "
                                          "the last 8-hour stand-in row of a bar counts 1 hour when the next row is "
                                          "not there yet (the value of the bar at the file's edge depends on it)")


@pytest.mark.parametrize("feed", [pytest.param(n, marks=D5) if FEED_AGG[n] == "accrue" else n for n in OUTSIDE_FEEDS])
def test_cutting_a_feeds_file_changes_no_earlier_bar(feed):
    """(1) A daily bar [T, T + 1 day) closing at or before the cut D reads the same value with or without the rows
    stamped from D on. Window 2024-01 to 2024-03 (inside every BTC feed file's coverage), D = 2024-02-15."""
    start, end, cut = "2024-01-01", "2024-03-31", pd.Timestamp("2024-02-15")
    full = _view(feed, 86400, start, end)
    part = _view(feed, 86400, start, end, cut=cut)
    before = [t for t in full if t + pd.Timedelta(days=1) <= cut]  # noqa
    assert len(before) >= 40
    diff = [t for t in before if not (full[t] == part[t] or (pd.isna(full[t]) and pd.isna(part[t])))]
    assert diff == [], f"{feed}: {len(diff)} bars before the cut changed, first {diff[:3]}"
    assert any(pd.notna(full[t]) for t in before), f"{feed}: no value at all (the test reads nothing)"


def test_every_feed_declares_its_four_rules():
    """(2) window, agg, fill and delay, for every feed of both registries."""
    for name in list(FEED_REGISTRY) + list(RESERVED_FEED_REGISTRY):
        for table in (FEED_WINDOW_SECONDS, FEED_AGG, FEED_FILL, FEED_DELAY_SECONDS):
            assert name in table, name


@pytest.mark.xfail(strict=True, reason="D1 (common/extra_series.md): a per-coin feed with no rows for a coin takes "
                                       "the first coin's rows; to be fixed in the feed mechanism")
def test_a_coin_without_rows_never_gets_another_coins_rows():
    from data.fetchers.base_fetcher import BaseFetcher

    class TwoCoins(BaseFetcher):
        def __init__(self):
            self.exchange_id = "binance"
            self.data = {"AAAUSD": pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=5, freq="D"),
                                                 "x": [1.0, 2.0, 3.0, 4.0, 5.0]}),
                         "BBBUSD": pd.DataFrame(columns=["timestamp", "x"])}

        def get_data(self, symbol=None):
            return self.data if symbol is None else self.data.get(symbol, pd.DataFrame())

        def cache_key(self, symbol=None):
            return f"t_{symbol}"

        def _fetch_remote(self, *a):
            return pd.DataFrame()

    dm = DataManager(["AAAUSD", "BBBUSD"], interval_seconds=86400, mode="backtest")
    dm.register_feed("x", TwoCoins(), window_seconds=0, agg="last", fill="carry_forward")
    bars = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=5, freq="D"), "open": 1.0, "high": 1.0,
                         "low": 1.0, "close": 1.0, "volume": 1.0})
    got = dm._premerge_aux_feeds("BBBUSD", bars)["x"]
    assert got.isna().all(), list(got)


@pytest.mark.xfail(strict=True, reason="D2 (common/extra_series.md): past a rate file's last row a daily bar carries "
                                       "the last day's sum; the rule says the last rate stays in force (or empty)")
def test_a_rate_past_its_last_row_is_not_the_last_bars_sum():
    rows = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=48, freq="h"),
                         "funding_rate": np.r_[np.full(24, 1e-5), np.r_[np.full(23, 1e-5), 5e-5]]})
    g = accrue_on_grid(rows, "funding_rate", 3600, 86400)
    grid = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=4, freq="D")})
    m = pd.merge_asof(grid, g, on="timestamp", direction="backward")
    m["funding_rate"] = m["funding_rate"].ffill()        # FEED_FILL 'carry_forward', as _feed_on_grid does
    day3 = m.loc[2, "funding_rate"]
    assert pd.isna(day3) or abs(day3 - 24 * 5e-5) < 1e-12, day3   # the last rate in force all day, or nothing


@pytest.mark.xfail(strict=True, reason="D3 (common/extra_series.md): bars.csv is rounded to 6 decimals")
def test_the_record_keeps_a_feeds_value(tmp_path):
    from reporting.run_artifact import write_bars_csv
    df = pd.DataFrame({"timestamp": ["2024-01-01"], "close": [1.0], "funding_rate": [1.25e-5]})
    write_bars_csv(tmp_path, df)
    back = pd.read_csv(tmp_path / "bars.csv")["funding_rate"].iloc[0]
    assert abs(back - 1.25e-5) < 1e-12, back


@pytest.mark.xfail(strict=True, reason="D4 (common/extra_series.md): the manifest's data hash covers OHLCV only")
def test_the_manifest_tells_two_feed_files_apart():
    from reporting.run_artifact import data_sha256
    a = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=3, freq="D"), "open": 1.0, "high": 1.0,
                      "low": 1.0, "close": 1.0, "volume": 1.0, "funding_rate": [1e-5, 2e-5, 3e-5]})
    b = a.assign(funding_rate=[9e-5, 9e-5, 9e-5])
    assert data_sha256(a) != data_sha256(b)
