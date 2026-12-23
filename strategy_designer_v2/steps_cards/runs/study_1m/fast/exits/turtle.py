"""The Turtle rule as written (Dennis and Eckhardt, 1983; the long system, 55 bars), at 15 minutes, 1 hour, 4 hours and 1 day, 2017-08 to 2021-12, on Binance spot's minutes.
  VENV_PYTHON turtle.py test | run      -> turtle.json, turtle_daily.csv.gz
RULES, written before any result (2026-12-24, 00:13 Paris: commit c98252d3b96):
- IN: a stop order at the highest high of the last 55 finished bars (long), at the lowest low (short); filled in the minute it is touched, at the worst of the level, that minute's open and
  the next minute's open. N = the average true range of the last 20 finished bars (Wilder's), fixed at the entry.
- STOP: 2 N against the last fill. OUT: the lowest low of the last 20 finished bars for a long, the highest high for a short, same fills.
- SIZE, as written: 1 % of the coin's money for 1 N of move (a share of 0.01 / N), all coins equal, no borrowing: at most 1.
- Two forms: `one unit` (the size above, at most 1); `four units` (as written: another unit each half N in our favour, up to 4, the stop of all moved to 2 N from the last fill; each unit
  at most a quarter). The four do not differ much where N is under 1 %: the limit holds both.
- 4 scales x 2 forms = 8 variants; with the 11 of bot_exits.py: 19 in the direction, so the bar is t 2.9.
- PASSES (BRIEFS.md rule 4): t at least 2.9 after costs; one bar late (every fill, stops included, one bar of its scale later) still above 0; Sharpe above 0 in at least 3 of the years 2018 to 2021.
  Shown beside, not asked: against holding the same coins (these years rose); longs and shorts; right, win over loss; beside the bot; double cost.
- Expected: right 3 to 4 times in 10, wins 2 to 3 times the losses; at 1 day it earns (known: moves of 16 hours and more go on), t 1.5 to 3; at 4 h less; at 1 h and 15 min costs take it all.
- What we already hold: 2 strategies on the distance to a past high in ranges, 1 on the channel, of the 77 held to 2021; none enters inside a bar and none has a stop.
Why this can't leak: levels, N and size come from finished bars; a minute acts on levels known before it; an order touched in a minute never fills better than the next open."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numba as nb, numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]
SCALES = {"15min": 15, "1h": 60, "4h": 240, "1d": 1440}
def levels(O, H, L, c, B, first):
    """by bar i: what is known at its start: 55-bar high and low, 20-bar high and low, N as a share of the price; NaN before `first` (a minute)"""
    k = np.arange(0, len(O), B); h, l, c = pd.Series(np.fmax.reduceat(H, k)), pd.Series(np.fmin.reduceat(L, k)), pd.Series(c[B - 1::B]); p = c.shift(1); tr = np.maximum(h, p) - np.minimum(l, p)
    n = tr.ewm(alpha=1 / 20, min_periods=20, adjust=False).mean(); x = pd.concat([h.rolling(55).max(), l.rolling(55).min(), h.rolling(20).max(), l.rolling(20).min(), n], axis=1).shift(1).to_numpy(); x[:first // B + 1] = np.nan; return x
@nb.njit(cache=True)
def turtle(O, H, L, X, B, units):
    M, F, Q = [0], [0.0], [0.0]; M.pop(); F.pop(); Q.pop(); n = len(O); g = 0; k = 0; last = N = u = 0.0; cap = 1.0 / units
    for j in range(n - 1):
        i = j // B
        if np.isnan(X[i, 0]) or np.isnan(X[i, 4]) or X[i, 4] <= 0: continue
        if g == 0:
            up, dn = H[j] >= X[i, 0], L[j] <= X[i, 1]
            if not (up or dn): continue
            if up and dn: g = -1 if O[j + 1] >= O[j] else 1            # both in one minute: the worse side
            else: g = 1 if up else -1
            f = g * max(g * (X[i, 0] if g > 0 else X[i, 1]), g * O[j], g * O[j + 1]); N = X[i, 4]; u = min(cap, .01 * f / N); k = 1; last = f; M.append(j); F.append(f); Q.append(g * u); continue
        lev = max(g * last - 2 * N, g * (X[i, 3] if g > 0 else X[i, 2])); w = L[j] if g > 0 else H[j]
        if g * w <= lev: M.append(j); F.append(g * min(lev, g * O[j], g * O[j + 1])); Q.append(0.0); g = 0; continue
        if k < units and g * (H[j] if g > 0 else L[j]) >= g * last + N / 2:
            f = g * max(g * last + N / 2, g * O[j], g * O[j + 1]); k += 1; last = f; M.append(j); F.append(f); Q.append(g * u * k)
    if g != 0: M.append(n - 1); F.append(O[n - 1]); Q.append(0.0)
    return np.array(M, dtype=np.int64), np.array(F), np.array(Q)
def one(a):
    import sim, minutes as mi
    c, s = a; A = mi.load(c)
    if A is None: return None
    A = np.array(A); B = SCALES[s]; first = int(np.flatnonzero(~np.isnan(A[:, 0]))[0]) + 90 * 1440; X = levels(*A.T, B, first); out = {}
    for u in (1, 4):
        ev = turtle(A[:, 0], A[:, 1], A[:, 2], X, B, u); C = (A[:, 0], A[:, 1], A[:, 2], None); out[u] = {l: sim.account(ev, C, l) for l in (0, B)}
    return c, s, out, first // 1440, A[::1440, 0]
def run():
    import sim, fast
    with ProcessPoolExecutor(4) as ex: R = [x for x in ex.map(one, [(c, s) for c in fast.COINS for s in SCALES]) if x]
    coins = [c for c in fast.COINS if any(r[0] == c for r in R)]; F = dict(zip(coins, sim.funds(coins).T)); first = {r[0]: r[3] for r in R}; live = sum((np.arange(sim.DAYS) >= first[c]).astype(float) for c in coins); on = live > 0; idx = sim.DAY[on]; sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2)
    px = {r[0]: r[4] for r in R}; hold = pd.Series(sum(np.where(np.arange(sim.DAYS) >= first[c], np.nan_to_num(np.r_[px[c][1:] / px[c][:-1] - 1, 0]), 0) for c in coins)[on] / live[on], idx); bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; out, D = {}, {}
    for s in SCALES:
        for u, lab in ((1, "one unit"), (4, "four units")):
            net = {}
            for l in (0, SCALES[s]):
                x = sum(r[2][u][l][0] * np.array([1, -fast.COST, 0]) + np.c_[np.zeros((sim.DAYS, 2)), -sim.paid(r[2][u][l][0][:, 2], F[r[0]])] for r in R if r[1] == s); net[l] = pd.Series(x.sum(axis=1)[on] / live[on], idx); x2 = pd.Series((x.sum(axis=1) + x[:, 1])[on] / live[on], idx) if l == 0 else x2; gross = pd.Series(x[on, 0] / live[on], idx) if l == 0 else gross
            d = net[0]; T = np.concatenate([r[2][u][0][1] for r in R if r[1] == s]); z = np.abs(T[:, 2]); v = T[:, 1] / z; w = v > 0; t = lambda x: round(float(x.mean() / x.std() * len(x) ** .5), 2); y = {int(k): sh(q) for k, q in d.groupby(d.index.year) if len(q) > 30}; b = np.polyfit(hold, d, 1)[0]; rest = d - b * hold; Z = pd.concat([bot, d], axis=1).dropna(); q = (Z / Z.rolling(90, min_periods=60).std().shift(1)).dropna(); L_ = T[:, 2] > 0
            o = {"t": t(d), "sharpe": sh(d), "sharpe before costs": sh(gross), "by year": y, "one bar late: sharpe": sh(net[SCALES[s]]), "sharpe at double cost": sh(x2), "a day, % of the account": round(100 * float(d.mean()), 4), "trades a day": round(len(T) / len(d), 2), "won after costs, of 100": round(100 * float(w.mean()), 1), "average win / average loss": round(float(v[w].mean() / -v[~w].mean()), 2), "gain a trade after costs, bps of its size": round(1e4 * float(T[:, 1].sum() / z.sum()), 1),
                 "longs, shorts: the same": [round(1e4 * float(T[m, 1].sum() / z[m].sum()), 1) for m in (L_, ~L_)], "holding the coins taken out: t": t(rest), "beside the bot": {"correlation": round(float(Z.corr().iloc[0, 1]), 2), "bot": sh(q.iloc[:, 0]), "with a quarter of the risk in it": sh(.75 * q.iloc[:, 0] + .25 * q.iloc[:, 1])}}
            o["passes"] = bool(o["t"] >= 2.9 and o["one bar late: sharpe"] > 0 and sum(y.get(k, 0) > 0 for k in range(2018, 2022)) >= 3); out[f"{s}, {lab}"] = o; D[f"{s}, {lab}"] = d
    (HERE / "turtle.json").write_text(json.dumps({"holding the coins: sharpe": sh(hold), "days": len(hold), "variants": out}, indent=1) + "\n"); pd.DataFrame(D).to_csv(HERE / "turtle_daily.csv.gz", float_format="%.6g"); print("holding the coins: sharpe", sh(hold)); print(pd.DataFrame(out).drop("beside the bot").to_string()); print({k: v["beside the bot"] for k, v in out.items()})
def test():
    import sim, minutes as mi
    A = np.array(mi.load("BTC"))[:400 * 1440]; X = levels(*A.T, 60, 100 * 1440); a = turtle(A[:, 0], A[:, 1], A[:, 2], X, 60, 4); cut = 300 * 1440; Z = A.copy(); Z[cut:] *= 1.5
    b = turtle(Z[:, 0], Z[:, 1], Z[:, 2], levels(*Z.T, 60, 100 * 1440), 60, 4); k = a[0] < cut - 1; m = b[0] < cut - 1; assert k.sum() == m.sum() and all(np.array_equal(p[k], q[m]) for p, q in zip(a, b)); print("the future changed: the", k.sum(), "fills before it do not move")
    G = []
    for i, c in enumerate(("BTC", "ETH", "LTC", "ADA", "XRP", "TRX")):                       # prices without memory: must not earn before costs
        A = np.array(mi.load(c)); f = int(np.flatnonzero(~np.isnan(A[:, 0]))[0]) + 30 * 1440; A[:f] = np.nan
        for q in range(3):
            o, h, l = sim._forget(*A.T, 9000 + 10 * i + q); cl = np.r_[o[1:], o[-1]]; ev = turtle(o, h, l, levels(o, h, l, cl, 60, f + 5 * 1440), 60, 1); d, T = sim.account(ev, (o, h, l, None)); G.append((T[:, 0] / np.abs(T[:, 2])))
    g = np.concatenate(G); t = g.mean() / g.std() * len(g) ** .5; print(f"1 h, prices without memory: {len(g)} trades, {1e4 * g.mean():.1f} bps before costs, t {t:.1f}"); assert t < 2.9
if __name__ == "__main__": {"test": test, "run": run}[sys.argv[1]]()
