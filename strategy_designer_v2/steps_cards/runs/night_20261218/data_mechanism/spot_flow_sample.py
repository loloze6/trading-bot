"""Stage (d), series #5: Kraken spot's trades with their side, on a sample (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

The question: the whole history of Kraken spot's trades is about 135 hours of paging (the map); before building it,
does spot's buying against selling stand for the perpetual's (the market the bot trades), where both exist?
The check, fixed before reading: 4 coins (BTC, ETH, XRP, ADA: the largest spot pairs), 120 hours each drawn at random
(seed 20261218) between 2023-01-01 and 2026-11-30; for each hour, the takers' buy share of the volume (buy / (buy +
sell) - 0.5) on Kraken spot (public `Trades`, every trade of the hour, its side) and on the perpetual (Kraken Futures
analytics `cvd` hourly bucket: buy_volume, sell_volume). The stand-in rule: poor below a 0.3 correlation or below 60 %
same sign. Also: spot's trades per hour, the calls it took (the cost of the full fetch).

  python3 -I .../spot_flow_sample.py      -> spot_flow_sample.json   (public endpoints, no key)
Why this cannot leak: it compares two records of past hours; no decision reads it.
"""
import json
import math
import random
import statistics
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
COINS = {"BTC": ("XBTUSD", "PF_XBTUSD"), "ETH": ("ETHUSD", "PF_ETHUSD"), "XRP": ("XRPUSD", "PF_XRPUSD"),
         "ADA": ("ADAUSD", "PF_ADAUSD")}
T0, T1 = 1672531200, 1796083200 - 3600       # 2023-01-01 to 2026-11-30 23:00
UA = {"User-Agent": "research-data-check/1.0"}


def get(url):
    for k in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = json.load(r)
            if d.get("error") and any("Too many" in e for e in d["error"]):
                time.sleep(5 * (k + 1)); continue
            return d
        except Exception:
            time.sleep(3 * (k + 1))
    raise RuntimeError(url)


def spot_hour(pair, h):
    buy = sell = 0.0
    n = calls = 0
    since = h * 10**9
    while True:
        d = get(f"https://api.kraken.com/0/public/Trades?pair={pair}&since={since}&count=1000")
        calls += 1
        time.sleep(1.05)
        rows = next(v for k, v in d["result"].items() if k != "last")
        done = False
        for price, vol, t, side, *_ in rows:
            if float(t) >= h + 3600:
                done = True; break
            if float(t) < h:
                continue
            n += 1
            if side == "b":
                buy += float(vol)
            else:
                sell += float(vol)
        if done or not rows:
            break
        since = int(d["result"]["last"])
    return buy, sell, n, calls


def perp_hour(sym, h):
    d = get(f"https://futures.kraken.com/api/charts/v1/analytics/{sym}/cvd?interval=3600&since={h}&to={h}")
    r = d["result"]
    i = r["timestamp"].index(h)
    return float(r["data"]["buy_volume"][i]), float(r["data"]["sell_volume"][i])


def corr(a, b):
    ma, mb = statistics.fmean(a), statistics.fmean(b)
    sa = math.sqrt(sum((x - ma) ** 2 for x in a)); sb = math.sqrt(sum((y - mb) ** 2 for y in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb)


def main():
    rng = random.Random(20261218)
    res = {}
    for coin, (pair, sym) in COINS.items():
        hours = sorted(rng.randrange(T0 // 3600, T1 // 3600) * 3600 for _ in range(120))
        a, b, trades, calls = [], [], [], 0
        for h in hours:
            sb, ss, n, c = spot_hour(pair, h)
            pb, ps = perp_hour(sym, h)
            calls += c
            if sb + ss > 0 and pb + ps > 0:
                a.append(sb / (sb + ss) - 0.5); b.append(pb / (pb + ps) - 0.5); trades.append(n)
        r = corr(a, b); same = sum((x > 0) == (y > 0) for x, y in zip(a, b)) / len(a)
        res[coin] = {"hours": len(a), "corr": round(r, 3), "same_sign": round(same, 3), "poor": r < 0.3 or same < 0.6,
                     "spot_trades_per_hour_median": statistics.median(trades), "calls": calls}
        print(coin, res[coin], flush=True)
        (HERE / "spot_flow_sample.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
