"""Fetch buying against selling volume (the aggressor side) for every coin with a Kraken daily bar file:
local_data/binance_<PAIR>_taker_1d.csv (timestamp, taker_buy_volume, taker_total_volume), one row per day, from Binance's
public archive (data/fetchers/taker_volume_fetcher.py: what, why Binance, why this can't leak). The days fetched are
recorded in local_data/coverage.yaml (data/coverage.py), which a backtest checks before reading.

  python trading-bot/tools/fetch_taker_volume.py [--coins BTC ETH ...] [--until YYYY-MM-DD]

Append-only, through the fetcher's own load, merge and gap guard (BaseFetcher): a second run adds the days after the
file's last row. --until defaults to the last day of the last complete month (the archive's monthly files).
A coin Binance spot does not list (or no longer lists) gets no file, or a file that stops at its delisting.

Why this can't leak: only finished days are written; the engine attaches a day's row only to a bar closing at or after
the day's end (feed window 1 day, data/feed_registry.py).
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data.fetchers.taker_volume_fetcher import TakerVolumeFetcher  # noqa: E402

DATA = PROJECT_ROOT / "local_data"
FIRST = "2017-01-01"            # before Binance's first spot pair (2017-07)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--coins", nargs="*", help="coins (BTC ETH ...); default every coin with local_data/kraken_<COIN>USD_1d.csv")
    ap.add_argument("--until", help="the last day fetched (default: the last day of the last complete month)")
    ap.add_argument("--data-dir", default=str(DATA))
    a = ap.parse_args(argv)
    today = dt.date.today()
    until = dt.date.fromisoformat(a.until) if a.until else today.replace(day=1) - dt.timedelta(days=1)
    symbols = ([f"{c}USD" for c in a.coins] if a.coins else
               sorted(p.name[len("kraken_"):-len("_1d.csv")] for p in Path(a.data_dir).glob("kraken_*_1d.csv")))
    failed = 0
    for sym in symbols:
        f = TakerVolumeFetcher(FIRST, str(until), symbols=[sym], localStorage=True, data_dir=a.data_dir)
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
