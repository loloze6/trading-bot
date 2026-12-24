"""Strategy E: direction 2's trades (`learning_trees_4h`), entered and left by orders that wait instead of market orders. Days 2018-04 to 2021-12, 20 research coins, Binance spot minutes.
  STUDY_CACHE=DIR VENV_PYTHON limits/e_learning.py
RULES, written before any result (2026-12-24):
- The wish (direction 2's rule, not touched): at each hour's close, out -> in when the expected 4-hour move passes 19 bps; in -> out when its sign changes; the other way only if past 19. From learning/share/raw.
- `market`: the change is paid at the next minute's open, 9.5 bps. It must give direction 2's own figure (its first minute: Sharpe 3.68) within 0.3, else nothing below is read.
- `wait W`: the change is first offered at the best price on our side (the last minute's low or high, sim.near) for W minutes; not filled: market. W = 15, 60. | `away`: the same 60 minutes, half a usual hourly move further.
- `patient`: entries only by an order at the best price on our side, placed again each hour as long as the wish lasts, never at market; exits at market.
- 4 VARIANTS. Tried: 44 here (40 + 4), 67 with direction 2's 23. BAR: t >= 3.3 on both fills, one hour late above 0, 3 years of 4, AND a Sharpe at least 0.2 above `market` on BOTH fills: otherwise the orders bring nothing.
- Expected: worse than market. Direction 2 measured that the price leaves by 7 to 10 bps in the first hour: the changes not filled then cost more than the 7.5 bps saved (finding 5 of the study).
Why this can't leak: the wish is known at the hour's close from a model taught on earlier quarters; orders live from the next minute."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim, book, fast
from numba import njit
RAW = sim.HERE.parent / "learning/share/raw"
def wish(g):
    p = np.zeros(len(g)); q = 0.0
    for i, x in enumerate(g):
        if not np.isfinite(x): q = 0.0
        elif q == 0: q = np.sign(x) if abs(x) > 19 else 0.0
        elif x * q < 0: q = np.sign(x) if abs(x) > 19 else 0.0
        p[i] = q
    return p
@njit(cache=True)
def _run(o, h, l, c, tick, nxt, I, want, sg, W, away, patient, market, through):
    """hour by hour: gross, dollars at market, dollars at a limit, position after; shares of the coin's money"""
    n = len(I); g, mk, li, ps = np.zeros(n), np.zeros(n), np.zeros(n), np.zeros(n); p = 0.0; N = len(o)
    for q in range(n - 1):
        i, z = I[q], I[q + 1]; d = want[q] - p; c0 = c[i]
        if d == 0: g[q] = p * (c[z] / c0 - 1); ps[q] = p; continue
        s = 1.0 if d > 0 else -1.0; a = nxt[i + 1]
        if a > z: g[q] = p * (c[z] / c0 - 1); ps[q] = p; continue            # no candle in the hour: nothing done
        ex, lim = -1.0, False; close = p * want[q] < 0 or want[q] == 0
        if market or (patient and close and p != 0): ex = o[a]
        if patient and close and p != 0: d = -p                              # leave at market now; the new side waits for the next hour's order
        if ex < 0:
            L = min(l[i], c0) if s > 0 else max(h[i], c0); L = L * (1 - s * away * sg[q]) if away > 0 else L
            if s * (L - o[a]) >= tick[a]: ex = o[a]
            else:
                for j in range(a, min(i + W, z) + 1):
                    if (L - l[j] if s > 0 else h[j] - L) >= (max(tick[j], L * 1e-9) + L * through) * (1 - 1e-6): ex, lim = L, True; break
                if ex < 0 and not patient:
                    k = nxt[min(i + W + 1, N - 1)]
                    if k <= z: ex = o[k]
                    else: ex = c[z]
        if ex < 0: g[q] = p * (c[z] / c0 - 1); ps[q] = p; continue
        g[q] = p * (ex / c0 - 1) + (p + d) * (c[z] / ex - 1); p += d; ps[q] = p
        if lim: li[q] = abs(d)
        else: mk[q] = abs(d)
    return g, mk, li, ps
