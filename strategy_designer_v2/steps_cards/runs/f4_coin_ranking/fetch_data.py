"""F4 coin ranking, inputs 2 to 5 from Kraken Futures' public API (no key, generic User-Agent):
- universe.json: every PF_* instrument (listed, tradeable, step, last price, category, fee schedule);
- daily_futures.csv.gz: daily closes (UTC days, last trade price) of each coin's perpetual, whole history;
- hourly_summary.json: filter 3 (hourly candles over the last 962 days: first hour, holes, longest hole, warm-up);
- funding.csv.gz: hourly relative funding rates, the last 365 days (the API returns about one year).
Caches in this folder; rerun to refresh.   python3 fetch_data.py
"""
import csv, gzip, json, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "research-client"}
H, D = 3600, 86400
WARM_DAYS = 962
NOW = int(time.time()) // H * H


def get(url):
    err = None
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.loads(r.read())
        except Exception as e:
            err = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"{url}: {err}")


def candles(sym, res, start, end, step):
    out, t = {}, start
    while t < end:
        page = get(f"https://futures.kraken.com/api/charts/v1/trade/{sym}/{res}?from={t}&to={min(end, t + step)}")["candles"]
        for c in page:
            out[c["time"] // 1000] = float(c["close"])
        t += step
    return out


def one(sym):
    daily = candles(sym, "1d", 1577836800, NOW, 1500 * D)               # from 2020-01-01
    start = NOW - WARM_DAYS * D
    hrs = sorted(candles(sym, "1h", start, NOW, 2000 * H))
    gaps = [(a, b) for a, b in zip(hrs, hrs[1:]) if b - a > H]
    big = [g for g in gaps if g[1] - g[0] > D + H]                      # holes of more than a day
    longest = max(gaps, key=lambda g: g[1] - g[0], default=None)
    iso = lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d %H:%M")
    last_any = gaps[-1][1] if gaps else (hrs[0] if hrs else None)
    last_big = big[-1][1] if big else (hrs[0] if hrs else None)
    h = {"first_hour": iso(hrs[0]) if hrs else None, "hours": len(hrs), "hours_expected": (NOW - start) // H,
         "covers_from_start": bool(hrs) and hrs[0] <= start + H, "holes": len(gaps), "holes_over_1_day": len(big),
         "longest_hole_hours": (longest[1] - longest[0]) // H - 1 if longest else 0,
         "longest_hole_end": iso(longest[1]) if longest else None,
         "warmup_days_since_last_hole": round((NOW - last_any) / D, 1) if last_any else 0,
         "warmup_days_since_last_hole_over_1_day": round((NOW - last_big) / D, 1) if last_big else 0}
    fr = get(f"https://futures.kraken.com/derivatives/api/v3/historical-funding-rates?symbol={sym}")["rates"]
    fund = [(r["timestamp"], r["relativeFundingRate"]) for r in fr]
    return sym, daily, h, fund


def main():
    inst = get("https://futures.kraken.com/derivatives/api/v3/instruments")["instruments"]
    tick = {t["symbol"]: t for t in get("https://futures.kraken.com/derivatives/api/v3/tickers")["tickers"]}
    uni = []
    for i in sorted((i for i in inst if i["symbol"].startswith("PF_")), key=lambda i: i["symbol"]):
        t = tick.get(i["symbol"], {})
        uni.append({"symbol": i["symbol"], "coin": i["base"], "tradeable": bool(i.get("tradeable")), "suspended": bool(i.get("suspended")),
                    "category_venue": i.get("category"), "tradfi": bool(i.get("tradfi")), "fee_schedule": i.get("feeScheduleUid"),
                    "step": 10 ** -int(i.get("contractValueTradePrecision", 0)), "contract_size": i.get("contractSize"),
                    "price": float(t.get("markPrice") or t.get("last") or 0), "opened": i.get("openingDate"),
                    "max_position": i.get("maxPositionSize"), "impact_mid_size": i.get("impactMidSize")})
    (HERE / "universe.json").write_text(json.dumps({"measured_utc": datetime.now(timezone.utc).isoformat(), "instruments": uni}, indent=1) + "\n")
    print("universe", len(uni), flush=True)
    syms = [u["symbol"] for u in uni if u["tradeable"]]
    summ, dly, fnd = {}, {}, {}
    def safe(s):
        try:
            return one(s)
        except Exception as e:
            return s, None, {"error": str(e)[:200]}, []
    with ThreadPoolExecutor(4) as ex:
        for k, (s, d, h, f) in enumerate(ex.map(safe, syms)):
            summ[s], dly[s], fnd[s] = h, d, f
            if k % 20 == 0:
                print(k, s, h.get("first_hour"), h.get("longest_hole_hours"), flush=True)
    (HERE / "hourly_summary.json").write_text(json.dumps({"measured_utc": datetime.now(timezone.utc).isoformat(), "warm_days": WARM_DAYS, "coins": summ}, indent=1) + "\n")
    with gzip.open(HERE / "daily_futures.csv.gz", "wt", newline="") as f:
        w = csv.writer(f); w.writerow(["symbol", "day", "close"])
        for s, d in dly.items():
            for t, c in sorted((d or {}).items()):
                w.writerow([s, datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d"), c])
    with gzip.open(HERE / "funding.csv.gz", "wt", newline="") as f:
        w = csv.writer(f); w.writerow(["symbol", "timestamp", "relative_rate"])
        for s, fl in fnd.items():
            for r in fl:
                w.writerow([s, *r])
    print("done")


if __name__ == "__main__":
    main()
