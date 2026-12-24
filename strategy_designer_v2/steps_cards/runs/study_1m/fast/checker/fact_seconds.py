"""C17 (Kraken follows Binance within half a second; nothing to take) and C18 (waiting orders around Binance's price lose), made again from raw events on CRV and ETH with my own order book, and looked at for a hidden YES.
  CACHE=DIR VENV_PYTHON -W ignore fact_seconds.py CRV ETH   -> fact_seconds.json     (first: seconds_fetch.py)
BOOK: every order placed, changed, ended; one that was there before the window is put in from its start as its first event tells it was (a reconstruction of what stood, not a signal). Proven by the trades: share made at the best price standing just before.
CLOCK: the shift (-3 to 3 s, by 0.1) where 100 ms changes of the two middles are most alike, by window.
FOLLOW, wider than theirs: not after drawn moves but at EVERY second of the windows. Fair = Binance's middle x the middle of the last 300 s of the distance (30 s at least). When it stands X bps or more beyond the price to be paid 2 s later, take; out after 10, 60, 300 s at the other side; 5 bps a side; one at a time.
QUOTE: their rule (6 bps each side of the fair price known 1 s before, 1.5 bps of patience, one unit, out by waiting or at market after 60 s; 2 and 5 bps). Three ways of being filled: PROVEN (their a, b, c); FRONT = every trade at our price or beyond, as if we stood first in the queue: more than anyone can have; and FRONT with no fee at all.
WRITTEN BEFORE (24 December, 22:45 Paris): C17 HOLDS if the middle clock shift is 0 to 0.3 s and no X earns over 0 by 2 errors; C18 HOLDS if PROVEN is under 0 by 2 errors and FRONT is not above 0 by 2. A YES could have hidden if FRONT pays. One vote a day; agitated days weigh 0.2, calm 0.8.
Why this can't leak: the fair price looks back; prices paid are those standing after the delay; finished public data to 2026-08-31."""
import heapq, json, os, sys; from pathlib import Path
import numpy as np, pandas as pd
from multiprocessing import Pool
D = Path(os.environ["CACHE"]) / "fq"; TICK = {"CRV": 1e-4, "ETH": .1}
def book(x):
    """-> array of (t, best buy, its size, best sell, its size), and for each id the last time it took its place in the queue, by event order"""
    E = x["events"]; first = {}; put = []
    for e in E:
        if e[2] not in first:
            first[e[2]] = 1
            if e[1] in ("OrderUpdated", "OrderCancelled") and e[9] < x["a"] and e[7] == e[7] and e[8] > 0 and e[4] in ("Post", "Limit"): put.append((e[2], e[3], e[7], e[8]))
    live = {}; lev = {1: {}, -1: {}}; hp = {1: [], -1: []}
    def add(u, s, p, q, t=0):
        live[u] = (s, p, q, t); L = lev[s]
        if p not in L: heapq.heappush(hp[s], -s * p); L[p] = {}
        L[p][u] = q
    def rem(u):
        if u in live:
            s, p, *_ = live.pop(u); L = lev[s]; L[p].pop(u)
            if not L[p]: L.pop(p)
    def best(s):
        h = hp[s]
        while h and -s * h[0] not in lev[s]: heapq.heappop(h)
        return (-s * h[0], sum(lev[s][-s * h[0]].values())) if h else (np.nan, 0)
    for z in put: add(*z)
    O = []; last = None; n = len(E); crossed = 0
    for i, e in enumerate(E):
        t, k, u, s, ty, p, q = e[:7]
        if k == "OrderRejected": continue
        rem(u)
        if k != "OrderCancelled" and ty in ("Post", "Limit") and q > 1e-9 and p == p: add(u, s, p, q, t)
        if i + 1 < n and E[i + 1][0] == t: continue
        b, a = best(1), best(-1)
        while b[0] >= a[0]:     # an end we did not see: the side whose best price is older is dead
            crossed += 1; tb, ta = (max(live[k][3] for k in lev[s_][v_[0]]) for s_, v_ in ((1, b), (-1, a)))
            for k in list(lev[1][b[0]] if tb < ta else lev[-1][a[0]]): rem(k)
            b, a = best(1), best(-1)
        v = (*b, *a)
        if v != last and b[0] == b[0] and a[0] == a[0]: O.append((t, *v)); last = v
    return np.array(O, float), crossed / max(n, 1)
def mid_bn(b):
    o = np.empty(len(b)); hi = lo = b[0, 0]     # columns: price, size, time, seller took
    for i, (p, _, _, m) in enumerate(b):
        if m: lo = p; hi = max(hi, lo)
        else: hi = p; lo = min(lo, hi)
        o[i] = (hi + lo) / 2
    return b[:, 2], o
