"""Digs 13 and 14: the data. Public, past, no key, no live connection.   VENV_PYTHON follow/data.py binance | windows [COINS] | around [COINS] | bitfinex | proof      -> /root/cache/follow (outside git, resumes)
binance   the perpetual's trades of the 36 days (archive aggTrades): time ms, price, size, +1 when the buyer took.
windows   Kraken Futures' order events and trades of plan.json's random windows, with a lead (BTC, ETH 60 s, others 5 minutes) that rebuilds the book: an order already there shows itself at its first event.
around    the same around the moves drawn: BTC, ETH from 100 s before to 66 s after, and from 270 to 301 s after; the others from 120 s before to 311 s after.
bitfinex  trades of BTC, ETH in the same windows: the third clock.
The book is rebuilt by queue/replay.py (book, market), unchanged. proof: share of trades made at the best price rebuilt just before them (95 of 100 asked for; a window under it is thrown away and counted), windows where orders cross.
Why this can't leak: files are read whole; what is known when is decided in the measures, by the exchanges' own stamps (CLOCKS.md)."""
import gzip, io, json, pickle, sys, time, urllib.error, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "queue")]; from plan import COINS, LONG; import replay as Q
D = Path("/root/cache/follow"); D.mkdir(parents=True, exist_ok=True); PLAN = json.loads((HERE / "plan.json").read_text()); LEAD = lambda c: 60000 if c in LONG else 300000; STEP = {"BTC": 3000, "ETH": 8000}; ms = lambda t: int(pd.Timestamp(t).timestamp() * 1000)
def raw(u):
    for i in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e; time.sleep(min(2 ** i, 30))
        except Exception as e: err = e; time.sleep(min(2 ** i, 30))
    raise err
def trades(c, day): return np.load(D / f"bn_{c}_{day}.npy", mmap_mode="r")
def middle(b):
    """Binance's middle, seen through its trades: half way between the last price paid by a buyer who took and the last got by a seller who took; when they cross, the older gives way. -> time, price"""
    return _mid(*(np.array(b[:, k], dtype=np.float64) for k in (0, 1, 3)))
@njit(cache=True)
def _mid(t, p, s):
    o = np.empty(len(t)); a = b = p[0]
    for i in range(len(t)):
        if s[i] > 0:
            a = p[i]
            if b > a: b = a
        else:
            b = p[i]
            if a < b: a = b
        o[i] = (a + b) / 2
    return t, o
def binance(a):
    c, day = a; f = D / f"bn_{c}_{day}.npy"
    if f.exists(): return
    b = raw(f"https://data.binance.vision/data/futures/um/daily/aggTrades/{c}USDT/{c}USDT-aggTrades-{day}.zip"); z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), usecols=["price", "quantity", "transact_time", "is_buyer_maker"]); o = np.c_[x.transact_time, x.price, x.quantity, np.where(x.is_buyer_maker, -1, 1)]; o = o[np.argsort(o[:, 0], kind="stable")]; np.save(f.with_suffix(".tmp.npy"), o); f.with_suffix(".tmp.npy").replace(f)
def pages(c, kind, a, z):
    u = f"{Q.URL}history/v3/market/PF_{'XBT' if c == 'BTC' else c}USD/{kind}?since={a}&before={z}&sort=asc&count=1000"; t, out = None, []
    while True:
        d = json.loads(raw(u + (f"&continuationToken={urllib.parse.quote(t)}" if t else ""))); out += d["elements"]; t = d.get("continuationToken")
        if not t: return out
def grab(f, c, a, z, ex):
    """events and trades of [a, z) ms -> file f"""
    if f.exists(): return 0
    cut = list(range(a, z, STEP.get(c, 60000))) + [z]; seen, O = set(), []
    for p in ex.map(lambda q: pages(c, "orders", q[0], q[1] + 1), zip(cut, cut[1:])):
        for e in p:
            if e["uid"] not in seen: seen.add(e["uid"]); O.append(Q.slim(e))
    E = [Q.trade(e) for e in pages(c, "executions", a, z)]; O.sort(key=lambda r: r[0]); E.sort(key=lambda r: r[0]); t = f.with_suffix(".tmp")
    with gzip.open(t, "wb", 2) as g: pickle.dump({"start": a, "end": z, "orders": O, "trades": E}, g)
    t.replace(f); return len(O)
def windows(coins):
    w, tot = time.time(), 0
    with ThreadPoolExecutor(32) as ex:
        for c in coins:
            for p in PLAN: s = ms(f"{p['day']} {p['start']}"); tot += grab(D / f"win_{c}_{p['day']}.pkl.gz", c, s - LEAD(c), s + LONG.get(c, 60) * 60000, ex)
            print(c, round(tot / 1e6, 2), "M events", round((time.time() - w) / 60, 1), "min", flush=True)
