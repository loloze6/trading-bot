"""Fetch the Fear and Greed index (alternative.me, daily, no key) into local_data/fear_greed_daily.csv through its
fetcher (data/fetchers/fear_greed_fetcher.py: its load, merge and gap guard), recording the days in
local_data/coverage.yaml (data/coverage.py), which a backtest checks before reading the feed `fear_greed`.

  python trading-bot/tools/fetch_fear_greed.py [--until YYYY-MM-DD]

Append-only. --until defaults to yesterday (UTC): a day's value is published at its start, and the engine uses it one
day later (FEED_DELAY_SECONDS, data/feed_registry.py).

Why this can't leak: the engine shifts each value by one day before attaching it (feed `fear_greed`, delay 86400); the
index's history is not documented as revised, nor as not revised (strategy_designer_v2/steps_cards/common/
data_map.md: "unknown").
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data.fetchers.fear_greed_fetcher import FearGreedFetcher  # noqa: E402

FIRST = "2018-02-01"          # the index's first day (alternative.me)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--until", help="the last day fetched (default: yesterday, UTC)")
    ap.add_argument("--data-dir", default=str(PROJECT_ROOT / "local_data"))
    a = ap.parse_args(argv)
    until = a.until or str(dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1))
    f = FearGreedFetcher(FIRST, until, localStorage=True, data_dir=a.data_dir)
    d = f.get_data("fear_greed")
    d = d if hasattr(d, "empty") else next(iter(d.values()))
    if d.empty:
        print("[FAIL] no Fear and Greed values", file=sys.stderr)
        return 1
    print(f"{f.cache_key('')}: {len(d)} days, {d['timestamp'].iloc[0]} to {d['timestamp'].iloc[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
