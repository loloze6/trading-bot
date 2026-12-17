"""
Kraken Futures funding-rate capture
===================================
Standalone operator tool: captures perpetual-futures funding rates from the
`krakenfutures` ccxt exchange into a local cache slot, reusing the existing
`FundingRateFetcher` fetch/merge/gap-guard plumbing verbatim. Nothing in the
engine imports this file — it is a manual-invocation script in the mold of
`tools/ingest_kraken_archive.py`.

Why a dedicated venue and cadence
---------------------------------
Funding lives on the `krakenfutures` exchange, NOT spot `kraken` (which has no
funding capability at all). Kraken Futures settles HOURLY today, so the
parametrized `FundingRateFetcher(exchange_id="krakenfutures")` resolves
interval_seconds=3600 and the cache slot `krakenfutures_BTCUSD_funding_1h.csv`
— venue-honest and cadence-honest, distinct from Binance's 8h default.

Rolling-window hazard (why capture is time-critical)
----------------------------------------------------
The public endpoint serves a rolling ~366-day window and ignores `since`
server-side; ccxt filters client-side. History before the window is
unobtainable via the API, and the window slides forward daily — every day of
delay permanently loses a day of history. This tool banks whatever the window
currently serves; run it periodically to keep the cache growing forward.

Append, never overwrite
-----------------------
Capture goes through `FundingRateFetcher.get_data()`, which loads the existing
cache, identifies only the missing periods, fetches those, and merges via
`BaseFetcher._merge_and_store` under the `_assert_no_new_gap` continuity guard.
A second run therefore UNIONS new settlements into the existing cache rather
than replacing it — the merge path is reused, not reimplemented.

Holdout discipline
------------------
The rolling window reaches "now", so the captured cache WILL contain rows past
2025-12-31 — exactly as the existing Binance funding cache already does. The
cache filename is gitignored (never committed) and this tool never writes under
`holdout_sealed/`. The seal is enforced at the experiment-window level, not by
truncating live caches. No date literal appears in this file; the window is
computed at runtime.

History before Kraken's window: a declared stand-in (2026-12-17)
----------------------------------------------------------------
Kraken's own history is the last ~12 months only. `--stand-in binance` adds, BEFORE the cache's first row and never
after, the funding of the same coin's Binance USD-M perpetual from Binance's public archive (data.binance.vision,
monthly files, no key; its API refuses some locations, the archive does not), converted to Kraken's unit: a rate per
hour (Binance's rate for its interval, 8 h or 4 h, divided by the interval's hours). Rows already in the cache are
never changed. Each source's days are recorded in local_data/coverage.yaml with the source named, so a backtest that
reads the file knows which days are Kraken's own and which the stand-in's (data/coverage.py). Measured agreement of
the two venues (live_preparation/01_funding_check.md): daily sums on 6,821 shared coin-days, correlation 0.59, same
size and sign; Kraken cheaper for a long by about 0.011 % a day. The map of data: strategy_designer_v2/steps_cards/
common/data_map.md.

Why this can't leak: a funding rate is a settled payment, stamped with the instant it is fixed (Kraken: the hour it
applies from, the ticker's current rate; Binance: its settlement time); published history is not revised. The
engine attaches a rate to the first bar starting at or after its stamp (feed `funding_rate`: window 0, delay 0,
data/feed_registry.py), so a bar never reads a rate fixed after it.

Run:
    python trading-bot/tools/capture_krakenfutures_funding.py
    python trading-bot/tools/capture_krakenfutures_funding.py --symbol BTCUSD --lookback-days 400
    python trading-bot/tools/capture_krakenfutures_funding.py --all --lookback-days 366 --stand-in binance
"""

import argparse
import contextlib
import datetime
import io
import re
import sys
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path
from typing import cast

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent  # tools/ -> trading-bot/
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from data import coverage  # noqa: E402  (the days each file holds, and from which source)
from data.fetchers.funding_rate_fetcher import FundingRateFetcher  # noqa: E402

