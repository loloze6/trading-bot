"""After a large trade eats the best prices on Kraken Futures, in how many seconds is the money back? The recorder: public order books and trades, live feed. ONLY COSTS ARE READ: these days are after
2026-08-31, so no return, no signal and no strategy result is computed, here or in refill_read.py. No order is sent, no key is used.
  nohup VENV_PYTHON refill.py UNTIL(UTC, 2026-12-24T23:10) &      one process a group of coins; appends to ~/refill_events.jsonl, outside git
- LARGE TRADE = the fills of one side of one coin within 50 ms, together at least 1,000 USD, at 2 prices or more (so the best price was eaten whole).
- BEFORE = the book as it stood 0.2 to 1.3 s before the trade (a picture is kept each second), so that nothing of the trade is in it. AFTER = 0.1, 0.5, 1, 2, 5, 10, 20, 30, 60 s after.
- At each moment, on the eaten side: `c` = the distance from that moment's own middle price to the average price of an order of 250, 1,000 and 5,000 USD (bps); `m` = the money resting at the old prices, i.e. no
  worse than the last price a 5,000 USD order would have reached before the trade, as a share of what rested there before.
- CONTROL = the same measures from a moment drawn at random, about one a minute and coin, side drawn too: what a book does by itself in 60 seconds.
- `lag` = our clock less Kraken's at the trade, in ms; a gap in the feed's numbering drops the book and asks for it again; what was being followed then is dropped, and counted.
Why this can't leak: only distances and money in the book are kept, no price. `m` falls when the price itself has left the old level: it says what the next part of a cut order would find there, a cost;
  it is never read as a move to trade on."""
import asyncio, heapq, json, multiprocessing, random, sys, time
from datetime import datetime, timezone
from pathlib import Path
import aiohttp
LIVE = Path.home() / "refill_events.jsonl"; OFF = [0.1, 0.5, 1, 2, 5, 10, 20, 30, 60]; SIZES = [250, 1000, 5000]
GROUPS = ["BTC", "ETH XRP", "LTC BCH ADA ATOM ALGO TRX DOT AVAX", "NEAR ZEC XMR CRV AAVE INJ FIL GRT", "DOGE SUI LDO ONDO TAO PEPE"]; sym = lambda c: "PF_" + {"BTC": "XBT"}.get(c, c) + "USD"
def top(book, side):      # the side a purchase eats is the asks: lowest first
    return heapq.nsmallest(80, book["sell"].items()) if side == "buy" else heapq.nlargest(80, book["buy"].items())
def cost(lv, mid, usd):   # bps from mid, and the last price reached
    left, q = usd, 0.0
    for p, z in lv:
        x = min(left, p * z); q += x / p; left -= x
        if left <= 1e-9: return abs(usd / q / mid - 1) * 1e4, p
    return None, None
def money(lv, side, lim): return sum(p * z for p, z in lv if (p <= lim if side == "buy" else p >= lim))
def look(lv, mid, side, ref=None):
    c = [cost(lv, mid, s) for s in SIZES]; lim = ref[0] if ref else c[-1][1]
    if lim is None: return None
    m = money(lv, side, lim); return [None if x is None else round(x, 2) for x, _ in c], round(m / ref[1], 3) if ref else 1.0, (lim, m)
def write(rows):
    with LIVE.open("a") as f: f.writelines(json.dumps(r) + "\n" for r in rows)
