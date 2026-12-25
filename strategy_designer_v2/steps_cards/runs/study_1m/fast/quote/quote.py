"""Dig 14, `quote`: someone who sees Binance quotes both sides on Kraken Futures and withdraws when Binance moves: is he paid for waiting?   VENV_PYTHON quote/quote.py test | read -> quote/quote.json, quote.md
Written before any quote was simulated (2026-12-24). A measure of the past: no rule, no order, no connection.
WINDOWS: follow/plan.json's 36 random ones a coin (BTC 6 minutes, ETH 10, the others 60), books proven (follow/proof.csv).
FAIR PRICE at time u: Binance's middle (follow/data.middle) x the usual distance of Kraken's middle to it: middle of the last 300 s before u, each second, 30 s at least.
THE QUOTE: every 0.1 s, a buying price H bps under and a selling price H bps over the fair price known r seconds EARLIER (r = 0.5, 1, 2: hearing of Binance, deciding, sending, withdrawing, all in), rounded away from it to Kraken's price step. An order stays while its price is within 1.5 bps of the wanted one (it keeps its place in the queue), else it is taken back and sent anew, last in the queue. POST-ONLY: a price that would meet the other side is not sent.
FILLED, proven (queue/replay.py's rules a, b, c): a trade at a price worse than ours; a trade at our price with an order that came there after us; an order of the other side that reaches us with a part nobody before us took. Dollars that could pass = what those trades and orders bring in the same millisecond.
IN HAND: one unit at most. Filled on one side, only the other side is quoted; filled there: done, 2 + 2 bps of fee. Not after 60 s: got rid of at market at the other side's best price shown, 2 + 5 bps. At the window's end too.
GAIN of a round: bps on the dollars of one leg, all fees paid; a dollar TRADED earns half of it.   AGAINST US: Kraken's middle 1, 10, 60 s, 10 minutes after each first fill, less its price, in our way (+ = for us), before fees.
  BY BINANCE (added after the first run, 2026-12-24 about 22:25 Paris; no rule or mark touched): the same against the fair price known at that moment, no delay, since Kraken's middle jumps on wide books.
GRID: H = 3, 6, 12; r = 0.5, 1, 2 -> 9 a coin; and BLIND, H = 6: the fair price is Kraken's own middle 1 second earlier (what seeing Binance is worth). THE LINE, fixed now: H = 6, r = 1.
MARK: a coin pays if THE LINE's gain a round is over 0 by 2 errors, in 2 of the 3 years at least, and still over 0 by 2 errors with Kraken's times 1 second earlier and 1 second later. Clocks as in follow/CLOCKS.md.
AVERAGE: a round counts once in its kind of day; calm days 0.8, agitated 0.2, x rounds an hour. ERROR: the rounds of a day are one reading.
MONEY: rounds a day x gain x dollars (the smaller of the account and what could pass, at the first fill), for 540, 10,000, 100,000 USD. MESSAGES: sent or taken back, a second, beside Kraken's limit (500 points in 10 s, 10 an order: 5 a second; batches of n cost 9 + n).
NOT SEEN: our own effect on others; others who would step in front; funding.
Why this can't leak: the fair price uses what was stamped r seconds before; the distance looks back; fills come from events after the order."""
import json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "follow")); import data as D
TICK = {"BTC": 1, "ETH": .1, "GRT": 1e-5, "CRV": 1e-4, "LDO": 1e-4, "INJ": 1e-3, "ATOM": 1e-3}
def arrivals(X):
    """replay.arrivals with the quantity: (time, kind, side of the resting order it meets, price, order, quantity)"""
    A = [(t, 0, s, p, u, q) for t, p, q, s, u, _ in X["trades"]]; done = {}
    for t, p, q, s, u, v in X["trades"]: done[v] = done.get(v, 0) + q
    for t, _, k, u, s, ty, p, q, op, oq, _, why, err in X["orders"]:
        if p is None: continue
        left = (q or 0) - done.get(u, 0); rest = q and left > q * 1e-9
        if ty not in ("Post", "Limit"):
            if (k == "OrderPlaced" and rest) or (k == "OrderRejected" and err == "ioc_would_enter_book"): A.append((t, 1, -s, p, u, max(left, 0)))
        elif k == "OrderPlaced" or (k == "OrderUpdated" and op is not None and p != op):
            A.append((t, 3, s, p, u, 0))
            if ty != "Post" and rest: A.append((t, 1, -s, p, u, left))
    A.sort(key=lambda r: (r[0], r[1] != 3)); ids = {}; return np.array([(t, k, s, p, ids.setdefault(u, len(ids)), q) for t, k, s, p, u, q in A], float), len(ids)