# CUL-213: the emoji status prints in this module crash on a Windows cp1252
# console (UnicodeEncodeError) the moment stdout is redirected/piped/captured
# (e.g. run as a captured subprocess). Degrade unencodable glyphs to '?' rather
# than raising — same fix as setup_run.py (CUL-12). getattr because typeshed
# types sys.stdout as TextIO (no reconfigure); contextlib.suppress because a
# captured stream may reject it (OSError) — never crash a context the raw prints
# already survived.
_reconfigure = getattr(sys.stdout, "reconfigure", None)
if _reconfigure is not None:
    with contextlib.suppress(OSError):
        _reconfigure(errors="replace")

# Kraken Futures is the funding venue; the fetcher maps it to a 3600s cadence and
# hence the `krakenfutures_<symbol>_funding_1h` cache slot.
EXCHANGE_ID = "krakenfutures"
DEFAULT_SYMBOL = "BTCUSD"
# The public window is ~366 days; ask for a little more so the whole of it is
# requested. A start earlier than the window's first served row is harmless —
# the endpoint simply returns what it has, and the first capture into an empty
# slot has no continuity to break.
DEFAULT_LOOKBACK_DAYS = 400


def build_fetcher(symbol: str, start, end, data_dir: str,
                  exchange_id: str = EXCHANGE_ID) -> FundingRateFetcher:
    """Construct the parametrized fetcher for the funding venue.

    localStorage=True so the fetch loads the existing cache, merges, and writes
    back through the gap-guarded `_merge_and_store` path.
    """
    return FundingRateFetcher(
        start_date=start,
        end_date=end,
        symbols=[symbol],
        exchange_id=exchange_id,
        localStorage=True,
        data_dir=data_dir,
    )


def capture(fetcher: FundingRateFetcher, symbol: str) -> dict:
    """Run the capture for one symbol and return a summary of the merged cache.

    Delegates the whole load -> identify-missing -> fetch -> merge -> gap-guard
    cycle to `FundingRateFetcher.get_data()`. The returned frame is the merged
    cache (existing rows unioned with newly fetched settlements), so a repeat
    call appends rather than overwrites.
    """
    # get_data(symbol) returns the symbol's DataFrame; cast narrows the
    # DataFrame | dict union its unannotated signature otherwise infers.
    data = cast(pd.DataFrame, fetcher.get_data(symbol))
    ts = data["timestamp"]
    summary = {
        "symbol": symbol,
        "exchange_id": fetcher.exchange_id,
        "interval_seconds": fetcher.interval_seconds,
        "cache_key": fetcher.cache_key(symbol),
        "dest": fetcher._csv_path(symbol),
        "rows": len(data),
        "first": None if data.empty else ts.iloc[0],
        "last": None if data.empty else ts.iloc[-1],
    }
    return summary


# ---------------------------------------------------------------------------
# The stand-in history (Binance's public archive), before the cache's first row
# ---------------------------------------------------------------------------
ARCHIVE = "https://data.binance.vision"
ARCHIVE_LIST = ("https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
                "?prefix=data/futures/um/monthly/fundingRate/{pair}/")
STAND_IN_SOURCE = ("Binance USD-M perpetual {pair}, public archive data.binance.vision (a stand-in before Kraken's own "
                   "history), rate per hour = the rate of its interval / the interval's hours")
KRAKEN_SOURCE = "Kraken Futures historicalfundingrates (ccxt krakenfutures), relativeFundingRate per hour"


def _get(url: str, tries: int = 4):
    """The body at url; None on 404 (no such file); retried with backoff on a network error."""
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}),
                                        timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except Exception as e:  # network: retry
            err = e
        time.sleep(2 ** i)
    raise RuntimeError(f"{url}: {err}")


def binance_pair(symbol: str) -> list:
    """The Binance USD-M perpetuals that may carry this coin's funding, in order: <COIN>USDT, then 1000<COIN>USDT
    (Binance lists some small-priced coins per 1000 units; the rate, a share of the position, is the same)."""
    coin = symbol[:-3] if symbol.endswith("USD") else symbol
    return [f"{coin}USDT", f"1000{coin}USDT"]


