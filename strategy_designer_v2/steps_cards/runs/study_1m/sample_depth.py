"""Order-book depth of Kraken Futures now: every ROUND minutes, for each coin, the average price paid beyond the middle price (bps, fee
apart) for orders of set sizes, walking the whole public book, both sides averaged. No key, no order.
  VENV_PYTHON runs/study_1m/sample_depth.py ROUNDS MINUTES
A size larger than the book holds: null. Appends to depth.jsonl."""
import json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
SIZES = [25, 100, 250, 1000, 2500, 10000, 25000, 100000, 250000, 1000000]
COINS = "AAVE ADA ALGO ATOM AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LTC NEAR TRX XRP XLM SOL UNI LINK SHIB XMR ZEC SUI TAO PEPE ONDO".split()
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=20).read())
def walk(levels, usd, mid):
    left, qty = usd, 0.0
    for p, q in levels:
        take = min(left, p * q); qty += take / p; left -= take
        if left <= 1e-9: return abs(usd / qty / mid - 1) * 1e4
    return None
def one(c):
    s = "PF_" + {"BTC": "XBT"}.get(c, c) + "USD"
    try:
        o = get(f"https://futures.kraken.com/derivatives/api/v3/orderbook?symbol={s}")["orderBook"]
        b, a = sorted(o["bids"], key=lambda x: -x[0]), sorted(o["asks"], key=lambda x: x[0]); mid = (b[0][0] + a[0][0]) / 2
        cost = []
        for z in SIZES:
            x, y = walk(b, z, mid), walk(a, z, mid); cost.append(None if x is None or y is None else round((x + y) / 2, 2))
        return {"coin": c, "t": datetime.now(timezone.utc).isoformat()[:19], "bps": cost}
    except Exception as e:
        return {"coin": c, "t": datetime.now(timezone.utc).isoformat()[:19], "error": type(e).__name__}
if __name__ == "__main__":
    n, gap = int(sys.argv[1]), float(sys.argv[2]) * 60; f = Path(__file__).with_name("depth.jsonl")
    for i in range(n):
        t = time.time()
        with ThreadPoolExecutor(4) as ex: rows = list(ex.map(one, COINS))
        with f.open("a") as g: g.writelines(json.dumps(r) + "\n" for r in rows)
        if i < n - 1: time.sleep(max(0, gap - time.time() + t))
