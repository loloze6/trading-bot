"""
Wikipedia views, the data side (2026-12-18, session C of the night: data/fetchers/wikipedia_views_fetcher.py,
tools/fetch_wikipedia_views.py; strategy_designer_v2/steps_cards/common/data_map.md #3).

Pins: (1) a day's views are the article's and every redirect's, summed; a day without a row in the API is 0; each day D
is stamped at the end of D + 1 (00:00 UTC of D + 2), when Wikimedia has published it; (2) the stored files of the 8
clean coins: every day from the first, stamps = day + 2 days, counts >= 0, inside the coverage. No network.
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data import coverage  # noqa: E402
from data.fetchers import wikipedia_views_fetcher as wvf  # noqa: E402

LOCAL = PROJECT_ROOT / "local_data"
CLEAN = ["BTCUSD", "ETHUSD", "LTCUSD", "DOGEUSD", "XRPUSD", "BCHUSD", "FILUSD", "ALGOUSD"]


def test_redirects_are_summed_missing_days_are_zero_and_each_day_is_stamped_two_days_later(monkeypatch):
    monkeypatch.setattr(wvf, "titles", lambda article: ["Now", "Old title"])
    answers = {"Now": [("2024010300", 5)], "Old_title": [("2024010100", 7), ("2024010300", 1)]}

    def fake_get(url):
        title = url.split("/user/")[1].split("/daily/")[0]
        return {"items": [{"timestamp": t, "views": v} for t, v in answers[title]]}
    monkeypatch.setattr(wvf, "_get", fake_get)
    f = wvf.WikipediaViewsFetcher("2024-01-03", "2024-01-05", symbols=["BTCUSD"], data_dir="/nonexistent")
    x = f._fetch_remote("BTCUSD", pd.Timestamp("2024-01-03"), pd.Timestamp("2024-01-05"))
    assert list(x["date"]) == ["2024-01-01", "2024-01-02", "2024-01-03"]
    assert list(x["wiki_views"]) == [7, 0, 6]                                   # summed; a day without a row: 0
    assert list(x["timestamp"]) == list(pd.to_datetime(["2024-01-03", "2024-01-04", "2024-01-05"]))


@pytest.mark.parametrize("coin", CLEAN)
def test_the_stored_file_is_whole_stamped_two_days_after_each_day_and_covered(coin):
    name = f"wikipedia_{coin}_views_1d.csv"
    if not (LOCAL / name).exists():
        pytest.skip(f"{name} not fetched")
    d = pd.read_csv(LOCAL / name, parse_dates=["timestamp", "date"])
    assert (d["timestamp"] == d["date"] + pd.Timedelta(days=2)).all()
    assert (d["date"].diff().dropna() == pd.Timedelta(days=1)).all()            # every day, none missing
    assert (d["wiki_views"] >= 0).all()
    assert coverage.missing(LOCAL, name, d["timestamp"].iloc[0], d["timestamp"].iloc[-1]) == []
