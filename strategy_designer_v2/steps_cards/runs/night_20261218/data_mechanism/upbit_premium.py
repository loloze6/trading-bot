"""Stage (d), series #36: the Korean premium, Upbit's won price against Kraken's dollar price (record:
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

History: Upbit's public daily candles (`/v1/candles/days?market=KRW-<COIN>`, 200 a call; a day starts at 00:00 UTC),
each portfolio coin's whole history to 2026-12-16: first and last day, the days missing. The won's dollar rate: FRED
DEXKOUS (US business days; a day without a rate takes the last one). The premium = Upbit's close / the won rate /
Kraken's close (local_data/kraken_<COIN>_1d.csv, the same 00:00 UTC close) - 1.
Quality, the checks fixed before reading: (Q1) days missing on Upbit; (Q2) days with no trade on Upbit (a stale
price); (Q3) the premium's median by year (a real premium is expected: no pass or fail on its size), and the days
beyond 20 % (a broken price or a deposit freeze), counted. The 19 portfolio coins (no final coin).

  python3 -I .../upbit_premium.py      -> upbit_premium.json   (public endpoints, no key)
Why this cannot leak: it compares records of past days; no decision reads it.
"""
import csv
import io
import json
import statistics
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = [c for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c not in FINAL]


def get(url):
    for k in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Python-urllib/3"}),
                                        timeout=60) as r:
                b = r.read().decode()
            time.sleep(0.15)
            return b
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 * (k + 1))
        except Exception:
            time.sleep(2 * (k + 1))
    raise RuntimeError(url)


def upbit(coin):
    out, to = {}, "2026-12-17T00:00:00"
    while True:
        b = get(f"https://api.upbit.com/v1/candles/days?market=KRW-{coin}&count=200&to={to}")
        rows = json.loads(b) if b else []
        if not rows or isinstance(rows, dict):
            break
        for r in rows:
            out[r["candle_date_time_utc"][:10]] = (float(r["trade_price"]), float(r["candle_acc_trade_volume"]))
        to = rows[-1]["candle_date_time_utc"]
        if len(rows) < 200:
            break
    return out


def main():
    fx = {r[0]: float(r[1]) for r in list(csv.reader(io.StringIO(get(
        "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXKOUS"))))[1:] if r[1] not in ("", ".")}
    fxd = sorted(fx)
    res = {}
    for coin in COINS:
        base = coin[:-3]
        up = upbit(base)
        if not up:
            res[coin] = {"listed": False}
            print(coin, res[coin], flush=True)
            continue
        with open(BOT / f"local_data/kraken_{coin}_1d.csv") as f:
            kr = {r["timestamp"][:10]: float(r["close"]) for r in csv.DictReader(f)}
        days = sorted(up)
        import datetime as dt
        span = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days + 1
        prem, by = {}, {}
        j = 0
        for d in days:
            while j + 1 < len(fxd) and fxd[j + 1] <= d:
                j += 1
            if d in kr and fxd[j] <= d and up[d][1] > 0:
                prem[d] = up[d][0] / fx[fxd[j]] / kr[d] - 1
                by.setdefault(d[:4], []).append(prem[d])
        res[coin] = {"listed": True, "first": days[0], "last": days[-1], "missing_days": span - len(days),
                     "days_no_trade": sum(1 for d in days if up[d][1] == 0), "days_premium": len(prem),
                     "median_premium_by_year_pct": {y: round(statistics.median(v) * 100, 2) for y, v in sorted(by.items())},
                     "days_beyond_20pct": sum(1 for v in prem.values() if abs(v) > 0.2)}
        print(coin, res[coin], flush=True)
    (HERE / "upbit_premium.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