@njit(cache=True)
def sim(A, n, G, buy, sell, bid, ask, hold, keep):
    """A: arrivals; G: the grid, ms; buy, sell: wanted prices at each step (nan = none); bid, ask: best shown -> rounds (t in, side, price in, t out, price out, 1 waited / 0 market, dollars at the first fill), messages"""
    R, msg, j = [], 0, 0; on = np.zeros(2); P = np.zeros(2); mark = np.zeros((2, n), np.int64); ep = np.zeros(2, np.int64); inv = 0; pin = tin = usd = 0.
    for i in range(len(G)):
        g = G[i]
        while j < len(A) and A[j, 0] <= g:      # what arrived since the last step meets the orders that stood
            t, k, s, p, u, q = A[j]; h = 0 if s > 0 else 1; j += 1
            if not on[h]: continue
            e = P[h] * 1e-12; d = s * (P[h] - p); hit = False
            if k == 3:
                mark[h, int(u)] = ep[h] if abs(d) <= e else 0
            elif k == 0: hit = d > e or (abs(d) <= e and mark[h, int(u)] == ep[h])
            elif k == 1: hit = d >= -e
            if hit:
                w = q * P[h]; m = j
                while m < len(A) and A[m, 0] == t:
                    if A[m, 1] == 0 and A[m, 2] == s and s * (P[h] - A[m, 3]) >= -e: w += A[m, 5] * P[h]
                    m += 1
                on[h] = 0
                if inv == 0: inv = 1 if s > 0 else -1; pin, tin, usd = P[h], t, w; on[1 - h] = on[1 - h]
                else: R.append((tin, float(inv), pin, t, P[h], 1., usd)); inv = 0
        if inv != 0 and (g - tin >= hold or i == len(G) - 1):
            x = bid[i] if inv > 0 else ask[i]
            if x == x: R.append((tin, float(inv), pin, g, x, 0., usd)); inv = 0; on[:] = 0; msg += 2
        for h in range(2):
            w = buy[i] if h == 0 else sell[i]; want = w == w and not (inv > 0 and h == 0) and not (inv < 0 and h == 1) and not (h == 0 and w >= ask[i]) and not (h == 1 and w <= bid[i])
            if on[h] and want and abs(w / P[h] - 1) <= keep: continue
            if on[h]: on[h] = 0; msg += 1
            if want: on[h] = 1; P[h] = w; ep[h] += 1; msg += 1
    return R, msg
def at(t, x): return np.searchsorted(t, x, side="right") - 1
def fair(tk, mk, tb, pb, G):
    """distance of Kraken's middle to Binance's: middle of the last 300 s, each second -> fair price at each time of G (nan while under 30 s)"""
    s = np.arange(tk[0], G[-1] + 1, 1000.); r = pd.Series(np.log(mk[at(tk, s)]) - np.log(pb[np.maximum(at(tb, s), 0)])).rolling(300, min_periods=30).median().to_numpy(); i = at(s, G); return np.where(i >= 0, np.exp(np.log(pb[np.maximum(at(tb, G), 0)]) + r[np.maximum(i, 0)]), np.nan)
