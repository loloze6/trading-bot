"""D6 (the operator, 2026-12-20; strategy_designer_v2/steps_cards/common/extra_series.md 4b): a series whose row
covers a longer period than the bar (a day's volume on hourly or 4-hour bars) is read from its publication time (its
stamp + its period + its declared delay), from the first bar that closes at or after it, and kept until the next row
(a count: at most one period). Before: refused (AuxFeedCausalityError). On real files.

Why this can't leak: the tests read stored files and run no strategy; the publication test checks that no bar closing
before a row's publication shows it.
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from data.feed_registry import FEED_DELAY_SECONDS, FEED_FILL, FEED_WINDOW_SECONDS  # noqa: E402
from test_extra_series_review import LOCAL, OUTSIDE_FEEDS, _view  # noqa: E402

DAY = pd.Timedelta(days=1)
COUNTS = [n for n in OUTSIDE_FEEDS if isinstance(FEED_WINDOW_SECONDS[n], int) and FEED_WINDOW_SECONDS[n] > 3600]


def _rows(feed):
    """{stamp: value} of the feed's BTC file, as its fetcher reads it."""
    from data.feed_registry import FEED_REGISTRY
    f = FEED_REGISTRY[feed](["BTCUSD"], "2024-01-01", "2024-03-01", data_dir=str(LOCAL), exchange="kraken")
    f.remote, f.localStorage = False, True
    d = f.get_data("BTCUSD")
    d = d.get("BTCUSD") if isinstance(d, dict) else d
    return pd.Series(d[feed].to_numpy(), index=pd.to_datetime(d["timestamp"]))


def test_the_daily_counts_are_the_coarser_series():
    assert {"perp_buy_volume", "liquidation_volume", "taker_buy_volume"} <= set(COUNTS)


@pytest.mark.parametrize("bar_h", [1, 4])
@pytest.mark.parametrize("feed", ["perp_buy_volume", "open_interest", "taker_buy_volume"])
def test_a_days_value_appears_at_its_publication_never_before(feed, bar_h):
    """Each day D's row (stamped at D's start, covering [D, D + 1 day), delay 0) is first read by the bar that closes
    at D + 1 day, and by every bar of the next day; no bar closing before D + 1 day shows it."""
    bar = pd.Timedelta(hours=bar_h)
    rows = _rows(feed)
    rows = rows[(rows.index >= "2024-01-02") & (rows.index < "2024-02-20")]
    got = _view(feed, bar_h * 3600, "2024-01-01", "2024-02-29")
    seen = pd.Series(got)
    n = 0
    for stamp, value in rows.items():
        pub = stamp + DAY + pd.Timedelta(seconds=FEED_DELAY_SECONDS[feed])
        first = pub - bar                                   # the bar [pub - bar, pub) closes at pub
        before = seen[(seen.index < first) & (seen.index >= first - DAY)]
        assert not (before == value).all() or value != value, (feed, stamp)   # not all of the day before equals it
        assert seen[first] == value, (feed, stamp, first, seen[first], value)
        assert seen[first - bar] != value or rows.get(stamp - DAY) == value, (feed, stamp)
        assert (seen[(seen.index >= first) & (seen.index < first + DAY)] == value).all(), (feed, stamp)
        n += 1
    assert n >= 45


@pytest.mark.parametrize("bar_h", [1, 4])
@pytest.mark.parametrize("feed", OUTSIDE_FEEDS)
def test_cutting_a_feeds_file_changes_no_earlier_bar_on_shorter_bars(feed, bar_h):
    """The cut test (test_extra_series_review.py) on 1-hour and 4-hour bars, for every feed read from outside (the
    daily counts were refused there before D6): a bar closing at or before the cut D reads the same value with or
    without the rows stamped from D on."""
    start, end, cut = "2024-01-15", "2024-02-29", pd.Timestamp("2024-02-15")
    full = _view(feed, bar_h * 3600, start, end)
    part = _view(feed, bar_h * 3600, start, end, cut=cut)
    before = [t for t in full if t + pd.Timedelta(hours=bar_h) <= cut]
    assert len(before) >= 100
    diff = [t for t in before if not (full[t] == part[t] or (pd.isna(full[t]) and pd.isna(part[t])))]
    assert diff == [], f"{feed}: {len(diff)} bars before the cut changed, first {diff[:3]}"
    assert any(pd.notna(full[t]) for t in before), f"{feed}: no value at all (the test reads nothing)"


