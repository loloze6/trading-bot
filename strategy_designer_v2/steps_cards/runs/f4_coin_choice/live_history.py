"""F4 (the coin choice), measured on Kraken Futures' public API: for each coin of v8's research (25 portfolio coins and
the 7 final coins), its linear perpetual, its hourly history over the portfolio's longest warm-up (962 days back from
now) and its holes, and the value of its smallest order. Public endpoints only, no key. Writes live_history.json here.

  python3 live_history.py
"""
import json, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "ONDO", "PEPE", "SUI", "TAO", "TRX", "XMR", "XRP", "ZEC",          # the 25 portfolio coins
         "XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB"]                                  # the 7 final coins
WARM_DAYS = 962                                                                              # v8's longest warm-up
H = 3600


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}), timeout=30) as r:
                return json.loads(r.read())
        except Exception:
            time.sleep(2 * (i + 1))
    raise RuntimeError(url)


def symbol(c):
    return "PF_" + ("XBT" if c == "BTC" else c) + "USD"


def candles(sym, start, end):
    """Hourly candle start times (s) from `start` to `end`, paging through the chart API."""
    out, t = [], start
    while t < end:
        page = get(f"https://futures.kraken.com/api/charts/v1/trade/{sym}/1h?from={t}&to={min(end, t + 2000 * H)}")["candles"]
        out += [c["time"] // 1000 for c in page]
        t = min(end, t + 2000 * H)
    return sorted(set(out))


def main():
    now = int(datetime.now(timezone.utc).timestamp()) // H * H
    start = now - WARM_DAYS * 86400
    inst = {i["symbol"].upper(): i for i in get("https://futures.kraken.com/derivatives/api/v3/instruments")["instruments"]}
    tick = {t["symbol"].upper(): t for t in get("https://futures.kraken.com/derivatives/api/v3/tickers")["tickers"]}
    rows = []
    for c in COINS:
        s = symbol(c)
        i = inst.get(s)
        if i is None:
            rows.append({"coin": c, "symbol": s, "listed": False}); continue
        ts = candles(s, start, now)
        gaps = [(a, b) for a, b in zip(ts, ts[1:]) if b - a > H]
        longest = max(gaps, key=lambda g: g[1] - g[0], default=None)
        price = float(tick.get(s, {}).get("markPrice") or tick.get(s, {}).get("last") or 0)
        step = 10 ** -int(i.get("contractValueTradePrecision", 0))
        rows.append({"coin": c, "symbol": s, "listed": True, "tradeable": i.get("tradeable"),
                     "first_hour": datetime.fromtimestamp(ts[0], timezone.utc).isoformat() if ts else None,
                     "hours": len(ts), "hours_expected": (now - start) // H,
                     "covers_from_start": bool(ts) and ts[0] <= start,
                     "missing_hours": (now - start) // H - len(ts),
                     "longest_hole_hours": (longest[1] - longest[0]) // H - 1 if longest else 0,
                     "longest_hole_from": datetime.fromtimestamp(longest[0], timezone.utc).isoformat() if longest else None,
                     "step": step, "price": price, "smallest_order_usd": round(step * price, 4)})
        print(rows[-1])
    (HERE / "live_history.json").write_text(json.dumps({"measured_utc": datetime.now(timezone.utc).isoformat(),
                                                        "warm_days": WARM_DAYS, "coins": rows}, indent=1) + "\n")


if __name__ == "__main__":
    main()
