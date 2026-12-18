"""Stage (d), the built series' live sources and their revision (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

For each series a backtest can read today and that the live bot would fetch from outside (the perpetual's day, the
S&P 500, the VIX, Fear and Greed, DVOL), one call of its live source now, through the series' own fetcher's URL:
  - the newest value the source gives now, and its day (how late it is at this hour);
  - revision, the check fixed before reading: every value of the stored file (written 2026-12-17) against the new
    call on the days both hold; pass: equal (to 1e-9 relative) on every day.
The perpetual's day: the 19 portfolio coins (no final coin), its four columns.

  python3 -I .../live_and_revision.py      -> live_and_revision.json   (public endpoints, no key)
Why this cannot leak: it compares two records of past days; no decision reads it.
"""
import csv
import datetime as dt
import io
import json
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
LOCAL = BOT / "local_data"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = [c for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c not in FINAL]
NOW = dt.datetime.now(dt.timezone.utc)


def get(url, raw=False):
    req = urllib.request.Request(url, headers={"User-Agent": "Python-urllib/3"})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                b = r.read()
            return b.decode() if raw else json.loads(b)
        except Exception:
            time.sleep(3 * (k + 1))
    raise RuntimeError(url)


def same(a, b):
    return abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))


def compare(stored, fresh):
    both = [d for d in stored if d in fresh]
    changed = [d for d in both if not same(stored[d], fresh[d])]
    return {"days_both": len(both), "changed": len(changed), "changed_sample": [(d, stored[d], fresh[d]) for d in changed[:3]]}


def read_csv(path, key, col):
    with open(path) as f:
        return {r[key][:10]: float(r[col]) for r in csv.DictReader(f) if r[col] not in ("", None)}


def perp():
    out = {}
    cols = {"cvd": ("buy_volume", "sell_volume"), "liquidation-volume": None, "open-interest": None}
    for coin in COINS:
        sym = "PF_XBTUSD" if coin == "BTCUSD" else f"PF_{coin}"
        stored = {c: read_csv(LOCAL / f"krakenfutures_{coin}_analytics_1d.csv", "timestamp", c)
                  for c in ("perp_buy_volume", "perp_sell_volume", "liquidation_volume", "open_interest")}
        fresh = {c: {} for c in stored}
        for kind in cols:
            since = 1648000000
            while True:
                d = get(f"https://futures.kraken.com/api/charts/v1/analytics/{sym}/{kind}?interval=86400&since={since}")
                r = d["result"]
                for i, t in enumerate(r["timestamp"]):
                    day = time.strftime("%Y-%m-%d", time.gmtime(t))
                    if kind == "cvd":
                        fresh["perp_buy_volume"][day] = float(r["data"]["buy_volume"][i])
                        fresh["perp_sell_volume"][day] = float(r["data"]["sell_volume"][i])
                    elif kind == "liquidation-volume":
                        fresh["liquidation_volume"][day] = float(r["data"][i])
                    else:
                        v = r["data"][i]
                        fresh["open_interest"][day] = float(v[-1] if isinstance(v, list) else v)
                if not r.get("more") or not r["timestamp"]:
                    break
                since = r["timestamp"][-1] + 86400
                time.sleep(0.3)
        out[coin] = {c: compare(stored[c], fresh[c]) for c in stored}
        out[coin]["newest_fresh_day"] = max(fresh["perp_buy_volume"])
        print(coin, out[coin], flush=True)
    return out


def fred(series, col):
    body = get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}", raw=True)
    rows = list(csv.reader(io.StringIO(body)))[1:]
    fresh = {r[0]: float(r[1]) for r in rows if r[1] not in ("", ".")}
    stored = read_csv(LOCAL / f"fred_{series}_1d.csv", "date", col)
    return {"newest_day": max(fresh), **compare(stored, fresh)}


def fear_greed():
    d = get("https://api.alternative.me/fng/?limit=0&format=json")["data"]
    fresh = {time.strftime("%Y-%m-%d", time.gmtime(int(x["timestamp"]))): float(x["value"]) for x in d}
    stored = read_csv(LOCAL / "fear_greed_daily.csv", "timestamp", "fear_greed")
    return {"newest_day": max(fresh), **compare(stored, fresh)}


def dvol():
    end = int(NOW.timestamp() * 1000)
    fresh, start = {}, int(dt.datetime(2021, 3, 1, tzinfo=dt.timezone.utc).timestamp() * 1000)
    while start < end:
        hi = min(end, start + 900 * 86400 * 1000)
        d = get("https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC"
                f"&start_timestamp={start}&end_timestamp={hi}&resolution=1D")["result"]["data"]
        for t, o, h, l, c in d:
            fresh[time.strftime("%Y-%m-%d", time.gmtime(t / 1000))] = float(c)
        start = hi
    stored = read_csv(LOCAL / "deribit_DVOL_BTC_1d.csv", "date", "dvol")
    return {"newest_day": max(fresh), **compare(stored, fresh)}


def main():
    res = {"asked_utc": NOW.isoformat()}
    for name, fn in (("sp500", lambda: fred("SP500", "sp500")), ("vix", lambda: fred("VIXCLS", "vix")),
                     ("fear_greed", fear_greed), ("dvol", dvol), ("perp_day", perp)):
        try:
            res[name] = fn()
        except Exception as e:
            res[name] = f"ERROR {type(e).__name__}: {e}"
        if name != "perp_day":
            print(name, res[name], flush=True)
    (HERE / "live_and_revision.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
