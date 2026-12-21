"""
The trade count as a feed on the run's bar (2026-12-17, the data map: data/fetchers/trade_count_fetcher.py).

Pins: (1) the fetcher is computed from the local price file (not an outside source) and needs the run's bar; (2) on
the run's bar it adds up the counts of the file's rows inside each bar, from the file the price path reads (the largest
file bar dividing the run's bar), inside its coverage; (3) a window outside the file's coverage stops (DataNotFetched),
as the price; (4) no lookahead: cutting the file after a day D changes no bar's count before D.
Synthetic files only.
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data import coverage  # noqa: E402
from data.coverage import DataNotFetched  # noqa: E402
from data.feed_registry import BAR, FEED_REGISTRY, FEED_WINDOW_SECONDS  # noqa: E402
from data.fetchers import TradeCountFetcher  # noqa: E402


def _hourly_file(d: Path, hours=96, cut=None):
    t = pd.date_range("2024-03-01", periods=hours, freq="h")
    df = pd.DataFrame({"timestamp": t, "open": 1.0, "high": 1.0, "low": 1.0, "close": 1.0, "volume": 1.0,
                       "number_of_trades": [float(i % 5 + 1) for i in range(hours)]})
    if cut is not None:
        df = df[df["timestamp"] <= cut]
    df.to_csv(d / "kraken_BTCUSD_1h.csv", index=False)
    coverage.record(d, "kraken_BTCUSD_1h.csv", t[0], t[-1], "synthetic (test)")


def _fetch(d: Path, bar, start="2024-03-01", end="2024-03-04"):
    f = FEED_REGISTRY["trade_count"](["BTCUSD"], start, end, str(d), exchange="kraken", bar_seconds=bar)
    return f, f.get_data("BTCUSD")


def test_declared_as_a_local_feed_on_the_runs_bar():
    assert TradeCountFetcher.outside_source is False
    assert FEED_WINDOW_SECONDS["trade_count"] == BAR


def test_four_hour_bars_add_their_hours(tmp_path):
    _hourly_file(tmp_path)
    f, d = _fetch(tmp_path, 4 * 3600)
    assert f.cache_key("BTCUSD") == "kraken_BTCUSD_1h"           # the price path's file for 4-hour bars
    counts = [float(i % 5 + 1) for i in range(96)]
    assert list(d["trade_count"]) == [sum(counts[k:k + 4]) for k in range(0, 96, 4)]
    assert list(d["timestamp"]) == list(pd.date_range("2024-03-01", periods=24, freq="4h"))


def test_outside_coverage_stops(tmp_path):
    _hourly_file(tmp_path)
    with pytest.raises(DataNotFetched):
        _fetch(tmp_path, 4 * 3600, start="2024-02-20")


def test_no_lookahead_a_cut_changes_nothing_before(tmp_path):
    full, cut = tmp_path / "full", tmp_path / "cut"
    full.mkdir()
    cut.mkdir()
    day = pd.Timestamp("2024-03-03")
    _hourly_file(full)
    _hourly_file(cut, cut=day - pd.Timedelta(hours=1))
    _, a = _fetch(full, 4 * 3600)
    _, b = _fetch(cut, 4 * 3600)
    a, b = a[a["timestamp"] < day].reset_index(drop=True), b[b["timestamp"] < day].reset_index(drop=True)
    pd.testing.assert_frame_equal(a, b)