KIND = {"market": (1, 0., False, True), "wait 15": (15, 0., False, False), "wait 60": (60, 0., False, False), "away": (60, .5, False, False), "patient": (60, 0., True, False)}
def one(c):
    a = sim.load(c); B = sim.bars(a); t = pd.to_datetime((B["i"] + 1 + a["t0"]) * 60, unit="s"); m = pd.read_csv(RAW / "learning_trees_4h_move.csv.gz", index_col=0, parse_dates=True)[c].astype(float).reindex(t).to_numpy(); sg = np.nan_to_num(book.swing(B["c"])); w = wish(m); F = book.cs.funding(pd.DatetimeIndex(np.unique(t.normalize())), [c])[c]; out = {}
    for th in (0, 20e-4):
        for late in (0, 1):
            for k, v in KIND.items():
                g, mk, li, ps = _run(a["o"], a["h"], a["l"], a["c"], a["tick"], a["nxt"], B["i"], np.concatenate([np.zeros(late), w[:len(w) - late]]), sg, *v, th); f = F.reindex((t - pd.Timedelta("1min")).normalize()).to_numpy(float); fu = np.where(ps > 0, np.where(np.isnan(f), .000237, f), np.nan_to_num(f)) * ps / 24
                out[th, late, k] = pd.DataFrame({"g": g, "mk": mk, "li": li, "fu": fu, "ps": np.abs(ps)}, index=t)["2018-04-01":]
    return c, out, pd.Series(np.isfinite(m) * 1.0, index=t)["2018-04-01":]
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, book.COINS))
    n = pd.concat([l.rename(c) for c, _, l in R], axis=1).fillna(0).sum(axis=1).replace(0, np.nan); res, D = {}, {}
    for (th, late, k) in R[0][1]:
        s = {q: pd.concat([o[th, late, k][q].rename(c) for c, o, _ in R], axis=1).fillna(0).sum(axis=1).div(n).fillna(0) for q in ("g", "mk", "li", "fu", "ps")}; day = (s["g"].index - pd.Timedelta("1min")).normalize(); d = (s["g"] - sim.MARKET * s["mk"] - sim.MAKER * s["li"] - s["fu"]).groupby(day).sum(); D[th, late, k] = d; tr = s["mk"].sum() + s["li"].sum()
        res[f"{'20 bps' if th else 'a tick'}{', late' if late else ''} | {k}"] = {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2), "by year": [fast.sh(v) for _, v in d.groupby(d.index.year)], "gross, bps a dollar traded": round(1e4 * float(s["g"].sum() / tr), 1), "cost": round(1e4 * float((sim.MARKET * s["mk"].sum() + sim.MAKER * s["li"].sum()) / tr), 1), "at a limit, of 100 dollars": round(100 * float(s["li"].sum() / tr)), "traded a day": round(float(tr / len(d)), 2), "money at work %": round(100 * float(s["ps"].mean()))}
    print(pd.DataFrame(res).T.to_string()); b = res["a tick | market"]["sharpe"]; print("market against direction 2's 3.68:", b, "within 0.3" if abs(b - 3.68) <= .3 else "NOT REPRODUCED: read nothing else")
    x = {k: {"passes": bool(min(res[f"{f} | {k}"]["t"] for f in ("a tick", "20 bps")) >= 3.3 and min(res[f"{f}, late | {k}"]["sharpe"] for f in ("a tick", "20 bps")) > 0 and min(sum(y > 0 for y in res[f"{f} | {k}"]["by year"]) for f in ("a tick", "20 bps")) >= 3 and min(res[f"{f} | {k}"]["sharpe"] for f in ("a tick", "20 bps")) >= b + .2)} for k in KIND if k != "market"}; print(x)
    (sim.HERE / "e_learning.json").write_text(json.dumps(res | {"bar": x}, indent=1) + "\n")
