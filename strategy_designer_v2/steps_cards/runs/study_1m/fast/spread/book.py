"""Kraken Futures' order book at a past instant, rebuilt from its public history of order events (api/history/v3/market/PF_<COIN>USD/orders, free, no key, from 2022).
  VENV_PYTHON book.py test | check     test: a made-up book; check: the rebuild beside the live books of ../../depth.jsonl (2026-12-23), the proof of this file -> check.json
HOW. An event carries the order before and after it (price, quantity, time of its last change). An order was in the book at the instant T if
  (after T)  the first event seen on it after T shows it already there, last changed at or before T: its price and quantity were then the ones before that event;
  (before T) or its last event before T placed or changed it, and nothing after T contradicts it.
Pages of 1,000 events are read forward and backward from T. An order nobody touched in that window is NOT seen: the true book holds at least what is rebuilt, so the cost found is, for that reason, too HIGH if wrong.
GHOSTS (found 2026-12-24, 18 of the first 326 instants of 2022, 1 of 807 in 2023 and 2024): the history sometimes lacks the event that ends an order, which then seems alive and crosses the other side. A resting order
  cannot be placed across a live one, so of two that cross the OLDER is dead: it is taken out (uncross). A ghost that crosses nothing is not seen and makes the cost too LOW: so beside it, `strict`: only the orders
  a LATER event proves alive (forward alone). The truth is between the two.
Makers change their best prices every few seconds, which is why a short window is enough near the price: `check` measures it.
COST of an order of z USD: walk the book, average price paid beyond the middle of best buy and best sell, both sides averaged, in bps, fee apart (the definition of sample_depth.py). None: the book seen is too small."""
import json, sys, time, calendar, urllib.request, random
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; SIZES = (25, 250, 2500, 10000); URL = "https://futures.kraken.com/api/history/v3/market/PF_{}USD/orders?"
def page(c, q):
    for i in range(4):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(URL.format("XBT" if c == "BTC" else c) + q, headers={"User-Agent": "research-client"}), timeout=60).read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return {"elements": []}
            time.sleep(min(2 ** i, 60) + random.random())
        except Exception: time.sleep(min(2 ** i, 60) + random.random())
    raise RuntimeError((c, q))
def events(c, T, way, pages=1, span=60000):
    """way +1: from T on, at most `span` ms; -1: before T, newest first."""
    out, tok = [], None
    for _ in range(pages):
        d = page(c, (f"sort=asc&since={T + 1}&before={T + span}" if way > 0 else f"sort=desc&since={T - span}&before={T + 1}") + "&count=1000" + (f"&continuationToken={tok}" if tok else "")); out += d["elements"]; tok = d.get("continuationToken")
        if not tok or not d["elements"]: break
    return out
def rebuild(fwd, bwd, T):
    """-> bids [(price, quantity)] best first, asks best first"""
    seen, live = set(), {}
    for e in fwd:
        k, v = next(iter(e["event"].items())); o = v.get("oldOrder") or v.get("order")
        if k in ("OrderRejected",) or not o or e["timestamp"] <= T: continue
        u = o["uid"]
        if u in seen: continue
        seen.add(u)
        if k != "OrderPlaced" and o["lastUpdateTimestamp"] <= T and o["timestamp"] <= T: live[u] = o
    for e in bwd:
        k, v = next(iter(e["event"].items()))
        if k == "OrderRejected" or e["timestamp"] > T: continue
        o = v.get("newOrder") or (v.get("oldOrder") if k == "OrderEditRejected" else None) or v.get("order")
        if not o or o["uid"] in seen: continue
        seen.add(o["uid"])
        if k != "OrderCancelled" and v.get("reason") != "full_fill" and o["orderType"] != "IoC": live[o["uid"]] = o
    side = {"Buy": [], "Sell": []}
    for o in live.values():
        q = float(o["quantity"])
        if q > 0 and o.get("limitPrice"): side[o["direction"]].append((float(o["limitPrice"]), q, o["lastUpdateTimestamp"]))
    b, a = sorted(side["Buy"], key=lambda x: -x[0]), sorted(side["Sell"], key=lambda x: x[0])
    while b and a and b[0][0] >= a[0][0]: (b if b[0][2] <= a[0][2] else a).pop(0)      # uncross: the older is a ghost
    return [x[:2] for x in b], [x[:2] for x in a]
def walk(L, usd, mid):
    left, qty = usd, 0.0
    for p, q in L:
        t = min(left, p * q); qty += t / p; left -= t
        if left <= 1e-9: return abs(usd / qty / mid - 1) * 1e4
def costs(b, a, sizes=SIZES):
    if not b or not a: return None
    mid = (b[0][0] + a[0][0]) / 2; r = {"mid": mid, "half": (a[0][0] - b[0][0]) / 2 / mid * 1e4}
    for z in sizes: x, y = walk(b, z, mid), walk(a, z, mid); r[z] = None if x is None or y is None else (x + y) / 2
    return r
