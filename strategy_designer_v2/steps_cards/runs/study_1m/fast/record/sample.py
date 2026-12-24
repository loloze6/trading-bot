"""Direction 26: how large, measured on real minutes. Public streams and pages only: no key, no order. Sizes, counts and seconds are printed; no price is shown, no return is computed.
  VENV_PYTHON record/sample.py live [MINUTES]    Kraken Futures' stream, 25 coins: bytes a day of 4 ways of keeping it, compressed        VENV_PYTHON record/sample.py later    what it takes to get the same later, from the public history of orders
Ways kept: `events` every message of the book and the trades | `best 1 s` best price and size each side, once a second when changed | `ten 10 s` ten levels a side every 10 seconds | `ten hour` ten levels at 8 moments of an hour (-60, -2, 0, 5, 20, 60, 300, 1800 s) | `trades` all trades.
Limits: a few minutes of one hour are not a day; days with large moves are heavier (said with the result)."""
import asyncio, gzip, json, ssl, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); sym = lambda c: f"PF_{'XBT' if c == 'BTC' else c}USD"
def z(rows): return len(gzip.compress("\n".join(rows).encode(), 9))
async def live(minutes):
    import websockets, os
    ev, best, ten, tr, B, last, ids = [], [], [], [], {}, {}, [sym(c) for c in COINS]; n = {i: 0 for i in ids}; nt = dict(n); end = time.time() + 60 * minutes; tick = {"b": 0, "t": 0}; cuts = 0
    def snap(depth, out, now):
        for i, (b, a) in B.items():
            if not b or not a: continue
            x = sorted(b.items(), reverse=True)[:depth]; y = sorted(a.items())[:depth]
            if depth == 1 and last.get(i) == (x, y): continue
            if depth == 1: last[i] = (x, y)
            out.append(f"{int(now)},{i}," + ",".join(f"{p:g},{q:g}" for p, q in x + y))
    while time.time() < end:
        try:
            async with websockets.connect("wss://futures.kraken.com/ws/v1", max_size=None) as w:
                for f in ("book", "trade"): await w.send(json.dumps({"event": "subscribe", "feed": f, "product_ids": ids}))
                while time.time() < end:
                    try: m = await asyncio.wait_for(w.recv(), 1)
                    except asyncio.TimeoutError: m = None
                    now = time.time()
                    if m:
                        d = json.loads(m); f, i = (None if "event" in d else d.get("feed")), d.get("product_id")
                        if f == "book_snapshot": B[i] = [{q["price"]: q["qty"] for q in d[k]} for k in ("bids", "asks")]
                        elif f == "book" and "price" in d and i in B:
                            ev.append(m); n[i] += 1; s = B[i][0 if d["side"] == "buy" else 1]
                            if d["qty"] > 0: s[d["price"]] = d["qty"]
                            else: s.pop(d["price"], None)
                        elif f == "trade": ev.append(m); tr.append(f"{d['time']},{i},{d['price']},{d['qty']},{d['side']},{d.get('type')}"); nt[i] += 1
                    if now - tick["b"] >= 1: tick["b"] = now; snap(1, best, now)
                    if now - tick["t"] >= 10: tick["t"] = now; snap(10, ten, now)
        except Exception as e: cuts += 1; print("cut:", type(e).__name__, str(e)[:80], flush=True); await asyncio.sleep(1)
    k = 1440 / minutes / 1e6; one = ten[-len(B):]; o = {"minutes": minutes, "at (UTC)": time.strftime("%Y-%m-%d %H:%M", time.gmtime()), "coins with a book": len(B), "cuts": cuts, "MB a day, compressed": {"events": round(z(ev) * k, 1), "best 1 s": round(z(best) * k, 1), "ten 10 s": round(z(ten) * k, 1), "ten hour": round(z(one) * 8 * 24 / 1e6, 2), "trades": round(z(tr) * k, 2)}, "book messages a second": {"BTC": round(n[sym("BTC")] / 60 / minutes, 1), "all 25": round(sum(n.values()) / 60 / minutes, 1)}, "trades a minute, all 25": round(sum(nt.values()) / minutes, 1)}
    print(json.dumps(o, indent=1)); (HERE / "sample_live.json").write_text(json.dumps(o, indent=1) + "\n")
def page(a):
    i, t = a; u = f"https://futures.kraken.com/api/history/v3/market/{i}/orders?since={t}&before={t + 3600000}&sort=asc&count=1000"; s = time.time()
    for q in range(3):
        try: e = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())["elements"]; return i, len(e), (e[-1]["timestamp"] - e[0]["timestamp"]) / 1000, time.time() - s
        except Exception as x: err = type(x).__name__; time.sleep(2)
    return i, 0, None, err
def later():
    out = {}; 
    for day in ("2024-06-12", "2026-12-22"):
        base = int(time.mktime(time.strptime(day, "%Y-%m-%d"))) * 1000; jobs = [(sym(c), base + int(h * 3600000) + 1230000) for c in ("BTC", "ETH", "XRP", "ADA", "GRT") for h in (3, 9, 15, 21)]
        with ThreadPoolExecutor(4) as ex: R = list(ex.map(page, jobs))
        for i in dict.fromkeys(r[0] for r in R): v = [r for r in R if r[0] == i and r[2]]; s, w = sum(r[2] for r in v), sum(r[3] for r in v); out[f"{day} {i}"] = {"events a day, millions": round(sum(r[1] for r in v) / s * 86400 / 1e6, 2), "hours to fetch one day, one page at a time": round(86400 / s * w / 3600, 1)} if s else "no answer"
    print(json.dumps(out, indent=1)); (HERE / "sample_later.json").write_text(json.dumps(out, indent=1) + "\n")
if __name__ == "__main__": asyncio.run(live(float(sys.argv[2]) if len(sys.argv) > 2 else 15)) if sys.argv[1] == "live" else later()
