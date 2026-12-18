"""
The US yields, the data side (2026-12-18, session C of the night: data/fetchers/macro_fetcher.py DATA_SERIES,
tools/fetch_macro.py --feeds; strategy_designer_v2/steps_cards/common/data_map.md #11).

Pins: (1) a data-only series has no feed name (data/feed_registry.py reads SERIES only), so nothing that runs changes;
(2) the stored files are point in time by their stamps: each close of day D is stamped at 23:00 UTC of the next row's
date (the next US trading day, when FRED publishes it), never on or before D; (3) their days are in the coverage.
The yields are not revised by FRED (2016-2021 as published on 2022-01-03 equal today's on 1,501 of 1,501 days,
runs/night_20261218/data_mechanism/fred_more.json): their file needs no vintages.
"""
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data import coverage  # noqa: E402
from data.feed_registry import FEED_REGISTRY  # noqa: E402
from data.fetchers.macro_fetcher import DATA_SERIES, SERIES  # noqa: E402

LOCAL = PROJECT_ROOT / "local_data"


def test_data_only_series_have_no_feed_name():
    assert not set(DATA_SERIES) & set(FEED_REGISTRY)
    assert not set(DATA_SERIES) & set(SERIES)


def test_each_yield_is_stamped_when_fred_publishes_it_and_is_covered():
    for name, sid in DATA_SERIES.items():
        d = pd.read_csv(LOCAL / f"fred_{sid}_1d.csv", parse_dates=["timestamp", "date"])
        assert len(d) > 2700, sid
        nxt = d["date"].shift(-1)
        body = d.iloc[:-1]
        assert (body["timestamp"] == nxt.iloc[:-1] + pd.Timedelta(hours=23)).all(), sid   # the next trading day, 23:00
        assert (d["timestamp"] > d["date"] + pd.Timedelta(hours=23)).all(), sid             # never on the day itself
        assert d["timestamp"].is_monotonic_increasing and d[name].notna().all(), sid
        assert coverage.missing(LOCAL, f"fred_{sid}_1d.csv", d["timestamp"].iloc[0], d["timestamp"].iloc[-1]) == [], sid