def one(a):
    c, q = a; f = D.D / f"win_{c}_{q['day']}.pkl.gz"
    if not f.exists(): return []
    B, X, *_ = D.load(f); A, n = arrivals(X); a0 = D.ms(f"{q['day']} {q['start']}"); z = a0 + D.LONG.get(c, 60) * 60000; b = D.trades(c, q["day"]); i0, i1 = np.searchsorted(b[:, 0], [a0 - 900000, z + 5000]); tb, pb = D.middle(b[i0:i1]); mk = (B[:, 1] + B[:, 3]) / 2; o = []; tick = TICK[c]
    for x in (0, -1, 1):
        k = B[:, 0] + 1000 * x; Ax = A.copy(); Ax[:, 0] += 1000 * x; G = np.arange(a0, z, 100.); Ax = Ax[Ax[:, 0] > a0]; g = at(k, G); bid, ask = (np.where(g >= 0, B[np.maximum(g, 0), j], np.nan) for j in (1, 3))
        FG = np.arange(a0, z + 1, 100.); fp = fair(k, mk, tb, pb, FG)
        for H, r in [(H, r) for H in (3, 6, 12) for r in (.5, 1, 2)] + [(6, "blind")]:
            if r == "blind": u = at(k, G - 1000); w = np.where(u >= 0, mk[np.maximum(u, 0)], np.nan)
            else: w = fair(k, mk, tb, pb, G - 1000 * r)
            R, msg = sim(Ax, n, G, np.floor(w * (1 - H / 1e4) / tick + 1e-9) * tick, np.ceil(w * (1 + H / 1e4) / tick - 1e-9) * tick, bid, ask, 60000., 1.5e-4); e = {"coin": c, "day": q["day"], "kind": q["kind"], "H": H, "r": str(r), "x": x, "hours": (z - a0) / 3.6e6}; o.append(e | {"msg": msg, "t": np.nan})
            for tin, s, pin, tout, pout, wait, usd in R: o.append(e | {"t": tin, "side": s, "gain": 1e4 * s * np.log(pout / pin) - (4 if wait else 7), "waited": wait, "usd": usd, "held": (tout - tin) / 1000} | {f"after {v}": 1e4 * s * np.log(mk[at(k, tin + 1000 * v)] / pin) if tin + 1000 * v <= k[-1] else np.nan for v in (1, 10, 60, 600)} | {f"fair {v}": 1e4 * s * np.log(fp[min(at(FG, tin + 1000 * v), len(fp) - 1)] / pin) if tin + 1000 * v <= FG[-1] else np.nan for v in (0, 1, 10, 60, 600)})
    return o
W = {"agitated": .2, "calm": .8}
def stat(q, h, col="gain"):
    """q rounds, h hours by (day, kind) -> mean a round, error, rounds a day"""
    if len(q) < 5: return None
    hk = h.groupby("kind").hours.sum(); S = []; per = 0
    for k, w in W.items():
        if k in hk and hk[k]: g = w * 24 / hk[k]; v = q[(q.kind == k) & q[col].notna()]; per += g * len(v); S.append(v.groupby("day")[col].agg(["sum", "size"]) * g)
    S = pd.concat(S); m = S["sum"].sum() / S["size"].sum(); return [round(float(m), 1), round(float(((S["sum"] - m * S["size"]) ** 2).sum() ** .5 / S["size"].sum()), 1), round(per)]
