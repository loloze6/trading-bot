"""Stage (d), series #2, the designer's addition (00:47): does the trade count of the market the bot TRADES (Kraken
Futures' perpetual PF_<COIN>USD) agree with the one the backtest reads (Kraken SPOT, `number_of_trades` of
local_data/kraken_<COIN>_1d.csv)? (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md)

The futures' own count: Kraken Futures analytics `trade-count` and `trade-volume` (public, no key; daily buckets, from
the perpetual's opening, 2022-03-23 on 10 of the 19 coins). The check, fixed before reading (the stand-in rule of
2026-12-17: poor below a 0.3 correlation or below 60 % same sign), on the days both hold, 2022-04-01 to 2026-11-17, the
19 portfolio coins (no final coin):
  A. the day's change in log trade count, spot against futures (does activity move together?);
  B. the measure a strategy reads, the average trade size against its own 30-day base minus 1
     (AverageTradeSizeComponent, period 1, base_period 30), spot against futures.
A coin is a poor stand-in on a measure when either rule fails. Also reported: the median ratio futures / spot count.

  python3 -I .../trade_count_venue.py     -> trade_count_venue.json   (public endpoint, no key)
Why this cannot leak: it compares two records of past days; no decision reads it.
"""
import csv
import json
import math
import statistics
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
LOCAL = BOT / "local_data"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = [c for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c not in FINAL]
PF = {"BTC": "XBT"}
START, END = 1648771200, 1795392000          # 2022-04-01, 2026-11-23 (00:00 UTC)


def analytics(sym, kind):
    out, since = {}, START
    while since < END:
        url = (f"https://futures.kraken.com/api/charts/v1/analytics/{sym}/{kind}?interval=86400"
               f"&since={since}&to={END}")
        with urllib.request.urlopen(url, timeout=30) as r:
            d = json.load(r)["result"]
        for t, v in zip(d["timestamp"], d["data"]):
            out[time.strftime("%Y-%m-%d", time.gmtime(t))] = float(v)
        if not d.get("more") or not d["timestamp"]:
            break
        since = d["timestamp"][-1] + 86400
        time.sleep(0.3)
    return out


def spot(coin):
    with open(LOCAL / f"kraken_{coin}_1d.csv") as f:
        return {r["timestamp"][:10]: (float(r["number_of_trades"]), float(r["volume"]))
                for r in csv.DictReader(f) if r["number_of_trades"]}


def corr(a, b):
    ma, mb = statistics.fmean(a), statistics.fmean(b)
    sa = math.sqrt(sum((x - ma) ** 2 for x in a)); sb = math.sqrt(sum((y - mb) ** 2 for y in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb) if sa and sb else float("nan")


def size_measure(days, cnt, vol):
    """The component's measure on consecutive days: (vol/count today) / (sum vol / sum count over 30 days) - 1."""
    out = {}
    for i in range(29, len(days)):
        w = days[i - 29:i + 1]
        c30, v30 = sum(cnt[d] for d in w), sum(vol[d] for d in w)
        if cnt[days[i]] > 0 and c30 > 0 and v30 > 0:
            out[days[i]] = (vol[days[i]] / cnt[days[i]]) / (v30 / c30) - 1
    return out


def main():
    res = {}
    for coin in COINS:
        base = coin[:-3]
        sym = f"PF_{PF.get(base, base)}USD"
        fc, fv = analytics(sym, "trade-count"), analytics(sym, "trade-volume")
        sp = spot(coin)
        days = sorted(d for d in fc if d in sp and d in fv and fc[d] > 0 and sp[d][0] > 0 and d <= "2026-11-17")
        # A: daily change of log count, on consecutive days held by both
        pa, pb = [], []
        for d0, d1 in zip(days, days[1:]):
            pa.append(math.log(sp[d1][0] / sp[d0][0])); pb.append(math.log(fc[d1] / fc[d0]))
        ca = corr(pa, pb); sa = sum((x > 0) == (y > 0) for x, y in zip(pa, pb)) / len(pa)
        # B: the average-trade-size measure
        ms = size_measure(days, {d: sp[d][0] for d in days}, {d: sp[d][1] for d in days})
        mf = size_measure(days, {d: fc[d] for d in days}, {d: fv[d] for d in days})
        both = [d for d in ms if d in mf]
        cb = corr([ms[d] for d in both], [mf[d] for d in both])
        sb = sum((ms[d] > 0) == (mf[d] > 0) for d in both) / len(both)
        rec = {"perp": sym, "first_common_day": days[0], "days": len(days),
               "median_futures_over_spot_count": statistics.median(fc[d] / sp[d][0] for d in days),
               "A_log_count_change_corr": round(ca, 3), "A_same_sign": round(sa, 3),
               "B_trade_size_corr": round(cb, 3), "B_same_sign": round(sb, 3),
               "A_poor": ca < 0.3 or sa < 0.6, "B_poor": cb < 0.3 or sb < 0.6}
        res[coin] = rec
        print(coin, rec, flush=True)
    res["_summary"] = {"coins": len(COINS), "A_poor": sum(r["A_poor"] for k, r in res.items() if not k.startswith("_")),
                       "B_poor": sum(r["B_poor"] for k, r in res.items() if not k.startswith("_"))}
    print(res["_summary"])
    (HERE / "trade_count_venue.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
