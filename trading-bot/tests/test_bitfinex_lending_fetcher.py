"""
Bitfinex's dollar lending rate, the data side (2026-12-18, session C of the night: data/fetchers/
bitfinex_lending_fetcher.py, tools/fetch_bitfinex_lending.py; strategy_designer_v2/steps_cards/common/data_map.md #38).

Pins: (1) each day's row is stamped at the day's end, holds the candle's CLOSE (Bitfinex's order: time, open, close,
high, low, volume), and the current day is never written; (2) the stored file: every stamp is its day + 1 day, in
order, the value a rate per day, never below 0; (3) its days are in the coverage, so a backtest reads them inside it only.
No network (the call is replaced).
"""
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data import coverage  # noqa: E402
from data.fetchers import bitfinex_lending_fetcher as blf  # noqa: E402

LOCAL = PROJECT_ROOT / "local_data"


def test_rows_are_closes_stamped_at_the_day_end_and_today_is_not_written(monkeypatch):
    today = pd.Timestamp.now(tz="UTC").normalize().tz_localize(None)
    ms = lambda t: int(t.timestamp() * 1000)
    rows = [[ms(today - pd.Timedelta(days=2)), 1.0, 2.0, 3.0, 0.5, 9.0],
            [ms(today - pd.Timedelta(days=1)), 1.1, 2.1, 3.1, 0.6, 9.0],
            [ms(today), 1.2, 2.2, 3.2, 0.7, 9.0]]                  # today's candle: still moving
    monkeypatch.setattr(blf, "_get", lambda url, tries=4: rows)
    f = blf.BitfinexLendingFetcher("2016-08-01", str(today.date()), data_dir="/nonexistent")
    x = f._fetch_remote("bitfinex_usd_lending", today - pd.Timedelta(days=5), today)
    assert list(x["timestamp"]) == [today - pd.Timedelta(days=1), today]          # each day's end
    assert list(x["bitfinex_usd_lending"]) == [2.0, 2.1]                           # the closes
    assert list(x["date"]) == [str((today - pd.Timedelta(days=2)).date()), str((today - pd.Timedelta(days=1)).date())]


def test_the_stored_file_is_stamped_at_each_days_end_and_covered():
    d = pd.read_csv(LOCAL / "bitfinex_fUSD_p30_1d.csv", parse_dates=["timestamp", "date"])
    assert len(d) > 3700
    assert (d["timestamp"] == d["date"] + pd.Timedelta(days=1)).all()
    assert d["timestamp"].is_monotonic_increasing and d["timestamp"].is_unique
    assert (d["bitfinex_usd_lending"] >= 0).all()   # 31 days at exactly 0, all 2016-2017 (loans traded at 0 then)
    assert coverage.missing(LOCAL, "bitfinex_fUSD_p30_1d.csv", d["timestamp"].iloc[0], d["timestamp"].iloc[-1]) == []
