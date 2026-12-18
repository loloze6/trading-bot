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
      D2 and D5 are fixed on this branch (2026-12-18, data_manager.accrue_on_grid): their tests pass, unmarked;
      D1, D3, D4 fixed by session B (merged 2026-12-18): their tests read B's mechanism (a feed's declared scope;
      write_bars_csv's full_precision; feed_data_sha256 in the manifest's feeds block) and pass, unmarked.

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


@pytest.mark.parametrize("feed", OUTSIDE_FEEDS)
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
    # D1's fix (session B, merged 2026-12-18): a feed declares its scope (feed_registry.FEED_SCOPE); a per-coin feed
    # with no rows for a coin is empty for it
    dm.register_feed("x", TwoCoins(), window_seconds=0, agg="last", fill="carry_forward", scope="per coin")
    bars = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=5, freq="D"), "open": 1.0, "high": 1.0,
                         "low": 1.0, "close": 1.0, "volume": 1.0})
    got = dm._premerge_aux_feeds("BBBUSD", bars)["x"]
    assert got.isna().all(), list(got)


def _funding_grid(rows, bar_s):
    """The funding feed's rows on the bar grid, by the engine's own transform (DataManager._feed_on_grid) and the
    feed's declarations, then joined to bars as the backtest's pre-merge does."""
    from data.data_manager import AuxFeedConfig
    from data.fetchers.funding_rate_fetcher import FundingRateFetcher
    dm = DataManager([SYMBOL], interval_seconds=bar_s, mode="backtest")
    feed = AuxFeedConfig(fetcher=FundingRateFetcher("2024-01-01", "2024-01-05", symbols=[SYMBOL],
                                                    exchange_id="krakenfutures", localStorage=False,
                                                    data_dir=str(LOCAL)),
                         column="funding_rate", window_seconds=0, agg=FEED_AGG["funding_rate"],
                         fill=FEED_FILL["funding_rate"], delay_seconds=FEED_DELAY_SECONDS["funding_rate"])
    grid, _ = dm._feed_on_grid("funding_rate", feed, rows)
    bars = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=4 * 86400 // bar_s, freq=f"{bar_s}s")})
    return pd.merge_asof(bars, grid, on="timestamp", direction="backward").set_index("timestamp")["funding_rate"]


def test_a_rate_past_its_last_row_is_empty_never_the_last_bars_sum():
    """D2 (fixed 2026-12-18): two days of hourly rows, then nothing: day 3 and 4 are empty (before: day 2's sum)."""
    rows = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=48, freq="h"),
                         "funding_rate": np.r_[np.full(24, 1e-5), np.r_[np.full(23, 1e-5), 5e-5]]})
    day = _funding_grid(rows, 86400)
    assert abs(day.iloc[0] - 24e-5) < 1e-15 and abs(day.iloc[1] - (23e-5 + 5e-5)) < 1e-15
    assert day.iloc[2:].isna().all(), list(day)


def test_a_rate_row_is_in_force_for_its_sources_own_period():
    """D5 (fixed 2026-12-18): a stand-in's 8-hour row (stored per hour) counts 8 hours whether or not the next row is
    there yet; a missing hour of an hourly source is empty, not the previous rate; regular hourly rows unchanged."""
    eight = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=6, freq="8h"),
                          "funding_rate": [1e-5, 2e-5, 3e-5, 1e-5, 2e-5, 3e-5]})
    day = _funding_grid(eight, 86400)
    # each day's three rows count 8 hours each, the last (day 2, 16:00) too, though no row follows it; then empty
    assert abs(day.iloc[0] - 8 * 6e-5) < 1e-15 and abs(day.iloc[1] - 8 * 6e-5) < 1e-15 and pd.isna(day.iloc[2])
    hours = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=48, freq="h"), "funding_rate": 1e-5})
    hours = hours.drop(index=[10])                                              # 10:00 missing
    h = _funding_grid(hours, 3600)
    assert pd.isna(h[pd.Timestamp("2024-01-01 10:00")])
    assert (h[h.index != pd.Timestamp("2024-01-01 10:00")].iloc[:47] == 1e-5).all()


def test_the_record_keeps_a_feeds_value(tmp_path):
    from reporting.run_artifact import write_bars_csv
    df = pd.DataFrame({"timestamp": ["2024-01-01"], "close": [1.0], "funding_rate": [1.25e-5]})
    write_bars_csv(tmp_path, df, full_precision=["funding_rate"])   # D3's fix (session B): the run's feeds whole
    back = pd.read_csv(tmp_path / "bars.csv")["funding_rate"].iloc[0]
    assert abs(back - 1.25e-5) < 1e-12, back


def test_the_manifest_tells_two_feed_files_apart():
    from reporting.run_artifact import feed_data_sha256 as data_sha256   # D4's fix (session B): each feed's own hash
    a = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=3, freq="D"), "open": 1.0, "high": 1.0,
                      "low": 1.0, "close": 1.0, "volume": 1.0, "funding_rate": [1e-5, 2e-5, 3e-5]})
    b = a.assign(funding_rate=[9e-5, 9e-5, 9e-5])
    assert data_sha256(a, ["funding_rate"]) != data_sha256(b, ["funding_rate"])


@pytest.mark.parametrize("feed,file,lag_days", [("bitfinex_usd_lending", "bitfinex_fUSD_p30_1d.csv", 1),
                                                 ("wiki_views", "wikipedia_BTCUSD_views_1d.csv", 2)])
def test_the_new_feeds_read_their_day_when_it_is_known(feed, file, lag_days):
    """The feeds named in the merge (2026-12-18): on daily bars, the bar of day D (decided at D + 1 day, 00:00) reads
    the value of day D - lag: the lending rate's day ends at D's start (stamped there), Wikipedia's day D - 2 is stamped
    at D's start (published during D - 1). Never a later day's."""
    rows = pd.read_csv(LOCAL / file, parse_dates=["timestamp", "date"]).set_index("date")[feed]
    got = _view(feed, 86400, "2024-01-01", "2024-03-31")
    n = 0
    for t, v in got.items():
        day = t - pd.Timedelta(days=lag_days)
        if day in rows.index:
            assert v == rows[day], (t, v, rows[day])
            n += 1
    assert n >= 80
