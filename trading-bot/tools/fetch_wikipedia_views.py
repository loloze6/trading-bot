"""Fetch each coin's Wikipedia article views (data/fetchers/wikipedia_views_fetcher.py, no key) into
local_data/wikipedia_<SYMBOL>_views_1d.csv, through the fetcher's load, merge and gap guard; the days are recorded in
local_data/coverage.yaml (data/coverage.py), which a backtest checks before reading. Slow: Wikimedia limits this host's
rate (about one call every few seconds; BTC's article has 47 redirect titles).

  python trading-bot/tools/fetch_wikipedia_views.py [--coins BTCUSD ETHUSD ...] [--until YYYY-MM-DD]

Append-only. --until defaults to yesterday (UTC): a day D's row is stamped at the end of D + 1.
Why this can't leak: each day's count is stamped a full day after the day ends, when Wikimedia has published it.
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data.fetchers.wikipedia_views_fetcher import ARTICLES, WikipediaViewsFetcher  # noqa: E402

FIRST = "2015-07-03"            # Wikimedia's first day (2015-07-01) + 2 days: its stamp


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--coins", nargs="*", default=[c + "USD" for c in ARTICLES])
    ap.add_argument("--until", help="the last stamp fetched (default: yesterday, UTC)")
    ap.add_argument("--data-dir", default=str(PROJECT_ROOT / "local_data"))
    a = ap.parse_args(argv)
    until = a.until or str(dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1))
    failed = 0
    for coin in a.coins:
        f = WikipediaViewsFetcher(FIRST, until, symbols=[coin], localStorage=True, data_dir=a.data_dir)
        d = f.get_data(coin)
        if d.empty:
            failed += 1
            print(f"[FAIL] {coin}: no values", file=sys.stderr, flush=True)
            continue
        print(f"{f.cache_key(coin)}: {len(d)} days, {d['timestamp'].iloc[0].date()} to {d['timestamp'].iloc[-1].date()}",
              flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
