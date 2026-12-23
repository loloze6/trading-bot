"""Exits followed minute by minute, on Binance spot's one-minute candles (minutes.py), 2017-08 to 2021-12-31.
  VENV_PYTHON sim.py test       the simulator must give nothing on random entries where prices have no memory, and agree with fast.py where there is no exit rule
  import sim;  ev = sim.trades(T, p, coin, rule)       T: minutes (from minutes.START) at which a position is decided; p: the position wanted; rule: a dict, see RULE
               d, tr = sim.account(ev, coin, late)     d: day x (gross, traded, position x day); tr: one line a trade
An order decided at a bar's close is filled at the next minute's open. What each rule does, distances in ATR = the coin's average true range of its last 20 finished days, fixed at the entry:
  stop X      out if the price goes X ATR against the entry          trail X     out if it comes back X ATR from the best price since the entry
  even_atr X  once X ATR ahead, out if back at the entry price       even_pct X  the same, X a share of the price
  target X    out X ATR ahead (the price must trade beyond it)       cut X       out X hours after the entry if it is then losing
  hold X      stays X hours after the strategy's own exit            run X       if winning at the strategy's own exit, stays with a trail of X ATR instead
A trade stopped stays out until the strategy's own position ends or changes side; only then can it enter again.
FILLS: a stop touched in a minute fills at the worst of its level, that minute's open and the next minute's open. In one minute the stop comes before the target, and a new best price moves a
trail from the next minute on. Every fill, the target's too, pays 9.5 bps (fast.COST); funding as in fast.py. `late` = every fill, stops included, happens that many minutes later.
Why this can't leak: at a minute only the levels set in earlier minutes act; the ATR uses days finished before the entry; `test` proves random entries earn nothing on prices without memory."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numba as nb, numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]
import minutes as mi
KEYS = ["stop", "trail", "even_atr", "even_pct", "target", "cut", "hold", "run"]; DAYS = mi.N // 1440; DAY = pd.date_range(mi.START, periods=DAYS); _c = {}
RULE = lambda r: np.array([float((r or {}).get(k, 0)) for k in KEYS])
def atr(A):
    """by day d: the average true range of the 20 days finished before d, as a share of the close; NaN before 20 days"""
    o, h, l, c = A[::1440, 0], np.fmax.reduceat(A[:, 1], np.arange(0, len(A), 1440)), np.fmin.reduceat(A[:, 2], np.arange(0, len(A), 1440)), A[1439::1440, 3]
    p = pd.Series(c).shift(1); tr = (np.maximum(h, p.fillna(pd.Series(o))) - np.minimum(l, p.fillna(pd.Series(o)))) / p.fillna(pd.Series(o)); return tr.rolling(20, min_periods=20).mean().shift(1).to_numpy()
def coin(c):
    if c not in _c:
        A = mi.load(c)
        if A is None: _c[c] = None
        else: A = np.array(A); _c[c] = (A[:, 0].copy(), A[:, 1].copy(), A[:, 2].copy(), atr(A))
    return _c[c]
@nb.njit(cache=True)
def _trades(T, P, O, H, L, V, r):
    stop, trail, evA, evP, target, cut, hold, run = r; n = len(O); M, F, Q = [0], [0.0], [0.0]; M.pop(); F.pop(); Q.pop()
    cur = 0.0; sig = 0; out = False; runner = False; E = A = best = 0.0; t0 = 0; end = n + 1; any_ = (r > 0).any()
    for i in range(len(T)):
        m = T[i]
        if m >= n - 1: break
        x = O[m]; p = P[i]; s = int(np.sign(p))
        if np.isnan(x) or np.isnan(V[m // 1440]): p = 0.0; s = 0
        if s != sig:
            if s == 0:
                keep = False
                if cur != 0 and not runner:
                    up = sig * (x / E - 1) > 0
                    if run > 0 and up and sig * (x - (best - sig * run * A)) > 0: keep = True; runner = True
                    elif hold > 0: keep = True; runner = True; end = m + int(hold * 60)
                if cur != 0 and not keep: M.append(m); F.append(x); Q.append(0.0); cur = 0.0; runner = False
            else:
                M.append(m); F.append(x); Q.append(p); cur = p; out = False; runner = False; end = n + 1; E = x; A = V[m // 1440] * x; best = x; t0 = m
            sig = s
        elif s != 0 and not out and p != cur: M.append(m); F.append(x); Q.append(p); cur = p
        z = T[i + 1] if i + 1 < len(T) else n - 1
        z = min(z, n - 1)
        if cur == 0 or not any_: continue
        g = 1 if cur > 0 else -1
        for j in range(m, z):
            if j == end or (cut > 0 and not runner and j == t0 + int(cut * 60) and g * (O[j] - E) < 0): M.append(j); F.append(O[j]); Q.append(0.0); cur = 0.0
            else:
                lev = -np.inf                                        # in units of side x price: the highest protection level
                if stop > 0: lev = max(lev, g * E - stop * A)
                if trail > 0: lev = max(lev, g * best - trail * A)
                if evA > 0 and g * (best - E) >= evA * A: lev = max(lev, g * E)
                if evP > 0 and g * (best - E) >= evP * E: lev = max(lev, g * E)
                if runner and run > 0: lev = max(lev, g * best - run * A)
                w = L[j] if g > 0 else H[j]
                if g * w <= lev: f = min(lev, g * O[j], g * O[j + 1]); M.append(j); F.append(g * f); Q.append(0.0); cur = 0.0
                elif target > 0 and g * (H[j] if g > 0 else L[j]) > g * E + target * A: M.append(j); F.append(E + g * target * A); Q.append(0.0); cur = 0.0
            if cur == 0: out = not runner; runner = False; end = n + 1; break
            b = H[j] if g > 0 else L[j]
            if g * b > g * best: best = b
    if cur != 0: M.append(n - 1); F.append(O[n - 1]); Q.append(0.0)
    return np.array(M, dtype=np.int64), np.array(F), np.array(Q)
def trades(T, p, c, rule=None): O, H, L, V = c if isinstance(c, tuple) else coin(c); return _trades(np.asarray(T, dtype=np.int64), np.asarray(p, dtype=float), O, H, L, V, RULE(rule))
@nb.njit(cache=True)
def _account(M, F, Q, O, late, days, cost):
    n = len(O); d = np.zeros((days, 3)); R = [(0.0, 0.0, 0.0, 0, 0)]; R.pop(); cur = 0.0; x = 0.0; at = 0; g = c = sz = 0.0; t0 = 0
    for i in range(len(M) + 1):
        if i < len(M):
            m = min(M[i] + late, n - 1); f = F[i] if late == 0 else O[m]; q = Q[i]
        else: m = n - 1; f = O[m]; q = 0.0
        if cur != 0:
            while at // 1440 < m // 1440:
                k = (at // 1440 + 1) * 1440; y = O[k]; v = cur * (y / x - 1); d[at // 1440, 0] += v; d[at // 1440, 2] += cur * (k - at) / 1440; g += v; x = y; at = k
            v = cur * (f / x - 1); d[at // 1440, 0] += v; d[at // 1440, 2] += cur * (m - at) / 1440; g += v
        u = abs(q - cur); d[m // 1440, 1] += u
        if cur != 0 and (q == 0 or q * cur < 0): c += abs(cur) * cost; R.append((g, g - c, sz, t0, m)); g = c = sz = 0.0
        if q != 0 and (cur == 0 or q * cur < 0): c = abs(q) * cost; t0 = m; sz = q
        elif q != 0: c += u * cost
        if abs(q) > abs(sz) and q != 0: sz = q
        cur = q; x = f; at = m
    return d, R
def account(ev, c, late=0):
    import fast
    O = (c if isinstance(c, tuple) else coin(c))[0]; d, R = _account(*ev, O, late, DAYS, fast.COST); return d, np.array(R, dtype=float).reshape(-1, 5)     # a trade: gross, after costs, largest size (signed), first and last minute
def funds(coins):
    import fast
    return fast.cs.funding(DAY, list(coins)).to_numpy()
def paid(x, f): return np.where(np.isnan(f), np.maximum(x, 0) * .000237, x * np.nan_to_num(f))     # x: position x day. No rate on file: a long pays the usual one, a short receives nothing (as fast.py since 2026-12-24)
@nb.njit(cache=True)
def _forget(O, H, L, C, seed):
    """the same minutes, each turned up or down by a coin's toss: same sizes, same calm and agitated hours, no memory and no drift. Give it NaN before the coin's first possible
    trade: a listing's first minutes can more than double, and turned down they would make a price below 0 (seen on CRV and GRT)"""
    np.random.seed(seed); n = len(O); o, h, l = O.copy(), H.copy(), L.copy(); p = np.nan; q = np.nan
    for i in range(n):
        if np.isnan(O[i]): continue
        if np.isnan(p): p = q = O[i]
        s = 1.0 if np.random.random() < .5 else -1.0; a, b, c, e = s * (O[i] / p - 1), s * (H[i] / p - 1), s * (L[i] / p - 1), s * (C[i] / p - 1)
        o[i], h[i], l[i] = q * (1 + a), q * (1 + max(b, c)), q * (1 + min(b, c)); p = C[i]; q = q * (1 + e)
    return o, h, l
