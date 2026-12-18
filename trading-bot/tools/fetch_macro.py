"""Fetch the traditional markets' daily closes the bot reads as feeds (data/fetchers/macro_fetcher.py: the S&P 500 and
the VIX from FRED, no key) into local_data/fred_<SERIES>_1d.csv, through the fetcher's load, merge and gap guard; the
days are recorded in local_data/coverage.yaml (data/coverage.py), which a backtest checks before reading.

  python trading-bot/tools/fetch_macro.py [--until YYYY-MM-DD]

Append-only. --until defaults to two days ago (UTC): the last rows are stamped when FRED publishes them (the next
trading day, 23:00 UTC; data/fetchers/macro_fetcher.py).
Why this can't leak: each row is stamped at the time FRED publishes it; the engine attaches it to a bar only when the
bar closes after that time.
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data.fetchers.macro_fetcher import DATA_SERIES, SERIES, MacroFetcher  # noqa: E402

FIRST = "2016-01-01"            # the workflow's first year (FRED's S&P 500 starts 2016-12)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--until", help="the last day fetched (default: two days ago, UTC)")
    ap.add_argument("--data-dir", default=str(PROJECT_ROOT / "local_data"))
    ap.add_argument("--feeds", nargs="*", default=list(SERIES) + list(DATA_SERIES),
                    help="the series to fetch (default: every one; DATA_SERIES have a file but no feed name yet)")
    a = ap.parse_args(argv)
    until = a.until or str(dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1))
    failed = 0
    for feed in a.feeds:
        f = MacroFetcher(FIRST, until, feed=feed, localStorage=True, data_dir=a.data_dir)
        d = f.get_data(feed)
        if d.empty:
            failed += 1
            print(f"[FAIL] {feed}: no values", file=sys.stderr)
            continue
        print(f"{f.cache_key(feed)}: {len(d)} days, {d['timestamp'].iloc[0].date()} to {d['timestamp'].iloc[-1].date()}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