def read():
    with Pool(4) as p: R = pd.DataFrame([r for v in p.imap_unordered(one, [(c, q) for c in D.COINS for q in D.PLAN], chunksize=2) for r in v])
    ok = pd.read_csv(D.HERE / "proof.csv").set_index(["coin", "day"]).ok; R = R[[bool(ok.get((c, d), False)) for c, d in zip(R.coin, R.day)]]; R["year"] = R.day.str[:4]; Z, R = R[R.t.isna()], R[R.t.notna()]; R.round(3).to_csv(D.D / "quote_rounds.csv.gz", index=False); O, L, M = {"marks": {}, "cells": {}}, [], []; f = lambda v: f"{v[0]:+.1f} ({v[1]:.1f})" if v and v[0] == v[0] else ""; tb = lambda b: "| " + " | ".join(b.columns) + " |\n|" + "---|" * b.shape[1] + "\n" + "\n".join("| " + " | ".join("" if v != v else str(v) for v in r) + " |" for r in b.itertuples(index=False)) + "\n"
    for c, zc in Z.groupby("coin"):
        rc = R[R.coin == c]; cell = lambda H, r, x, y=None: (lambda q, h: (q, h))(rc[(rc.H == H) & (rc.r == r) & (rc.x == x) & ((rc.year == y) if y else True)], zc[(zc.H == H) & (zc.r == r) & (zc.x == x) & ((zc.year == y) if y else True)]); q, h = cell(6, "1", 0); v = stat(q, h); Y = {y: stat(*cell(6, "1", 0, y)) for y in ("2024", "2025", "2026")}; e, l = stat(*cell(6, "1", -1)), stat(*cell(6, "1", 1)); hit = lambda v: bool(v and v[0] > 2 * v[1]); O["marks"][c] = hit(v) and hit(e) and hit(l) and sum(bool(u and u[0] > 0) for u in Y.values()) >= 2; usd = []
        for acc in (540, 10000, 100000): u = q.assign(m=q.gain / 1e4 * np.minimum(q.usd, acc)); w = stat(u, h, "m") if len(q) >= 5 else None; hk = h.groupby("kind").hours.sum(); usd.append(round(float(sum(W[k] * 24 / hk[k] * u[u.kind == k].m.sum() for k in W if k in hk)), 2))
        L.append({"coin": c, "windows": h.day.nunique(), "THE LINE, bps a round (error)": f(v), "rounds a day": v[2] if v else "", "waited out, of 100": round(100 * q.waited.mean()) if len(q) else "", "Kraken 1 s earlier": f(e), "1 s later": f(l), **{y: f(u) for y, u in Y.items()}, "blind": f(stat(*cell(6, "blind", 0))), **{f"after {n} s": f(stat(q, h, f"after {n}")) for n in (1, 10, 60, 600)}, **{f"by Binance, {n} s": f(stat(q, h, f"fair {n}")) for n in (0, 1, 10, 60, 600)}, "USD that could pass, middle": round(q.usd.median()) if len(q) else "", "USD a day for 540; 10,000; 100,000": "; ".join(map(str, usd)), "messages a second": round(float(h.msg.sum() / h.hours.sum() / 3600), 2)}); M.append({"coin": c, **{f"H {H}, {r} s": (lambda s: f"{f(s)} x {s[2]}" if s else "")(stat(*cell(H, r, 0))) for H in (3, 6, 12) for r in ("0.5", "1", "2")}}); O["cells"][c] = {f"{H}|{r}|{x}": stat(*cell(H, r, x)) for H, r in [(H, r) for H in (3, 6, 12) for r in ("0.5", "1", "2")] + [(6, "blind")] for x in (0, -1, 1)}
    T = "Past public data. Rounds: bps on one leg's dollars, all fees paid; a dollar traded earns half.\n\n**THE LINE: 6 bps each side of Binance's price, known 1 second late**\n\n" + tb(pd.DataFrame(L)) + "\n**All nine: bps a round (error) x rounds a day**\n\n" + tb(pd.DataFrame(M)) + f"\nMARKS: {O['marks']}\n"; O["line"] = L; (HERE / "quote.json").write_text(json.dumps(O, indent=0, default=float) + "\n"); (HERE / "quote.md").write_text(T); print(T)
def test():
    """made-up events, answers known"""
    nan = np.nan; G = np.arange(100., 2000., 100.); n = len(G); b, a = np.full(n, 99.), np.full(n, 101.); go = lambda A, buy, sell, hold=60000.: sim(np.array(A, float).reshape(-1, 6), 10, G, np.full(n, buy), np.full(n, sell), b, a, hold, 1.5e-4)[0]
    r = go([(550, 0, 1, 98.9, 1, 5)], 99., nan); assert r[0][2] == 99 and r[0][0] == 550 and r[0][5] == 0, r      # a trade worse than ours fills; no way out: market at the end
    assert go([(550, 0, 1, 99., 1, 5)], 99., nan) == []                                                           # a trade at our price with one there before us does not
    assert len(go([(300, 3, 1, 99., 1, 0), (550, 0, 1, 99., 1, 5)], 99., nan)) == 1                               # with one who came after us it does
    r = go([(550, 0, 1, 98.9, 1, 5), (700, 0, -1, 101.1, 2, 5)], 99., 101.); assert r[0][5] == 1 and r[0][4] == 101, r      # both sides: a round waited out
    assert go([(550, 1, 1, 98., 1, 3)], 99., nan)[0][6] == 3 * 99 and go([(550, 0, 1, 98.9, 1, 5)], 101., nan) == []        # dollars; a price that meets the other side is not sent
    r = go([(550, 0, 1, 98.9, 1, 5)], 99., nan, 500.); assert r[0][3] == 1100 and r[0][4] == 99, r; print("6 tests pass")
if __name__ == "__main__": {"test": test, "read": read}[sys.argv[1]]()
