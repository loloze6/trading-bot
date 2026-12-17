"""Fetch what the venue's perpetual recorded each day (Kraken Futures analytics: takers' buy and sell volume,
liquidations, open interest at the day's end) for every coin with a Kraken daily bar file:
local_data/krakenfutures_<SYMBOL>_analytics_1d.csv, through its fetcher (data/fetchers/kraken_futures_analytics_
fetcher.py: what, why, why this can't leak) and its load, merge and gap guard; the days are recorded in
local_data/coverage.yaml (data/coverage.py), which a backtest checks before reading.

  python trading-bot/tools/fetch_kraken_futures_analytics.py [--coins BTC ETH ...] [--until YYYY-MM-DD]

Append-only. --until defaults to yesterday (UTC): only closed days are written.
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data.fetchers.kraken_futures_analytics_fetcher import KrakenFuturesAnalyticsFetcher  # noqa: E402

FIRST = "2022-01-01"            # before the first linear perpetual on the API (2022-03-22)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--coins", nargs="*")
    ap.add_argument("--until", help="the last day fetched (default: yesterday, UTC)")
    ap.add_argument("--data-dir", default=str(PROJECT_ROOT / "local_data"))
    a = ap.parse_args(argv)
    until = a.until or str(dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1))
    symbols = ([f"{c}USD" for c in a.coins] if a.coins else
               sorted(p.name[len("kraken_"):-len("_1d.csv")] for p in Path(a.data_dir).glob("kraken_*_1d.csv")))
    failed = 0
    for sym in symbols:
        f = KrakenFuturesAnalyticsFetcher(FIRST, until, symbols=[sym], localStorage=True, data_dir=a.data_dir)
        try:
            d = f.get_data(sym)
            print(f"{f.cache_key(sym)}: {len(d)} days"
                  + (f", {d['timestamp'].iloc[0].date()} to {d['timestamp'].iloc[-1].date()}" if len(d) else " (none)"),
                  flush=True)
        except Exception as e:      # one coin's failure does not stop the others; counted
            failed += 1
            print(f"[FAIL] {sym}: {e}", file=sys.stderr, flush=True)
    print(f"{len(symbols)} coins, {failed} failures")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
