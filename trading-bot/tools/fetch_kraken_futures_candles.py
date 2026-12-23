"""Fetch the hourly candles of Kraken Futures' perpetuals (PF_<COIN>USD: the market the live bot trades) for every coin
with a Kraken daily bar file: local_data/krakenfutures_<SYMBOL>_price_1h.csv (timestamp, open, high, low, close, volume).

  python tools/fetch_kraken_futures_candles.py [--coins BTC ETH ...] [--until YYYY-MM-DD]

Source: the venue's public candles of its trades (futures.kraken.com/api/charts/v1/trade, no key), the ones the bot
reads. An hour without a trade is a flat candle at the last price with a volume of 0, as the venue gives it to the bot.
Append-only: rows already in a file are never changed; a coin's last day is fetched again and must be equal, else
nothing is written for that coin. The days are recorded in local_data/coverage.yaml (data/coverage.py). A coin the
venue lists no perpetual for has no file. The files feed tools/join_kraken_prices.py (data/price_series.py); no
backtest reads them directly.

Why this can't leak: only finished days are written (--until is at most yesterday, UTC); a candle is stamped at its
hour's start and holds that hour's trades only.
"""
import argparse, csv, datetime as dt, json, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data import coverage  # noqa: E402
from data.fetchers.kraken_futures_analytics_fetcher import perpetual  # noqa: E402  (BTCUSD -> PF_XBTUSD)

DATA = Path(__file__).resolve().parents[1] / "local_data"
URL = "https://futures.kraken.com/api/charts/v1/trade/{}/1h?from={}&to={}"
HEADER = ["timestamp", "open", "high", "low", "close", "volume"]
FMT = "%Y-%m-%d %H:%M:%S"
UTC = dt.timezone.utc
FIRST = "2022-01-01"            # before the first linear perpetual on the API (2022-03-22)
SOURCE = "Kraken Futures public trade candles (tools/fetch_kraken_futures_candles.py)"


def get(url, tries=6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}),
                                        timeout=60) as r:
                return json.loads(r.read())
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:
            if isinstance(e, urllib.error.HTTPError) and e.code in (400, 404):
                return {}                       # no such perpetual
            time.sleep(2 ** i)
    raise RuntimeError(f"no answer: {url}")


def seconds(day):
    return int(dt.datetime.combine(day, dt.time(), UTC).timestamp())


def candles(symbol, start, until):
    """[[timestamp, open, high, low, close, volume]] of the hours in [start, until] (days, both included), in order."""
    t, end, out = seconds(start), seconds(until + dt.timedelta(days=1)), {}
    while t < end:
        page = get(URL.format(perpetual(symbol), t, end - 1))
        got = page.get("candles") or []
        for c in got:
            s = c["time"] // 1000
            if t <= s < end:
                out[s] = [dt.datetime.fromtimestamp(s, UTC).strftime(FMT)] + [c[k] for k in ("open", "high", "low", "close")] + [str(c["volume"])]
        if not got or not page.get("more_candles") or got[-1]["time"] // 1000 + 3600 <= t:
            break
        t = got[-1]["time"] // 1000 + 3600
    return [out[k] for k in sorted(out)]


def same(new, old):
    """The same candles, read as numbers: Kraken writes one candle now as 45170, now as 45170.0, and a volume's last binary digit varies between two calls
    (2026-12-23). The hours and the prices equal, the volumes within 1e-9."""
    return len(new) == len(old) and all(n[0] == o[0] and [float(x) for x in n[1:5]] == [float(x) for x in o[1:5]]
                                        and abs(float(n[5]) - float(o[5])) <= 1e-9 * max(1.0, abs(float(o[5]))) for n, o in zip(new, old))


def fetch(symbol, until, data=None):
    """Writes or extends the coin's file; a summary line."""
    path = (data or DATA) / f"krakenfutures_{symbol}_price_1h.csv"
    old = list(csv.reader(path.open(encoding="utf-8", newline="")))[1:] if path.exists() else []
    start = dt.date.fromisoformat(old[-1][0][:10] if old else FIRST)
    new = candles(symbol, start, until)
    if old:
        again = [r for r in old if r[0][:10] == str(start)]
        if not same(new[:len(again)], again):
            return f"{symbol}: NOT written: the candles of {start} differ from the file's", None
        new = new[len(again):]
    if not new:
        return f"{symbol}: nothing to add" if old else f"{symbol}: no perpetual on the venue", None
    tmp = path.with_suffix(".csv.tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEADER)
        w.writerows(old + new)
    tmp.replace(path)
    return f"{symbol}: {len(new)} hours added, {new[0][0]} to {new[-1][0]}", (path.name, start if old else None, until)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--coins", nargs="*")
    a.add_argument("--until", help="the last day fetched (default and at most: yesterday, UTC)")
    args = a.parse_args()
    yesterday = dt.datetime.now(UTC).date() - dt.timedelta(days=1)
    until = min(dt.date.fromisoformat(args.until), yesterday) if args.until else yesterday
    symbols = ([f"{c}USD" for c in args.coins] if args.coins else
               sorted(p.name[len("kraken_"):-len("_1d.csv")] for p in DATA.glob("kraken_*_1d.csv")))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line, done in pool.map(lambda s: fetch(s, until), symbols):
            print(line, flush=True)
            if done:                                    # one writer of the coverage, here
                coverage.record(DATA, *done, SOURCE)


if __name__ == "__main__":
    sys.exit(main())