def test_a_count_with_a_missing_day_is_empty_that_day_never_the_day_before():
    """fill 'none': a day without a row leaves the next day's bars empty (kept at most one period)."""
    from data.data_manager import AuxFeedConfig, DataManager
    dm = DataManager(["X"], interval_seconds=3600, mode="backtest")
    feed = AuxFeedConfig(fetcher=None, column="v", window_seconds=86400, agg="sum", fill="none", delay_seconds=0)
    rows = pd.DataFrame({"timestamp": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-04"], utc=True),
                         "v": [1.0, 2.0, 4.0]})
    grid, window = dm._feed_on_grid("v", feed, rows)
    s = grid.set_index("timestamp")["v"]
    assert window == 3600
    assert s[pd.Timestamp("2024-01-01 23:00", tz="UTC")] == 1.0        # the bar closing at 01-02 00:00
    assert s[pd.Timestamp("2024-01-02 22:00", tz="UTC")] == 1.0        # all of the next day
    assert s[pd.Timestamp("2024-01-02 23:00", tz="UTC")] == 2.0
    assert pd.isna(s[pd.Timestamp("2024-01-03 23:00", tz="UTC")])     # day 01-03 has no row: empty
    assert s[pd.Timestamp("2024-01-04 23:00", tz="UTC")] == 4.0
    assert s.index.max() == pd.Timestamp("2024-01-05 22:00", tz="UTC")  # the last row kept one period, no more


def test_live_reads_a_coarser_series_as_the_backtest_does():
    """The live attach (rows pushed as they are published: push_feed_rows) gives each hourly bar the value the
    backtest's pre-merge gives it, through the same _feed_on_grid; a day's row pushed only once published is never
    seen by an earlier bar."""
    from data.data_manager import DataManager
    days = pd.date_range("2024-01-01", periods=5, freq="D", tz="UTC")
    rows = pd.DataFrame({"timestamp": days, "v": [1.0, 2.0, 3.0, 4.0, 5.0]})
    bars = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", "2024-01-05 23:00", freq="h", tz="UTC")})
    bars["close"] = 1.0
    live = DataManager(["XUSD"], interval_seconds=3600, mode="live")
    live.register_feed("v", fetcher=None, window_seconds=86400, agg="sum", fill="none")
    got = []
    for _, bar in bars.iterrows():                           # each bar closes; the rows published by then are pushed
        close = bar["timestamp"] + pd.Timedelta(hours=1)
        live.push_feed_rows("v", rows[rows["timestamp"] + pd.Timedelta(days=1) <= close])
        got.append(live._attach_aux_columns("XUSD", bars[bars["timestamp"] <= bar["timestamp"]])["v"].iloc[-1])
    back = DataManager(["XUSD"], interval_seconds=3600, mode="backtest")
    back.register_feed("v", fetcher=None, window_seconds=86400, agg="sum", fill="none")
    grid, window = back._feed_on_grid("v", back._aux_feeds["v"], rows)
    want = pd.merge_asof(bars, grid, on="timestamp")["v"]
    want[bars["timestamp"] > grid["timestamp"].max()] = float("nan")
    got = pd.Series(got)
    assert ((got == want) | (got.isna() & want.isna())).all()
    assert got.iloc[22] != got.iloc[22] and got.iloc[23] == 1.0       # day 01-01 first read at the bar closing 01-02