def binance_archive_rates(symbol: str):
    """(pair, DataFrame timestamp, funding_rate per hour) of the coin's Binance perpetual from its monthly archive
    files; (None, empty) when Binance lists none."""
    for pair in binance_pair(symbol):
        listing = _get(ARCHIVE_LIST.format(pair=pair))
        keys = sorted(re.findall(r"<Key>([^<]+\.zip)</Key>", (listing or b"").decode()))
        if not keys:
            continue
        def month(k):
            z = zipfile.ZipFile(io.BytesIO(_get(f"{ARCHIVE}/{k}")))
            raw = z.open(z.namelist()[0]).read()
            x = pd.read_csv(io.BytesIO(raw))
            if "calc_time" not in x.columns:          # the oldest files carry no header
                x = pd.read_csv(io.BytesIO(raw), header=None,
                                names=["calc_time", "funding_interval_hours", "last_funding_rate"])
            return x

        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(8) as pool:           # the monthly files, 8 at a time (in their order)
            parts = list(pool.map(month, keys))
        x = pd.concat(parts, ignore_index=True)
        hours = pd.to_numeric(x["funding_interval_hours"], errors="coerce").fillna(8.0)
        out = pd.DataFrame({
            "timestamp": pd.to_datetime(x["calc_time"], unit="ms").dt.round("min"),
            "funding_rate": pd.to_numeric(x["last_funding_rate"]) / hours,
        }).drop_duplicates("timestamp").sort_values("timestamp").reset_index(drop=True)
        return pair, out
    return None, pd.DataFrame(columns=["timestamp", "funding_rate"])


def add_stand_in(symbol: str, data_dir: str, stand_in) -> dict:
    """Add the stand-in's rows strictly before the cache's first row (all of them when there is no cache), the cache's
    own lines kept as they are; record the stand-in's days in coverage.yaml. Returns a summary."""
    fetcher = build_fetcher(symbol, datetime.datetime.now(), datetime.datetime.now(), data_dir)
    path = Path(fetcher._csv_path(symbol))
    name = path.name
    pair, rates = stand_in
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    first = pd.to_datetime(lines[1].split(",")[0]) if len(lines) > 1 else None
    add = rates if first is None else rates[rates["timestamp"] < first]
    if add.empty:
        return {"symbol": symbol, "file": name, "added": 0, "pair": pair}
    header = lines[0] if lines else "timestamp,funding_rate,mark_price"
    new = [f"{t.strftime('%Y-%m-%d %H:%M:%S')},{r!r},"
           for t, r in zip(add["timestamp"], add["funding_rate"].astype(float))]
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text("\n".join([header, *new, *lines[1:]]) + "\n", encoding="utf-8")
    tmp.replace(path)
    coverage.record(data_dir, name, add["timestamp"].iloc[0], add["timestamp"].iloc[-1],
                    STAND_IN_SOURCE.format(pair=pair))
    return {"symbol": symbol, "file": name, "added": len(add), "pair": pair,
            "first": add["timestamp"].iloc[0], "last": add["timestamp"].iloc[-1]}