at = lambda t, g: np.searchsorted(t, g, side="right") - 1
def one(a):
    c, f = a; x = pd.read_pickle(f); B, cr = book(x); s0, z = x["start"], x["b"]; day = f.stem[len(c) + 1:]; tk = B[:, 0]; km = (B[:, 1] + B[:, 3]) / 2; tb, bm = mid_bn(x["binance"]); T = x["trades"]; o = {"day": day, "kind": x["kind"], "crossed": cr, "hours": (z - s0) / 3.6e6}
    ok = [abs((B[i, 3] if d > 0 else B[i, 1]) - p) < 1e-9 * p or d * (p - (B[i, 3] if d > 0 else B[i, 1])) > 0 for t, p, _, d, *_ in T if t >= s0 for i in [np.searchsorted(tk, t) - 1] if i >= 0]; o["trades"] = len(ok); o["good"] = int(sum(ok)); o["half spread"] = float(np.median(5e3 * (B[:, 3] - B[:, 1]) / km))
    g = np.arange(s0, z, 100); r = [np.nan_to_num(np.diff(np.log(v[np.maximum(at(t, g), 0)]))) for t, v in ((tb, bm), (tk, km))]; cl = [np.clip(v, -np.quantile(np.abs(v[v != 0]), .99), np.quantile(np.abs(v[v != 0]), .99)) if (v != 0).any() else v for v in r]; n = len(cl[0]); C = [float(np.corrcoef(cl[0][max(-k, 0):n - max(k, 0)], cl[1][max(k, 0):n - max(-k, 0)])[0, 1]) for k in range(-30, 31)]; o["lag"] = (int(np.nanargmax(C)) - 30) / 10; o["likeness"] = float(np.nanmax(C))
    sec = np.arange(tk[0], z + 1, 1000.); ds = pd.Series(np.log(km[at(tk, sec)]) - np.log(bm[np.maximum(at(tb, sec), 0)])).rolling(300, min_periods=30).median().to_numpy(); fair = lambda u: np.where(at(sec, u) >= 0, bm[np.maximum(at(tb, u), 0)] * np.exp(ds[np.maximum(at(sec, u), 0)]), np.nan)
    F = []; S = np.arange(s0, z - 12000, 1000.); fa = fair(S)
    for X in (0, 5, 10, 15, 20, 30):
        for h in (10, 60, 300):
            free = 0
            for u, v in zip(S, fa):
                if u < free or u + 2000 + h * 1000 > z: continue
                i = at(tk, u + 2000)
                for w in (1, -1):
                    pay = B[i, 3] if w > 0 else B[i, 1]
                    if v == v and 1e4 * w * np.log(v / pay) >= X: j = at(tk, u + 2000 + h * 1000); get = B[j, 1] if w > 0 else B[j, 3]; F.append((X, h, 1e4 * w * np.log(get / pay) - 10)); free = u + 2000 + h * 1000; break
    o["follow"] = F
    # quote
    G = np.arange(s0, z, 100.); w = fair(G - 1000); tick = TICK[c]; gi = at(tk, G); bid, ask = B[gi, 1], B[gi, 3]
    came = {}; A = []     # arrivals: time, order in the same instant, what, side of the resting order met, price, id
    for e in x["events"]:
        t, k, u, s, ty, p, q = e[:7]
        if t < s0 or p != p: continue
        if ty in ("Post", "Limit") and (k == "OrderPlaced" or (k == "OrderUpdated" and e[7] == e[7] and p != e[7])): A.append((t, 0, "place", s, p, u))
        if (k == "OrderRejected" and e[11] == "ioc_would_enter_book") or (ty == "Limit" and k in ("OrderPlaced", "OrderUpdated") and q > 1e-9 and (k == "OrderPlaced" or p != e[7])): A.append((t, 2, "reach", -s, p, u))
    A += [(t, 1, "trade", -d, p, m) for t, p, _, d, m, _ in T if t >= s0]; A.sort(key=lambda r: r[:2]); fz = np.arange(s0, z + 1, 1000.); ff = fair(fz)
    for way, wide in (("proven", 6), ("front", 6), ("proven", 3), ("front", 3), ("proven", 12), ("front", 12)):     # 3 and 12 bps added after the first reading: ETH has too few rounds at 6
        want = {1: np.floor(w * (1 - wide / 1e4) / tick + 1e-9) * tick, -1: np.ceil(w * (1 + wide / 1e4) / tick - 1e-9) * tick}; P = {1: None, -1: None}; since = {1: 0, -1: 0}; came = {}; inv = 0; R = []; j = 0
        for i, gt in enumerate(G):
            while j < len(A) and A[j][0] <= gt:
                t, _, k, s, p, u = A[j]; j += 1
                if k == "place": came[u] = (t, p); continue
                if P[s] is None: continue
                d = s * (P[s] - p); e = P[s] * 1e-9
                hit = d > e or (abs(d) <= e and (way == "front" or k == "reach" or (u in came and came[u][0] > since[s])))
                if hit:
                    if inv == 0: inv, pin, tin = s, P[s], t
                    else: R.append((tin, inv, 1e4 * inv * np.log(P[s] / pin), 4., pin)); inv = 0
                    P[s] = None
            if inv and (gt - tin >= 60000 or i == len(G) - 1): R.append((tin, inv, 1e4 * inv * np.log((bid[i] if inv > 0 else ask[i]) / pin), 7., pin)); inv = 0; P = {1: None, -1: None}
            for s in (1, -1):
                v = want[s][i]; y = v == v and inv != s and not (s > 0 and v >= ask[i] - 1e-12) and not (s < 0 and v <= bid[i] + 1e-12)
                if P[s] is not None and y and abs(v / P[s] - 1) <= 1.5e-4: continue
                P[s] = v if y else None; since[s] = gt
        o[way if wide == 6 else f"{way} {wide}"] = [(gr, fee, *[1e4 * s * np.log(ff[min(int((t + 1000 * h - s0) // 1000), len(ff) - 1)] / p) for h in (1, 10, 60)]) for t, s, gr, fee, p in R]
    return o
W = {"agitated": .2, "calm": .8}
def mean(V):
    """V: list of (kind, hours, values of a day) -> mean, error (a day one vote), a day"""
    H = {k: sum(h for q, h, _ in V if q == k) for k in W}; s = [(W[q] * 24 / H[q] * float(np.sum(v)), W[q] * 24 / H[q] * len(v)) for q, h, v in V]; n = sum(b for _, b in s)
    if not n or sum(len(v) for *_, v in V) < 5: return None
    m = sum(a for a, _ in s) / n; return [round(m, 1), round(sum((a - m * b) ** 2 for a, b in s) ** .5 / n, 1), round(n), sum(len(v) for *_, v in V)]
if __name__ == "__main__":
    f = Path(__file__).with_suffix(".json"); O = json.loads(f.read_text()) if f.exists() else {}
    for c in sys.argv[1:]:
        with Pool(4) as p: R = p.map(one, [(c, f_) for f_ in sorted(D.glob(f"{c}_*.pkl"))], chunksize=1)
        ok = [r for r in R if r["trades"] < 20 or r["good"] >= .95 * r["trades"]]; q = {"windows, kept": [len(R), len(ok)], "trades at the best price standing, of 100": round(100 * sum(r["good"] for r in R) / sum(r["trades"] for r in R), 1), "half spread, middle": round(float(np.median([r["half spread"] for r in ok])), 1), "clock shift, s: middle, smallest, largest": [float(v) for v in np.quantile([r["lag"] for r in ok], (.5, 0, 1))], "events left crossed, of 100": round(100 * float(np.mean([r["crossed"] for r in R])), 2)}
        q["follow: net bps, error, a day, cases"] = {f"{X} bps beyond, out after {h} s": mean([(r["kind"], r["hours"], [v for a, b, v in r["follow"] if (a, b) == (X, h)]) for r in ok]) for X in (0, 5, 10, 15, 20, 30) for h in (10, 60, 300)}
        for way in ("proven", "front", "proven 3", "front 3", "proven 12", "front 12"): g = lambda fn: mean([(r["kind"], r["hours"], [fn(v) for v in r[way]]) for r in ok]); q[f"quote, {way}: bps a round, error, a day, cases"] = {"net": g(lambda v: v[0] - v[1]), "no fee": g(lambda v: v[0]), "against the fair price after 1, 10, 60 s": [g(lambda v, i=i: v[i]) for i in (2, 3, 4)], "way out by waiting, of 100": round(100 * float(np.nan_to_num(np.mean([v[1] == 4 for r in ok for v in r[way]] or [0])))), "net by year": {y: mean([(r["kind"], r["hours"], [v[0] - v[1] for v in r[way]]) for r in ok if r["day"][:4] == y]) for y in ("2024", "2025", "2026")}}
        O[c] = q; print(c, json.dumps(q, indent=1)); f.write_text(json.dumps(O, indent=1) + "\n")