class Coin:
    def __init__(s, c): s.c, s.b, s.seq, s.pics, s.fills, s.follow, s.dropped = c, None, None, [], [], [], 0
    def reset(s): s.b, s.pics, s.fills = None, [], []; s.dropped += len(s.follow); s.follow = []
    def pic(s): lo, hi = top(s.b, "sell"), top(s.b, "buy"); return (time.time(), {"buy": hi, "sell": lo}, (lo[0][0] + hi[0][0]) / 2) if lo and hi and lo[0][0] < hi[0][0] else None
    def start(s, t, side, usd, n, lag, kind):
        p = next((x for x in reversed(s.pics) if t - 1.3 <= x[0] <= t - 0.2), None)
        if not p: return
        r = look(p[1][side], p[2], side)
        if r: s.follow.append({"t": t, "side": side, "ref": r[2], "i": 0, "row": {"coin": s.c, "at": round(t, 2), "kind": kind, "usd": round(usd), "prices": n, "lag": lag, "band": round(r[2][1]), "before": r[0], "c": [], "m": []}})
    def step(s, now):
        if s.fills and now - s.fills[0][0] > 0.05:
            for side in ("buy", "sell"):
                g = [f for f in s.fills if f[1] == side]; u = sum(p * q for _, _, p, q, _ in g); n = len({f[2] for f in g})
                if u >= 1000 and n >= 2: s.start(g[0][0], side, u, n, g[0][4], "trade")
            s.fills = []
        out = []
        for f in s.follow:
            if now < f["t"] + OFF[f["i"]]: continue
            p = s.pic(); r = p and look(p[1][f["side"]], p[2], f["side"], f["ref"]); f["row"]["c"].append(r and r[0]); f["row"]["m"].append(r and r[1]); f["i"] += 1
            if f["i"] == len(OFF): out.append(f["row"])
        s.follow = [f for f in s.follow if f["i"] < len(OFF)]; return out
async def feed(coins, end):
    K = {sym(c): Coin(c) for c in coins}
    async def clock():
        last = 0
        while time.time() < end:
            now = time.time(); rows = []
            for k in K.values():
                if not k.b: continue
                rows += k.step(now)
                if now - last >= 1 and (p := k.pic()):
                    k.pics = k.pics[-2:] + [p]
                    if random.random() < 1 / 60: k.start(now + 0.3, random.choice(["buy", "sell"]), 0, 0, None, "control")
            if now - last >= 1: last = now
            if rows: write(rows)
            await asyncio.sleep(0.02)
    ck = asyncio.create_task(clock())
    while time.time() < end:
        try:
            async with aiohttp.ClientSession(trust_env=True, headers={"User-Agent": "research-client"}) as S, S.ws_connect("wss://futures.kraken.com/ws/v1", heartbeat=20, max_msg_size=0) as w:
                for f in ("book", "trade"): await w.send_json({"event": "subscribe", "feed": f, "product_ids": list(K)})
                async for msg in w:
                    if time.time() > end: break
                    d = json.loads(msg.data); k = K.get(d.get("product_id")); f = d.get("feed")
                    if not k or "event" in d: continue
                    if f == "book_snapshot": k.reset(); k.b = {"buy": {x["price"]: x["qty"] for x in d["bids"]}, "sell": {x["price"]: x["qty"] for x in d["asks"]}}; k.seq = d["seq"]
                    elif f == "book" and k.b:
                        if d["seq"] != k.seq + 1: raise RuntimeError("gap")
                        k.seq = d["seq"]; b = k.b[d["side"]]
                        if d["qty"] > 0: b[d["price"]] = d["qty"]
                        else: b.pop(d["price"], None)
                    elif f == "trade" and k.b: k.fills.append((time.time(), d["side"], d["price"], d["qty"], round(time.time() * 1000 - d["time"])))
        except Exception as e: write([{"broke": type(e).__name__ + " " + str(e)[:60], "coins": coins, "at": round(time.time())}])
        for k in K.values(): k.reset()
        await asyncio.sleep(2)
    await ck; write([{"dropped": {k.c: k.dropped for k in K.values()}}])
def group(g, end): asyncio.run(feed(g.split(), end))
if __name__ == "__main__":
    k = {"buy": [], "sell": []}; lv = [(100.0, 5.0), (101.0, 100.0)]; c, l = cost(lv, 99.5, 1000)      # by hand: 500 at 100 and 500 at 101
    assert abs(c - ((1000 / (5 + 500 / 101)) / 99.5 - 1) * 1e4) < 1e-6 and l == 101.0 and money(lv, "buy", 100.0) == 500 and sum(len(g.split()) for g in GROUPS) == 25
    end = datetime.fromisoformat(sys.argv[1]).replace(tzinfo=timezone.utc).timestamp(); P = [multiprocessing.Process(target=group, args=(g, end)) for g in GROUPS]; [p.start() for p in P]; [p.join() for p in P]
