"""Stage (d), series #4: the coin's price on Coinbase against Kraken's (the US buyers' premium) (record:
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

History: Coinbase Exchange's public daily candles (`/products/<COIN>-USD/candles?granularity=86400`, 300 a call), each
live coin's whole history to 2026-12-16; per coin: the first and last day, the days missing.
Quality, the checks fixed before reading (the 19 portfolio coins; the five final coins: dates only):
  Q1 against the second source, Kraken (local_data/kraken_<COIN>_1d.csv, the backtest's own daily closes), on the days
     both hold: the premium = Coinbase's close / Kraken's close - 1 (both close at 00:00 UTC). A coin is usable when its
     median |premium| is below 0.5 % and fewer than 1 % of its days are beyond 2 % (a stale or broken price on one
     side); reported per coin and per year;
  Q2 point in time: one past month fetched twice, a minute apart: equal.
  python3 -I .../coinbase_history.py      -> coinbase_history.json   (public endpoint, no key)
Why this cannot leak: it compares two records of past days; no decision reads it.
"""
import csv
import datetime as dt
import json
import statistics
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
LOCAL = BOT / "local_data"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"]
UA = {"User-Agent": "research-data-check/1.0"}
END = dt.date(2026, 12, 16)


def get(url):
    for k in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                time.sleep(0.25)
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return None
            time.sleep(2 * (k + 1))
        except Exception:
            time.sleep(2 * (k + 1))
    raise RuntimeError(url)


def daily(product, start=dt.date(2015, 1, 1), end=END):
    out = {}
    a = start
    while a <= end:
        b = min(a + dt.timedelta(days=299), end)
        rows = get(f"https://api.exchange.coinbase.com/products/{product}/candles?granularity=86400"
                   f"&start={a}T00:00:00Z&end={b}T00:00:00Z")
        if rows is None:
            return None
        for t, lo, hi, op, cl, vol in rows:
            out[dt.datetime.fromtimestamp(t, dt.timezone.utc).date().isoformat()] = (float(cl), float(vol))
        a = b + dt.timedelta(days=1)
    return out


def kraken_closes(coin):
    with open(LOCAL / f"kraken_{coin}_1d.csv") as f:
        return {r["timestamp"][:10]: float(r["close"]) for r in csv.DictReader(f)}


def main():
    res = {}
    for coin in COINS:
        base = coin[:-3]
        cb = daily(f"{base}-USD")
        if not cb:
            res[coin] = {"listed": False}
            print(coin, res[coin], flush=True)
            continue
        days = sorted(cb)
        first, last = dt.date.fromisoformat(days[0]), dt.date.fromisoformat(days[-1])
        rec = {"listed": True, "first": days[0], "last": days[-1],
               "missing_days": (last - first).days + 1 - len(days)}
        if coin not in FINAL:
            kr = kraken_closes(coin)
            both = sorted(d for d in cb if d in kr and cb[d][1] > 0)
            prem = [cb[d][0] / kr[d] - 1 for d in both]
            absp = sorted(abs(p) for p in prem)
            by_year = {}
            for d, p in zip(both, prem):
                by_year.setdefault(d[:4], []).append(abs(p))
            rec.update({"days_both": len(both),
                        "median_abs_premium": absp[len(absp) // 2] if absp else None,
                        "share_days_beyond_2pct": sum(p > 0.02 for p in absp) / len(absp) if absp else None,
                        "median_abs_premium_by_year": {y: round(statistics.median(v), 5) for y, v in sorted(by_year.items())},
                        "median_premium_signed": statistics.median(prem) if prem else None})
            rec["usable"] = bool(absp) and rec["median_abs_premium"] < 0.005 and rec["share_days_beyond_2pct"] < 0.01
        res[coin] = rec
        print(coin, rec, flush=True)
    a = daily("BTC-USD", dt.date(2021, 3, 1), dt.date(2021, 3, 31))
    time.sleep(60)
    b = daily("BTC-USD", dt.date(2021, 3, 1), dt.date(2021, 3, 31))
    res["_q2_two_fetches_equal"] = {"days": len(a), "equal": sum(a[d] == b.get(d) for d in a)}
    print(res["_q2_two_fetches_equal"])
    (HERE / "coinbase_history.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