TESTED = {"no rule": {}, "stop 1": {"stop": 1}, "stop 0.3": {"stop": .3}, "trail 2": {"trail": 2}, "trail 0.5": {"trail": .5}, "even after 1 ATR": {"even_atr": 1}, "even after 1 %": {"even_pct": .01}, "target 2": {"target": 2}, "target 0.3": {"target": .3}, "cut 24 h": {"cut": 24}, "hold 24 h more": {"hold": 24}, "winners run, trail 2": {"run": 2}, "stop 1, winners run": {"stop": 1, "run": 2}}
def random_entries(c, C, rules, n=4000, seed=0):
    g = np.random.default_rng(seed); O, V = C[0], C[3]; ok = np.flatnonzero(~np.isnan(V)); m = np.sort(g.integers(ok[0] * 1440, mi.N - 40 * 1440, n)); s = g.choice([-1., 1.], n); d = g.choice([24, 48, 120], n) * 60; out = {}
    for k, r in rules.items():
        v = []
        for i in range(n): ev = trades([m[i], m[i] + d[i]], [s[i], 0], C, r); v.append(ev[2][0] * (ev[1][1] / ev[1][0] - 1))
        out[k] = np.array(v)
    return m, s, out
def pooled(X):
    """gain in bps before costs, and its t, entries grouped by week (all coins)"""
    w = np.concatenate([x[0] // 10080 for x in X]); r = {}
    for k in X[0][2]: v = np.concatenate([x[2][k] for x in X]); s = pd.Series(v - v.mean()).groupby(w).sum(); r[k] = [round(1e4 * float(v.mean()), 1), round(float(v.mean() * len(v) / (s ** 2).sum() ** .5), 1)]
    return r
def one(a):
    c, seed = a; C = coin(c)
    if C is None: return None
    A = np.array(mi.load(c)); A[:np.flatnonzero(~np.isnan(C[3]))[0] * 1440] = np.nan; o, h, l = _forget(A[:, 0], A[:, 1], A[:, 2], A[:, 3], 1000 + seed); assert np.nanmin(o) > 0 and np.nanmin(l) > 0
    return random_entries(c, C, TESTED, seed=seed), random_entries(c, (o, h, l, C[3]), TESTED, seed=seed)
if __name__ == "__main__" and sys.argv[1] == "test":
    from concurrent.futures import ProcessPoolExecutor
    import fast
    C = (np.full(5000, 100.), np.full(5000, 100.), np.full(5000, 100.), np.full(4, .1))          # by hand: a flat price at 100, ATR 10
    def put(j, o=None, h=None, l=None):
        for a, v in zip(C[:3], (o, h, l)):
            if v is not None: a[j] = v
    put(20, l=85); put(21, o=88); ev = trades([10, 100], [1, 0], C, {"stop": 1}); assert list(ev[0]) == [10, 20] and ev[1][1] == 88, ev                 # worse of the level (90) and the next open (88)
    put(20, h=125); ev = trades([10, 100], [1, 0], C, {"stop": 1, "target": 2}); assert ev[1][1] == 88, ev                                                # stop and target in one minute: the stop
    ev = trades([10, 100], [1, 0], C, {"target": 2}); assert ev[1][1] == 120, ev; ev = trades([10, 100], [-1, 0], C, {"stop": 1}); assert ev[1][1] == 110, ev
    ev = trades([10, 15, 50, 60, 100], [1, .5, 0, 1, 0], C, {"stop": 1}); assert list(ev[0]) == [10, 15, 20, 60, 100] and list(ev[2]) == [1, .5, 0, 1, 0], ev   # out until the strategy's own exit
    d, tr = account(trades([10, 100], [1, 0], C, {"stop": 1}), C); assert abs(d[0, 0] + .12) < 1e-12 and abs(tr[0, 1] + .12 + 2 * fast.COST) < 1e-12 and d[0, 1] == 2, (d[0], tr)
    print("by hand: ok")
    with ProcessPoolExecutor(4) as ex: X = [x for x in ex.map(one, [(c, i) for i, c in enumerate(fast.COINS)]) if x]
    real, none = pooled([x[0] for x in X]), pooled([x[1] for x in X]); print("random entries, half long half short: gain before costs in bps [mean, t]"); print(pd.DataFrame({"no memory": none, "real prices": real}).to_string())
    (HERE / "random_entries.json").write_text(json.dumps({"no memory": none, "real prices": real}, indent=1) + "\n"); assert all(v[1] < 2.9 for v in none.values()), "an exit earns on prices without memory: the simulator is wrong"
