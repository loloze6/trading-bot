"""Two measures on direction 5's candidate (`k4 half`), asked by the study session: does another simulator give its figures, and what does a day cost when every coin falls together? To 2021-12-31.
  VENV_PYTHON check_waiting.py test | run      -> check_waiting.json
THE RULE, rebuilt here from its description only (nothing imported from limits/; my own copy of Binance's minutes): at every closed hour, close c, usual move s = standard deviation of the hourly log
moves of the last 720 hours (600 at least): a purchase waits 60 minutes at c (1 - 4 s), a quarter of the coin's money; out at a limit at c (1 - 2 s), else at market once 240 minutes have passed.
A limit is filled when the price goes a tick beyond (or 20 bps beyond, way in and way out), never in the entry's own minute for the way out; if the first live minute opens beyond, it is a market
order at that open. Limit 2 bps, market 9.5 bps, funding by the minute. Each coin after its first 90 days, equal money over the coins listed that day; one quantity bought once. Tick = the greatest
common step of a month's prices.
WRITTEN BEFORE THE RESULT (2026-12-24; the commit says when):
1. SAME FIGURES? Published: t 6.69 (a tick) and 4.63 (20 bps); Sharpe 3.29 and 2.28; 2.6 fills a day; 76 of 100 right; +92 bps a fill; most money at work 0.67; worst hour -11.5 / -11.8 %.
   They AGREE if both t are within 0.3, the gain a fill within 5 bps, and the daily series correlate at 0.98 or more. Otherwise the first days that differ are listed and explained.
2. TOGETHER: of 100 fills, how many have 0, 1 to 4, 5 to 9, 10 or more OTHER coins filled within the 60 minutes around them, and what each group gains.
3. THE CAP, a table, NO CHOICE MADE: sizes 1, 5 and 10; the total money at work (at entry prices) limited to 25, 50, 100 % of the account, or not. Two ways: `exact` = fills of a minute share what is left
   under the cap (as if the exchange refused the rest); `a minute late` = the waiting orders are cancelled in the minute after the cap is reached, so all of one minute's fills go through.
   Shown: worst hour and day (any 60 and 1,440 minutes), worst fall valued each minute, gain a year, Sharpe of the days, share of the orders' money kept, most money at work. Funding left out of this table.
   Expected: the cap takes most of the loss away and much of the gain; `a minute late` overshoots most at size 10.
Limits said in advance: our 20 coins only (25 most traded at the time: not rebuilt here); no liquidation is modelled: at size 5 and 10 an exchange may close the account before the worst minute.
Why this can't leak: levels use closed hours; the walk only goes forward; the caps use the money at work before the minute."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numba as nb, numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]
import minutes as mi, sim
LIM, MKT = 2e-4, 9.5e-4
def ticks(A):
    """by minute: the greatest common step of the month's prices (in 1e-8)"""
    out = np.zeros(len(A)); m = sim.DAY.to_period("M")
    for q in m.unique():
        d = np.flatnonzero(m == q); a, z = d[0] * 1440, (d[-1] + 1) * 1440; x = A[a:z]; x = x[~np.isnan(x[:, 0])]
        if len(x): out[a:z] = np.gcd.reduce(np.rint(np.unique(x) * 1e8).astype(np.int64)) / 1e8
    return out
@nb.njit(cache=True)
def follow(O, H, L, real, tick, I, lim, tgt, due, beyond, late):
    """for each order: minute in, price in, market in?, minute out, price out, market out?"""
    n = len(O); R = np.full((len(I), 6), np.nan)
    for q in range(len(I)):
        a = I[q] + 1 + late; z = I[q] + 60 + late; e = -1; P = lim[q]; T = tgt[q]
        while a <= z and a < n and not real[a]: a += 1
        if a > z or a >= n: continue
        eps = tick[a] * 1e-6
        if O[a] <= P - tick[a] + eps: e, p, k = a, O[a], 1.0
        else:
            for j in range(a, min(z, n - 1) + 1):
                if real[j] and L[j] <= P - tick[j] - P * beyond + eps: e, p, k = j, P, 0.0; break
        if e < 0: continue
        x = -1; end = due[q] + late
        for j in range(e + 1, min(end, n - 1) + 1):
            if not real[j]: continue
            if j == e + 1 and O[j] >= T + tick[j] - eps: x, f, w = j, O[j], 1.0; break
            if H[j] >= T + tick[j] + T * beyond - eps: x, f, w = j, T, 0.0; break
        if x < 0:
            x = end + 1
            while x < n and not real[x]: x += 1
            if x >= n: x = n - 1
            f = O[x]; w = 1.0
        R[q, 0] = e; R[q, 1] = p; R[q, 2] = k; R[q, 3] = x; R[q, 4] = f; R[q, 5] = w
    return R