def all_symbols(data_dir: str) -> list:
    """Every coin with a Kraken daily bar file in the data folder (local_data/kraken_<SYMBOL>_1d.csv): the coins a
    backtest can run on."""
    return sorted(p.name[len("kraken_"):-len("_1d.csv")] for p in Path(data_dir).glob("kraken_*_1d.csv"))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Capture Kraken Futures funding rates into a local cache "
                    "slot (append/merge, gap-guarded). Manual invocation only."
    )
    parser.add_argument(
        "--symbol", default=DEFAULT_SYMBOL,
        help=f"Store symbol (default {DEFAULT_SYMBOL}); resolves the perp market "
             f"on {EXCHANGE_ID} and the cache slot krakenfutures_<symbol>_funding_1h.",
    )
    parser.add_argument(
        "--lookback-days", type=int, default=DEFAULT_LOOKBACK_DAYS,
        help=f"Days of history to request back from now (default "
             f"{DEFAULT_LOOKBACK_DAYS}); the endpoint serves at most its "
             f"~366-day rolling window regardless.",
    )
    parser.add_argument(
        "--data-dir", default=str(PROJECT_ROOT / "local_data"),
        help="Cache directory (default trading-bot/local_data).",
    )
    parser.add_argument(
        "--all", action="store_true",
        help="Every coin with a Kraken daily bar file in the cache directory (kraken_<SYMBOL>_1d.csv), instead of --symbol.",
    )
    parser.add_argument(
        "--stand-in", choices=["binance"], default=None,
        help="Also add, before each cache's first row, the coin's Binance USD-M funding from Binance's public archive "
             "(a declared stand-in, per hour; recorded in coverage.yaml with its source).",
    )
    args = parser.parse_args(argv)
    if args.all or args.stand_in:
        return _main_many(args)

    # Naive-UTC window, matching the cache convention. Computed at runtime so no
    # date literal ever appears in this file (the seal scanner reads it).
    end = datetime.datetime.now(datetime.UTC).replace(tzinfo=None)
    start = end - datetime.timedelta(days=args.lookback_days)

    fetcher = build_fetcher(args.symbol, start, end, args.data_dir)
    if fetcher.exchange is None:
        print(f"[FAIL] {EXCHANGE_ID} exchange not initialised (ccxt missing or "
              f"init error) — nothing captured.", file=sys.stderr)
        return 1

    summary = capture(fetcher, args.symbol)
    if summary["rows"] == 0:
        print(f"[WARN] no funding rows captured for {args.symbol} on "
              f"{EXCHANGE_ID} — cache unchanged.", file=sys.stderr)
        return 1

    print(f"[OK] {summary['cache_key']}  rows={summary['rows']}  "
          f"{summary['first']} -> {summary['last']}")
    print(f"     dest: {summary['dest']} (gitignored; holdout-carrying)")
    return 0


def _main_many(args) -> int:
    """--all and/or --stand-in: capture each coin's Kraken window, then add the stand-in before it. A coin Kraken does
    not list is skipped (logged); its stand-in is still added when asked."""
    end = datetime.datetime.now(datetime.UTC).replace(tzinfo=None)
    start = end - datetime.timedelta(days=args.lookback_days)
    symbols = all_symbols(args.data_dir) if args.all else [args.symbol]
    failed = 0
    for sym in symbols:
        # An existing cache is only appended to: asked from its last row, so the stand-in's spacing (8 h before
        # Kraken's first row) is never taken for holes to fetch again. An empty cache asks for the whole window.
        path = Path(build_fetcher(sym, start, end, args.data_dir)._csv_path(sym))
        lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
        first_ask = start if len(lines) < 2 else max(start, pd.to_datetime(lines[-1].split(",")[0]).to_pydatetime())
        fetcher = build_fetcher(sym, first_ask, end, args.data_dir)
        if fetcher.exchange is None:
            print(f"[FAIL] {EXCHANGE_ID} exchange not initialised -- nothing captured.", file=sys.stderr)
            return 1
        try:
            summary = capture(fetcher, sym)
            print(f"[OK] {summary['cache_key']} rows={summary['rows']} {summary['first']} -> {summary['last']}", flush=True)
        except Exception as e:   # one coin's failure does not stop the others; reported and counted
            failed += 1
            print(f"[FAIL] {sym}: Kraken capture: {e}", file=sys.stderr, flush=True)
        if args.stand_in == "binance":
            try:
                res = add_stand_in(sym, args.data_dir, binance_archive_rates(sym))
                print(f"     stand-in {res['pair']}: {res['added']} rows"
                      + (f" {res['first']} -> {res['last']}" if res["added"] else ""), flush=True)
            except Exception as e:
                failed += 1
                print(f"[FAIL] {sym}: stand-in: {e}", file=sys.stderr, flush=True)
    print(f"{len(symbols)} coins, {failed} failures")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