def at(c, T): f, w = events(c, T, 1), events(c, T, -1); return costs(*rebuild(f, w, T)), costs(*rebuild(f, [], T))      # the book, and the strict one
if __name__ == "__main__":
    if sys.argv[1] == "test":
        o = lambda u, d, p, q, t, l: {"uid": u, "direction": d, "limitPrice": str(p), "quantity": str(q), "timestamp": t, "lastUpdateTimestamp": l, "orderType": "Post"}; E = lambda t, k, **v: {"timestamp": t, "event": {k: v}}
        f = [E(1010, "OrderCancelled", order=o("a", "Buy", 99, 1, 500, 900)), E(1020, "OrderPlaced", order=o("b", "Buy", 99.9, 1, 1020, 1020)), E(1030, "OrderUpdated", oldOrder=o("b", "Buy", 99.9, 1, 1020, 1020), newOrder=o("b", "Buy", 99.8, 1, 1020, 1030), reason="edited_by user"), E(1040, "OrderUpdated", oldOrder=o("c", "Sell", 101, 2, 800, 950), newOrder=o("c", "Sell", 100.1, 2, 800, 1040), reason="edited_by user")]
        w = [E(990, "OrderCancelled", order=o("d", "Sell", 100.2, 5, 100, 100), reason="x"), E(980, "OrderPlaced", order=o("e", "Buy", 98, 3, 980, 980), reason="new_user_order"), E(970, "OrderUpdated", oldOrder=o("g", "Buy", 99.5, 1, 1, 1), newOrder=o("g", "Buy", 99.5, 0, 1, 970), reason="full_fill"), E(960, "OrderPlaced", order=o("d", "Sell", 100.2, 5, 960, 960), reason="new_user_order")]
        b, a = rebuild(f, w, 1000); assert b == [(99.0, 1.0), (98.0, 3.0)] and a == [(101.0, 2.0)], (b, a); g = [E(1010, "OrderCancelled", order=o("n", "Sell", 97, 1, 990, 990))]; assert rebuild(g, w, 1000) == ([], [(97.0, 1.0)]), rebuild(g, w, 1000); print("placed after, cancelled before, filled before: left out; changed after: its price before; an old order crossed by a newer one: out. ok")
    if sys.argv[1] == "check":
        L = [json.loads(l) for l in (HERE.parents[1] / "depth.jsonl").open()]; L = [q for q in L if q.get("bps")]; t = sorted({q["t"][:16] for q in L}); print(len(L), "live books,", len(t), "rounds", flush=True); ms = lambda s: calendar.timegm(time.strptime(s, "%Y-%m-%dT%H:%M:%S")) * 1000
        # the live line is stamped, to the second, when the answer had come: the book is of up to a second before; taken 300 ms before the stamp's middle
        def one(q): T = ms(q["t"]) + 200; f, w = events(q["coin"], T, 1, 4), events(q["coin"], T, -1, 4); return q, {n: costs(*rebuild(f[:k * 1000], w[:j * 1000], T), (25, 250, 2500)) for n, k, j in (("1 forward", 1, 0), ("1 and 1", 1, 1), ("2 and 2", 2, 2), ("4 and 4", 4, 4))}, (f[-1]["timestamp"] - T) / 1000 if f else None, len(f)
        s = time.time()
        with ThreadPoolExecutor(12) as ex: R = list(ex.map(one, L))
        print("seconds", round(time.time() - s)); out = {}; Z = {25: 0, 250: 2, 2500: 4}
        for n in ("1 forward", "1 and 1", "2 and 2", "4 and 4"):
            for z, i in Z.items():
                p = [(q["bps"][i], x[n] and x[n][z]) for q, x, _, _ in R if q["bps"][i] is not None]; g = np.array([(a, b) for a, b in p if b is not None]); d = g[:, 1] - g[:, 0]; out[f"{n}, {z} USD"] = {"books": len(p), "rebuilt": len(g), "live, average": round(float(g[:, 0].mean()), 2), "rebuilt, average": round(float(g[:, 1].mean()), 2), "middle": [round(float(np.median(g[:, k])), 2) for k in (0, 1)], "gap: middle, 5 and 95 of 100": [round(float(v), 2) for v in np.quantile(d, [.5, .05, .95])], "within 1 bp, of 100": round(100 * float((abs(d) <= 1).mean())), "correlation": round(float(np.corrcoef(g.T)[0, 1]), 3)}; print(n, z, out[f"{n}, {z} USD"], flush=True)
        x = [r["4 and 4"] for _, r, _, _ in R if r["4 and 4"]]; out["crossed (best buy above best sell), of 100"] = {n: round(100 * float(np.mean([r[n]["half"] < 0 for _, r, _, _ in R if r[n]])), 1) for n in ("1 forward", "1 and 1", "2 and 2", "4 and 4")}; print(out["crossed (best buy above best sell), of 100"]); (HERE / "check.json").write_text(json.dumps(out, indent=0) + "\n")
