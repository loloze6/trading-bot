"""What does the price do after it has gone 1 or 2 ATR against a trade? A measure (no strategy judged), 2018-09 to 2021-12, Binance's minutes.
  VENV_PYTHON after_a_stop.py      -> after_a_stop.json
- `ours`: the bot's own trades (bot_exits.py), a stop at 1 and 2 ATR. They belong to strategies chosen knowing all years, so they may flatter the return of the price.
- `random`: entries at random minutes, random side, held 24, 48 or 120 h: 6,000 a coin, chosen by nothing.
Side x price move from the FIRST MINUTE AFTER the fill (so the fill's own slippage is not counted as a gain), bps, over 15 min to 48 h; t with cases grouped by day; the same without the 5 days that weigh
most; and by year for 1 hour. Written before the random entries were read; the bot's trades had been seen (stop 1: about +60 bps in the first hour, stop 2: about +190).
Why this can't leak: it only looks forward from a fill, to measure; nothing here decides."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]
import sim, bot_exits as be, minutes as mi
HS = [.25, 1, 4, 12, 24, 48]; X0 = int((pd.Timestamp("2018-09-01") - mi.START) / pd.Timedelta("1min"))
def stops(m, p, c, x):
    C = sim.coin(c); O = C[0]; own = set(sim.trades(m, p, c, {})[0]); out = []; q = 0.
    for k, f, new in zip(*sim.trades(m, p, c, {"stop": x})):
        if new == 0 and q != 0 and int(k) not in own and k < mi.N - 3000: out.append([abs(q), k // 1440, np.sign(q), *[np.sign(q) * (O[k + 1 + int(h * 60)] / O[k + 1] - 1) for h in HS]])
        q = new
    return out
def ours(a): n, x = a; return [r for c, (m, p) in be.series(n).items() if sim.coin(c) for r in stops(m, p, c, x)]
def rand(a):
    c, x, seed = a; C = sim.coin(c)
    if not C: return []
    g = np.random.default_rng(seed); a0 = max(X0, np.flatnonzero(~np.isnan(C[3]))[0] * 1440); m = g.integers(a0, mi.N - 9000, 6000); s = g.choice([-1., 1.], 6000); d = g.choice([24, 48, 120], 6000) * 60
    return [r for i in range(6000) for r in stops(np.array([m[i], m[i] + d[i]]), np.array([s[i], 0]), c, x)]
def table(X):
    X = np.array(X); w, day, s = X[:, :3].T; o = {"cases": len(X), "days": len(np.unique(day))}
    for lab, k in (("all", s != 0), ("longs (after a fall)", s > 0), ("shorts (after a rise)", s < 0)):
        if k.sum() < 50: continue
        Y, W, D = X[k], w[k], day[k]; o[lab] = {f"{h} h": [round(1e4 * a), round(b, 1)] for h, (a, b) in zip(HS, (be.wmean(Y[:, 3 + i], W, D) for i in range(len(HS))))}
        v = Y[:, 4]; big = pd.Series(np.abs(W * v)).groupby(D).sum().nlargest(5).index; n = ~np.isin(D, big); a, b = be.wmean(v[n], W[n], D[n]); yr = pd.DatetimeIndex(sim.DAY[D.astype(int)]).year; o[lab]["1 h without the 5 heaviest days"] = [round(1e4 * a), round(b, 1)]; o[lab]["1 h by year"] = {int(y): round(1e4 * be.wmean(v[yr == y], W[yr == y], D[yr == y])[0]) for y in np.unique(yr)}
    return o
if __name__ == "__main__":
    import fast
    out = {}
    with ProcessPoolExecutor(4) as ex:
        for x in (1, 2): out[f"ours, {x} ATR against"] = table([r for l in ex.map(ours, [(n, x) for n in be.names()]) for r in l]); out[f"random, {x} ATR against"] = table([r for l in ex.map(rand, [(c, x, i) for i, c in enumerate(fast.COINS)]) for r in l])
    (HERE / "after_a_stop.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, o in out.items(): print("==", k, o["cases"], "cases", o["days"], "days"); [print("  ", l, v) for l, v in o.items() if isinstance(v, dict)]
