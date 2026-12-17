"""Fetch crypto's own implied volatility the bot reads as a feed (data/fetchers/dvol_fetcher.py: Deribit's DVOL index
of bitcoin, no key) into local_data/deribit_DVOL_BTC_1d.csv, through the fetcher's load, merge and gap guard; the days
are recorded in local_data/coverage.yaml (data/coverage.py), which a backtest checks before reading.

  python trading-bot/tools/fetch_dvol.py [--until YYYY-MM-DD]

Append-only. --until defaults to yesterday (UTC): a day's row is stamped at its end, and the current day is not
written (data/fetchers/dvol_fetcher.py).
Why this can't leak: each row is the index's value at a day's end, stamped at that instant; the engine attaches it to a
bar only when the bar closes at or after it.
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data.fetchers.dvol_fetcher import FEEDS, DvolFetcher  # noqa: E402

FIRST = "2021-03-24"            # the index's first day on Deribit


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--until", help="the last day fetched (default: yesterday, UTC)")
    ap.add_argument("--data-dir", default=str(PROJECT_ROOT / "local_data"))
    a = ap.parse_args(argv)
    until = a.until or str(dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1))
    failed = 0
    for feed in FEEDS:
        f = DvolFetcher(FIRST, until, feed=feed, localStorage=True, data_dir=a.data_dir)
        d = f.get_data(feed)
        if d.empty:
            failed += 1
            print(f"[FAIL] {feed}: no values", file=sys.stderr)
            continue
        print(f"{f.cache_key(feed)}: {len(d)} days, {d['timestamp'].iloc[0].date()} to {d['timestamp'].iloc[-1].date()}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