PIECES = lambda c: ((-100000, 66000), (270000, 301500)) if c in LONG else ((-120000, 311000),)
def around(coins):
    """the order events and trades around the moves drawn (moves.json), the first of each cell first, so that a part of them is a balanced part"""
    M = json.loads((HERE / "moves.json").read_text()); n, w, tot = {}, time.time(), 0
    for m in M: k = (m["coin"], m["day"][:4], m["X"], m["kind"]); m["rank"] = n[k] = n.get(k, -1) + 1
    M = sorted([m for m in M if m["coin"] in coins], key=lambda m: (m["rank"], coins.index(m["coin"])))
    with ThreadPoolExecutor(24) as ex, ThreadPoolExecutor(3) as three:
        def go(m): return sum(grab(D / f"mv_{m['coin']}_{m['X']}_{m['t']}_{i}.pkl.gz", m["coin"], m["t"] + a, m["t"] + z, ex) for i, (a, z) in enumerate(PIECES(m["coin"])))
        for i, k in enumerate(three.map(go, M), 1):
            tot += k
            if i % 24 == 0: print(i, "of", len(M), "moves", round(tot / 1e6, 2), "M events", round((time.time() - w) / 60, 1), "min", flush=True)
    print("around done", flush=True)
def bitfinex():
    for c in LONG:
        for p in PLAN:
            f = D / f"bf_{c}_{p['day']}.npy"
            if f.exists(): continue
            s = ms(f"{p['day']} {p['start']}"); r = json.loads(raw(f"https://api-pub.bitfinex.com/v2/trades/t{c}USD/hist?start={s - 60000}&end={s + LONG[c] * 60000}&limit=10000&sort=1")); np.save(f, np.array([[q[1], q[3]] for q in r], float).reshape(-1, 2)); time.sleep(4.2)
    print("bitfinex done", flush=True)
def load(f):
    """-> best prices (time, buy price, size, sell price, size), trades, events, ghosts, trades left out"""
    with gzip.open(f) as g: X = pickle.load(g)
    off = Q.market(X); B, gh = Q.book(X); return B, X, gh, off
def check(B, X, since):
    """trades from `since` on made at the best price rebuilt just before (replay.one's rule) -> made, checked"""
    n = good = 0; bt = B[:, 0]; at = {(t, s, round(p, 10)) for t, p, _, s, *_ in X["trades"]}
    for t, p, _, s, *_ in X["trades"]:
        i = np.searchsorted(bt, t) - 1
        if t < since or i < 0: continue
        v = B[i, 1] if s > 0 else B[i, 3]; n += 1; good += s * (v - p) >= -1e-9 * p and (abs(v - p) <= 1e-9 * p or (t, s, round(v, 10)) in at)
    return good, n
def one(a):
    c, day, s = a; f = D / f"win_{c}_{day}.pkl.gz"
    if not f.exists(): return None
    B, X, gh, off = load(f); np.savez_compressed(D / f"book_{c}_{day}.npz", B=B); g, n = check(B, X, s); m = (B[:, 1] + B[:, 3]) / 2; i = B[:, 0] >= s; return {"coin": c, "day": day, "events": len(X["orders"]), "trades": n, "at the best price": g, "ghosts": gh, "left out": off, "half spread bps, middle": round(float(np.median(1e4 * (B[i, 3] - B[i, 1]) / 2 / m[i])), 2)}
def proof():
    from multiprocessing import Pool
    with Pool(4) as p: R = pd.DataFrame([r for r in p.imap_unordered(one, [(c, q["day"], ms(f"{q['day']} {q['start']}")) for c in COINS for q in PLAN]) if r]).sort_values(["coin", "day"])
    R["share"] = R["at the best price"] / R.trades.clip(lower=1); R["ok"] = (R.share >= .95) | (R.trades < 20); R.to_csv(HERE / "proof.csv", index=False); print(R.groupby("coin").agg(windows=("day", "size"), ok=("ok", "sum"), events=("events", "sum"), trades=("trades", "sum"), good=("at the best price", "sum"), ghosts=("ghosts", "sum"), half=("half spread bps, middle", "median"))); print(R[~R.ok].to_string())
if __name__ == "__main__":
    k = sys.argv[1]
    if k == "binance":
        with ThreadPoolExecutor(5) as ex: list(ex.map(binance, [(c, p["day"]) for c in COINS for p in PLAN]))
        print("binance done")
    else: {"windows": lambda: windows(sys.argv[2:] or COINS), "bitfinex": bitfinex, "around": lambda: around(sys.argv[2:] or COINS), "proof": proof}[k]()