def one(c):
    A = mi.load(c)
    if A is None: return None
    A = np.array(A); O, H, L, C = A.T; n = len(O); first = int(np.flatnonzero(~np.isnan(O))[0]); pc = np.r_[np.nan, C[:-1]]; real = ~np.isnan(O) & ~((O == pc) & (H == pc) & (L == pc) & (C == pc)); tick = ticks(A); born = first // 1440 * 1440 + 90 * 1440 + (first % 1440)
    I = np.arange(59, n, 60); c1 = C[I]; s = pd.Series(np.log(c1)).diff().rolling(720, min_periods=600).std().to_numpy(); ok = (I >= born) & np.isfinite(s); I, c1, s = I[ok], c1[ok], s[ok]; F = sim.funds([c])[:, 0]; out = {}
    for b in (0.0, 20e-4):
        for late in (0, 60):
            R = follow(O, H, L, real, tick, I, c1 * (1 - 4 * s), c1 * (1 - 2 * s), I + 240, b, late); R = R[~np.isnan(R[:, 0])]; D = np.zeros(sim.DAYS); V = []
            for e, p, k, x, f, w in R:
                e, x = int(e), int(x); D[e // 1440] -= .25 * (MKT if k else LIM); D[x // 1440] -= .25 * (MKT if w else LIM) * f / p; at, y = e, p
                for d in range(e // 1440, x // 1440 + 1): u = min(x, (d + 1) * 1440); v = f if u == x else C[u - 1]; D[d] += .25 * (v - y) / p - .25 * sim.paid(np.array([(u - at) / 1440]), F[d:d + 1])[0]; at, y = u, v
            out[b, late] = (R, D)
    return c, born, out
def path(c, R):
    """each fill's gain minute by minute, after costs, for 1 of money"""
    C = np.array(mi.load(c)[:, 3]); P = []
    for e, p, k, x, f, w in R: e, x = int(e), int(x); v = np.diff(np.r_[p, C[e:x], f]) / p; v[0] -= MKT if k else LIM; v[-1] -= (MKT if w else LIM) * f / p; P.append(v)
    return P
def capped(T, P, size, cap, way):
    """T: fills in time order (in, out, money at size 1); -> the account's gain by minute, money at work by minute, share of the money kept"""
    g = np.zeros(mi.N); h = np.zeros(mi.N + 1); asked = kept = 0.0; e = T[:, 0].astype(int); x = T[:, 1].astype(int); m = T[:, 2] * size; i = 0; opened = []
    while i < len(T):
        j = i
        while j < len(T) and e[j] == e[i]: j += 1
        opened = [(b, q) for b, q in opened if b >= e[i]]; work = sum(q for _, q in opened); want = m[i:j].sum(); r = 1.0 if cap is None else (min(1.0, max(0.0, cap - work) / want) if way == "exact" else float(work < cap)); asked += want; kept += want * r
        for q in range(i, j):
            if r > 0: g[e[q]:x[q] + 1] += m[q] * r * P[q]; h[e[q]] += m[q] * r; h[x[q] + 1] -= m[q] * r; opened.append((x[q], m[q] * r))
        i = j
    return g, np.cumsum(h)[:-1], kept / asked
def worst(g): s = np.r_[0, np.cumsum(g)]; r = lambda n: float((s[n:] - s[:-n]).min()); return r(60), r(1440)
def run():
    import fast
    with ProcessPoolExecutor(4) as ex: X = [x for x in ex.map(one, fast.COINS) if x]
    live = sum((np.arange(sim.DAYS) * 1440 >= b).astype(float) for _, b, _ in X); sh = lambda d: round(float(d.mean() / d.std() * 365 ** .5), 2); t = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2); out = {}
    ref = pd.read_csv(HERE.parent / "limits/daily/C k4 half.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]
    for b, lab in ((0.0, "a tick"), (20e-4, "20 bps")):
        d = {l: pd.Series(sum(o[b, l][1] for _, _, o in X) / np.maximum(live, 1), sim.DAY)[lambda z: live > 0] for l in (0, 60)}; d = {l: z[(z != 0).idxmax():] for l, z in d.items()}; R = np.concatenate([o[b, 0][0] for _, _, o in X]); net = R[:, 4] / R[:, 1] - 1 - np.where(R[:, 2] > 0, MKT, LIM) - np.where(R[:, 5] > 0, MKT, LIM) * R[:, 4] / R[:, 1]
        r = out[lab] = {"t": t(d[0]), "sharpe": sh(d[0]), "one hour late: sharpe, t": [sh(d[60]), t(d[60])], "by year": {int(y): sh(v) for y, v in d[0].groupby(d[0].index.year) if v.std() > 0}, "fills": len(R), "fills a day": round(len(R) / len(d[0]), 2), "right, of 100": round(100 * float((R[:, 4] > R[:, 1]).mean()), 1), "after costs, bps a fill": round(1e4 * float(net.mean()), 1), "from": str(d[0].index[0].date())}
        if b == 0: z = pd.concat([d[0], ref], axis=1).dropna(); w = (z.iloc[:, 0] - z.iloc[:, 1]).abs().nlargest(8).index; r["against the published days: correlation"] = round(float(z.corr().iloc[0, 1]), 4); r["days that differ most: mine, published (bps)"] = {str(i.date()): [round(1e4 * float(q), 1) for q in z.loc[i]] for i in w}; r["published: days, from"] = [len(ref), str(ref.index[0].date())]
        T = np.concatenate([np.c_[o[b, 0][0][:, [0, 3]], .25 / live[(o[b, 0][0][:, 0] // 1440).astype(int)], np.full(len(o[b, 0][0]), i)] for i, (_, _, o) in enumerate(X)]); k = np.argsort(T[:, 0], kind="stable"); P = [p for c, _, o in X for p in path(c, o[b, 0][0])]; T, P, net = T[k], [P[i] for i in k], net[k]
        a, z = np.searchsorted(T[:, 0], T[:, 0] - 60), np.searchsorted(T[:, 0], T[:, 0] + 60, "right"); near = np.array([len(set(T[i:j, 3]) - {T[q, 3]}) for q, (i, j) in enumerate(zip(a, z))]); day = pd.Series(T[:, 0] // 1440).astype(int)
        r["other coins filled within the hour"] = {n: {"of 100 fills": round(100 * float(m.mean()), 1), "days": int(day[m].nunique()), "after costs, bps": round(1e4 * float(net[m].mean()), 1), "right, of 100": round(100 * float((net[m] > 0).mean()), 1)} for n, m in (("0", near == 0), ("1 to 4", (near > 0) & (near < 5)), ("5 to 9", (near >= 5) & (near < 10)), ("10 or more", near >= 10)) if m.any()}
        q = pd.Series(1e4 * net * T[:, 2]).groupby(day.to_numpy()).agg(["count", "sum"]).nlargest(8, "count"); r["the days with most fills: fills, gain in bps of the account at size 1"] = {str(sim.DAY[i].date()): [int(v["count"]), round(float(v["sum"]), 1)] for i, v in q.iterrows()}; C = r["the cap"] = {}
        for size in (1, 5, 10):
            for cap in (None, .25, .5, 1.):
                for way in (("none",) if cap is None else ("exact", "a minute late")):
                    g, h, kept = capped(T, P, size, cap, way); hr, dy = worst(g); f = int(T[0, 0]) // 1440; dd = pd.Series(g.reshape(-1, 1440).sum(1))[f:]; eq = np.cumsum(np.log(np.maximum(1 + g, 1e-6))); fall = float(1 - np.exp((eq - np.maximum(np.maximum.accumulate(eq), 0)).min()))
                    C[f"size {size}, " + ("no cap" if cap is None else f"cap {int(100 * cap)} %, {way}")] = {"worst hour %": round(100 * hr, 1), "worst day %": round(100 * dy, 1), "worst fall %": round(100 * fall, 1), "a year %": round(100 * (float(np.exp(eq[-1] * 365 / len(dd))) - 1), 1), "sharpe": sh(dd), "money kept %": round(100 * kept), "most at work": round(float(h.max()), 2)}
        print("==", lab, json.dumps({k: v for k, v in r.items() if k != "the cap"}, indent=1)); print(pd.DataFrame(C).T.to_string())
    y = out["a tick"]; out["agree"] = bool(abs(y["t"] - 6.69) <= .3 and abs(out["20 bps"]["t"] - 4.63) <= .3 and abs(y["after costs, bps a fill"] - 92) <= 5 and y["against the published days: correlation"] >= .98); print("AGREE:", out["agree"]); (HERE / "check_waiting.json").write_text(json.dumps(out, indent=1) + "\n")
def test():
    n = 400; O = np.full(n, 100.); H, L = O.copy(), O.copy(); real = np.ones(n, bool); tk = np.full(n, .01); go = lambda b=0., late=0: follow(O, H, L, real, tk, np.array([59]), np.array([96.]), np.array([98.]), np.array([299]), b, late)[0]
    L[70] = 96.; assert np.isnan(go()[0])                                                 # a touch is not a fill
    L[70] = 95.99; H[70] = 99; r = go(); assert list(r[:3]) == [70, 96, 0] and list(r[3:]) == [71, 100, 1], r          # the exit never in the entry's minute; the next opens beyond the target: market
    O[71:] = H[71:] = L[71:] = 97.; r = go(); assert list(r[3:]) == [300, 97, 1], r        # never back: out at market after 4 hours
    H[90] = 98.01; r = go(); assert list(r[3:]) == [90, 98, 0], r; assert np.isnan(go(20e-4)[0])
    H[90] = 97; O[60] = 95; r = go(); assert list(r[:3]) == [60, 95, 1], r                 # opens beyond the order: at market
    T = np.array([[5, 8, .2], [5, 8, .2], [7, 9, .2]]); P = [np.full(4, .01), np.full(4, .01), np.full(3, .01)]; f = lambda *a: capped(T, P, *a)
    assert abs(f(1, None, "")[1].max() - .6) < 1e-9 and abs(f(1, .3, "exact")[1].max() - .3) < 1e-9 and abs(f(1, .3, "a minute late")[1].max() - .4) < 1e-9 and abs(f(1, .3, "exact")[2] - .5) < 1e-9; print("by hand: ok")
if __name__ == "__main__": {"test": test, "run": run}[sys.argv[1]]()
