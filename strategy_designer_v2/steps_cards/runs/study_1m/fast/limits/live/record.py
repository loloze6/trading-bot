"""Records Kraken Futures' PUBLIC stream (trades, book; no key, no order, ever) for the paper orders of paper.py.
  STUDY_CACHE=DIR nohup VENV_PYTHON limits/live/record.py &        -> STUDY_CACHE/stream/<UTC hour>_<connection>_<start>.csv.gz, outside git
Rows: time ms (Kraken's clock), coin, kind, a, b, c, d
  Q best buyer price, its size, best seller price, its size: at each change of a price, at most once a second when only a size changes    T a trade: price, size, side of the one who came to trade (1 buyer, -1 seller)
  H at each full hour, the book just before the first message after it: as Q     L the size shown at a price where a paper order waits (the two best prices of the hour, for 61 minutes): price, size, side of the book (1 buyers)
  G this connection had a hole (a break, or a message number missing): what hangs over it is thrown away by paper.py
Three connections; a break reconnects by itself. The proxy cuts them about once an hour, so TWO copies run (STREAM=stream, stream2; SOL, asked for on 2026-12-24 at 09:05 Paris, apart: COINS=SOL, stream3 and stream4): an order is lost only if both have a hole in it. Why this can't leak: it only writes down what has been said."""
import asyncio, gzip, json, os, ssl, sys, time
from pathlib import Path
import websockets
COINS = os.environ.get("COINS", "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE").split(); OUT = Path(os.environ.get("STUDY_CACHE", "/root/study_cache")) / os.environ.get("STREAM", "stream"); HOUR = 3600000; START = int(time.time())      # a file a start: one cut by a stop does not spoil the next
class Out:
    def __init__(s, n): s.n, s.h, s.f, s.last = n, None, None, 0
    def row(s, t, *r):
        h = time.strftime("%Y%m%d_%H", time.gmtime())
        if h != s.h: s.close(); s.h = h; s.f = gzip.open(OUT / f"{h}_{s.n}_{START}.csv.gz", "at", 5)
        s.f.write(",".join(map(str, (t, *r))) + "\n")
        if time.time() - s.last > 30: s.f.flush(); s.last = time.time()
    def close(s):
        if s.f: s.f.close()
class Coin:
    def __init__(s, c, out): s.c, s.o, s.b, s.a, s.seq, s.best, s.at, s.hour, s.watch = c, out, {}, {}, None, None, 0, None, {}
    def top(s):
        if not s.b or not s.a: return None
        x, y = max(s.b), min(s.a); return x, s.b[x], y, s.a[y]
    def snapshot(s, m): s.b = {q["price"]: q["qty"] for q in m["bids"] if q["qty"] > 0}; s.a = {q["price"]: q["qty"] for q in m["asks"] if q["qty"] > 0}; s.seq = m["seq"]; s.hour = m["timestamp"] // HOUR; s.best = s.top(); s.o.row(m["timestamp"], s.c, "Q", *(s.best or ("",) * 4))
    def book(s, m):
        t = m["timestamp"]
        if s.seq is None: return
        if m["seq"] != s.seq + 1: s.o.row(t, s.c, "G", m["seq"] - s.seq, "", "", "")
        s.seq = m["seq"]
        if t // HOUR > s.hour:
            s.hour = t // HOUR
            if s.best: s.o.row(s.hour * HOUR, s.c, "H", *s.best); e = s.hour * HOUR + 61 * 60000; s.watch[(1, s.best[0])] = e; s.watch[(-1, s.best[2])] = e
        side = 1 if m["side"] == "buy" else -1; d = s.b if side > 0 else s.a; p, q = m["price"], m["qty"]
        if q > 0: d[p] = q
        else: d.pop(p, None)
        if (side, p) in s.watch:
            if t <= s.watch[(side, p)]: s.o.row(t, s.c, "L", p, q, side, "")
            else: del s.watch[(side, p)]
        old = s.best
        if old and q > 0 and not (p >= old[0] if side > 0 else p <= old[2]): return
        if old and q == 0 and p != (old[0] if side > 0 else old[2]): return
        s.best = n = s.top()
        if n and (not old or n[0] != old[0] or n[2] != old[2] or t - s.at >= 1000): s.at = t; s.o.row(t, s.c, "Q", *n)
async def line(n, coins):
    o = Out(n); wait = 1; tls = ssl.create_default_context(cafile=os.environ.get("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt"))
    while True:
        S = {f"PF_{'XBT' if c == 'BTC' else c}USD": Coin(c, o) for c in coins}
        try:
            async with websockets.connect("wss://futures.kraken.com/ws/v1", ssl=tls, user_agent_header="research-client", max_queue=20000, ping_interval=20, ping_timeout=60) as w:
                for f in ("trade", "book"): await w.send(json.dumps({"event": "subscribe", "feed": f, "product_ids": list(S)}))
                began = time.time()
                while True:
                    m = json.loads(await asyncio.wait_for(w.recv(), 60)); k = m.get("feed"); c = S.get(m.get("product_id"))
                    if "event" in m or c is None:
                        if m.get("event") in ("error", "alert"): print(n, m, flush=True)
                        continue
                    if k == "book": c.book(m)
                    elif k == "trade": o.row(m["time"], c.c, "T", m["price"], m["qty"], 1 if m["side"] == "buy" else -1, "")
                    elif k == "book_snapshot": c.snapshot(m)
                    if time.time() - began > 60: wait = 1
        except Exception as e:
            t = int(time.time() * 1000); print(time.strftime("%F %T", time.gmtime()), n, repr(e)[:200], flush=True)
            for c in coins: o.row(t, c, "G", 0, "", "", "")
            await asyncio.sleep(wait); wait = min(wait * 2, 60)
async def main(): await asyncio.gather(*(line(i, COINS[i::3]) for i in range(min(3, len(COINS)))))
if __name__ == "__main__": OUT.mkdir(parents=True, exist_ok=True); asyncio.run(main())
