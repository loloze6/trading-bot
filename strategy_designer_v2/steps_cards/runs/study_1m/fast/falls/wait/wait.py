"""Dig 7, part 3, the wait: after a fall shared by nearly all coins (fact A23) the market comes back in 24 hours but hardly in the first 4. What does the price do inside, and what would buying orders waiting under it get?
  STUDY_CACHE=DIR VENV_PYTHON falls/wait/wait.py      -> wait.json, by_moment.csv.gz, moments.csv (committed)
WRITTEN BEFORE ANY FIGURE (2026-12-24, 12:25 Paris).
- MOMENTS: exactly design_check/falls2.py's (its code is run, not copied): T = the close of the first hour where over 67 % of the 24 live coins are agitated and down over 24 h, the next one 72 h later at least. D = T + 1 hour = the fact's purchase. All sold 24 h after D.
- COINS: the 25 whose minutes are on this disk (19 of the 24 live ones; not SOL, XLM, UNI, LINK, SHIB), from 30 days after their first candle. Binance's minutes. EACH MOMENT ONE VOTE: the average of its coins. 2022-01 to 2026-08-31, each year apart; 2018-21 beside. Nothing after 2026-08-31.
- PART 1, the path: the average coin at 5 min to 48 h after T; its lowest and highest point in the 12 h after D and their hour; how far, in usual hourly moves, against 600 ordinary hours of the same years (a low is always under the start: only the comparison speaks).
- PART 2, the orders, placed at D: a purchase on each coin, k usual hourly moves (30 days) under the last price, k = 0 (the last minute's low), 0.5, 1, 2, 4, 6; waiting 1, 4, 12 hours. 18 cells x 2 endings of the unfilled: BOUGHT at market at the end of the wait, or LEFT (0). 36 lines, all shown.
  Filled only when the price goes 20 bps beyond (the line that counts); a tick beyond shown beside. Price already under the order when it goes live: bought at market there. Live one minute after D.
  Costs: a waiting purchase 2 bps; at market 5 + the coin's half spread of that year (spread/by_coin.csv; 9.5 to 2021). In a fall spreads are wider: it flatters market orders.
  THE FIGURE: gain a dollar PLANNED (every coin, every moment, filled or not) minus the same purchase at market at D. Error between moments.
- BAR to call a line better than market at once: more than 2 errors above in 2022-26, above 0 in 4 of its 5 years AND above 0 in 2018-21. 36 lines: also shown, the best of 36 on 1,000 draws of as many ordinary hours.
- Beside: Kraken Futures' mark price from 2022-03-24 (same moments, levels and fills on it); orders one minute later.
- PART 3, my closed candidate's rule (`k4 half`: every hour, a purchase 4 hourly moves under, 60 minutes) unchanged: its gain a fill when decided in the 24 h after T, against all its other fills. A reading of a fact, not a new candidate.
- EXPECTED: the price goes a little lower, once, in the first 12 h, in about half of the moments, and by no more than the usual swing of so agitated an hour. Shallow orders (k 0 to 1, bought at the end) about equal to market, within 20 bps. Deep ones LEFT: a high gain a fill and a small one a dollar planned, under market at once: the moments that come back best are those that never fall again.
  Part 3: better inside the moments than outside, as the panics carried it to 2021.
Why this can't leak: the sign uses closed hours only, the order's price the last closed minute, the usual move closed hours; what comes after only gives the fill and the result."""
import contextlib, io, json, os, sys, warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
warnings.filterwarnings("ignore"); HERE = Path(__file__).resolve().parent; FAST = HERE.parents[1]; sys.path[:0] = [str(FAST / "limits"), str(FAST)]; import sim, book, c_falls
K, W, PATH = (0, .5, 1, 2, 4, 6), (1, 4, 12), (5, 15, 30, 60, 120, 180, 240, 360, 480, 720, 960, 1200, 1440, 2160, 2880); COINS = sorted(f.stem for f in (sim.CACHE / "final").glob("*.npz")); H24 = 1440
def moments():
    g = {"__name__": "x"}; D = FAST / "design_check"; cwd = os.getcwd()
    s = (D / "falls2.py").read_text(); s = s[:s.index('print("NEIGHBOURS')]            # its data, sign and `firsts`; its prints and its file are not needed
    with contextlib.redirect_stdout(io.StringIO()): exec(s, g)
    k = g["firsts"](g["fall"] > .67); return pd.DataFrame({"T": k + pd.Timedelta(hours=1), "next24": g["fwd"][24].reindex(k).to_numpy()})       # the file stamps an hour by its opening
def spreads():
    s = pd.read_csv(FAST / "spread/by_coin.csv", index_col=0); return {(c, int(y)): float(str(s.loc[c, y]).split("±")[0]) for c in s.index for y in s.columns[:5] if str(s.loc[c, y]) != "nan"}
def one(j):
    """a coin and a source: every moment's path, extremes and orders. T in minutes since 1970, a row a moment"""
    c, folder, T, y, lag = j; a = sim.load(c, folder); B = sim.bars(a); sw = np.full(len(a["c"]), np.nan); sw[B["i"]] = book.swing(B["c"]); S = spreads(); n = len(a["c"]); nc = len(PATH); out = np.full((len(T), nc + 6 + 2 * 3 * len(K) * len(W) + 1), np.nan)
    for m, t in enumerate(T):
        i0 = t - a["t0"] - 1; i = i0 + 60; end = i + H24                                   # i0, i: the minutes that close at T and at D
        if i0 < 0 or end + 1 >= n or i0 < a["first"] + 30 * 1440 or not np.isfinite(sw[i]): continue
        p = a["c"][i]; h = sw[i]; o = out[m]; q = [i0 + x for x in PATH]; o[:nc] = [a["c"][x] / a["c"][i0] - 1 if x < n else np.nan for x in q]
        w = slice(i + 1, i + 721); o[nc:nc + 6] = a["l"][w].min() / p - 1, a["h"][w].max() / p - 1, np.argmin(a["l"][w]) / 60, np.argmax(a["h"][w]) / 60, h, (S.get((c, int(y[m])), 9.5) if y[m] >= 2022 else 9.5)
        cost = o[nc + 5] * 1e-4; z = a["c"][end]; go = i + lag; now = z / a["o"][go] * (1 - cost) - 1 - cost; o[-1] = now; u = nc + 6
        for th in (.002, 0.):
            for k in K:
                L = min(a["l"][i], p) if k == 0 else p * (1 - k * h)
                for v in W:
                    x = slice(go, i + v * 60 + 1); hit = L - a["l"][x] >= max(a["tick"][i], L * 1e-9) * (1 - 1e-6) + L * th
                    if a["o"][go] < L: f, g = 1., now
                    elif hit.any(): f, g = 1., z / L * (1 - cost) - 1 - 2e-4
                    else: f, g = 0., np.nan
                    e = a["o"][i + v * 60 + 1]; o[u:u + 3] = f, (g if f else z / e * (1 - cost) - 1 - cost), (g if f else 0.); u += 3
    return out
def run(folder, T, y, lag=1):
    with ProcessPoolExecutor(3) as ex: return np.stack(list(ex.map(one, [(c, folder, T, y, lag) for c in COINS])))
def k4(j):
    c, folder, T = j; a = sim.load(c, folder); born = a["first"] + 90 * 1440; O = c_falls.rule(a, *c_falls.V["k4 half"]); O = O[O.i >= born].reset_index(drop=True); R = []
    for th in (.002, 0.):
        k = sim.walk(a, O, th); k = k[k.em >= 0]; t = k.i.to_numpy() + 1 + a["t0"]; q = np.searchsorted(T, t, side="right") - 1; R.append(pd.DataFrame({"coin": c, "t": t, "m": np.where((q >= 0) & (t - T[np.maximum(q, 0)] < H24), q, -1), "net": (k.g - k.fee).to_numpy(), "beyond": th}))
    return pd.concat(R)
mean = lambda x: np.nanmean(x, 0)
def err(x): x = x[np.isfinite(x)]; return (round(1e4 * float(x.mean()), 1), round(1e4 * float(x.std(ddof=1) / len(x) ** .5), 1)) if len(x) > 2 else (None, None)
def names(): return [(th, k, v) for th in ("20 bps", "a tick") for k in K for v in W]
def lines(M, y):
    """M: moments x columns (coins averaged), y: year of each"""
    nc = len(PATH); r = []; now = M[:, -1]
    for q, (th, k, v) in enumerate(names()):
        u = nc + 6 + 3 * q
        for e, end in ((1, "bought at the end"), (2, "left")):
            d = M[:, u + e] - now; b = {str(Y): err(d[y == Y])[0] for Y in range(2018, 2027)}; new, old = err(d[y >= 2022]), err(d[y < 2022]); g = lambda z: err(M[z, u + e])[0]
            r.append({"beyond": th, "k": k, "hours": v, "unfilled": end, "filled %": round(100 * np.nanmean(M[y >= 2022, u])), "gain planned": g(y >= 2022), "minus market": new[0], "error": new[1], "2018-21: gain planned": g(y < 2022), "2018-21: minus market": old[0], "2018-21: error": old[1]} | b)
    return pd.DataFrame(r)
def path(M, y, T0=0):
    o = {}
    for n, z in [("2022-26", y >= 2022), ("2018-21", y < 2022)] + [(str(Y), y == Y) for Y in range(2018, 2027)]: o[n] = {"moments": int(np.isfinite(M[z, 0]).sum())} | {f"{x / 60:g} h": err(M[z, j]) for j, x in enumerate(PATH)}
    return o
def extremes(X, y):
    """X: coins x moments x columns. low and high of the 12 h after D by coin, in usual hourly moves, then a moment's average"""
    nc = len(PATH); lo, hi, tl, th = X[:, :, nc] / X[:, :, nc + 4], X[:, :, nc + 1] / X[:, :, nc + 4], X[:, :, nc + 2], X[:, :, nc + 3]; r = {}
    for n, z in (("2022-26", y >= 2022), ("2018-21", y < 2022)):
        f = lambda v: round(float(np.nanmean(np.nanmean(v[:, z], 0))), 2); r[n] = {"low, %": round(100 * float(np.nanmean(np.nanmean(X[:, z, nc], 0))), 2), "high, %": round(100 * float(np.nanmean(np.nanmean(X[:, z, nc + 1], 0))), 2), "low, hourly moves": f(lo), "high, hourly moves": f(hi), "hour of the low (middle)": round(float(np.nanmedian(tl[:, z])), 1), "hour of the high (middle)": round(float(np.nanmedian(th[:, z])), 1), "low in the first hour, of 100": round(100 * float(np.nanmean(np.where(np.isfinite(tl[:, z]), tl[:, z] < 1, np.nan)))), "low after 6 h, of 100": round(100 * float(np.nanmean(np.where(np.isfinite(tl[:, z]), tl[:, z] >= 6, np.nan))))}
    return r
if __name__ == "__main__":
    F = moments(); T = (F["T"].astype("datetime64[s]").astype("int64") // 60).to_numpy(); y = F["T"].dt.year.to_numpy(); old = y < 2022; rng = np.random.default_rng(28); out = {"moments": {str(k): int(v) for k, v in F.groupby(y).size().items()}}
    both = lambda t, yy, lag=1: np.concatenate([pad("choose", t[yy < 2022], yy[yy < 2022], lag), run("final", t[yy >= 2022], yy[yy >= 2022], lag)], 1)
    def pad(folder, t, yy, lag):
        global COINS
        A = COINS; have = [c for c in A if (sim.CACHE / folder / f"{c}.npz").exists()]; COINS = have; r = run(folder, t, yy, lag); COINS = A; z = np.full((len(A), *r.shape[1:]), np.nan)
        for q, c in enumerate(have): z[A.index(c)] = r[q]
        return z
    r0, r1 = (int(pd.Timestamp(x).timestamp() // 3600) for x in ("2018-02-01", "2021-12-29")), (int(pd.Timestamp(x).timestamp() // 3600) for x in ("2022-01-01", "2026-08-29"))
    C = np.concatenate([np.sort(rng.choice(np.arange(*r), 600, False)) for r in (tuple(r0), tuple(r1))]) * 60; cy = pd.to_datetime(C * 60, unit="s").year.to_numpy()
    X = both(T, y); Z = both(C, cy); M, N = mean(X), mean(Z); X2 = both(T, y, 2); M2 = mean(X2)
    kz = y >= 2022; q = T >= int(pd.Timestamp("2022-03-24").timestamp() // 60) + 31 * 1440; XK = run("final/mark", T[q], y[q]); MK = mean(XK)
    F = F.assign(coins=np.isfinite(X[:, :, 0]).sum(0), **{f"{x / 60:g}h": M[:, j] for j, x in enumerate(PATH)}, market_net=M[:, -1]); F.round(5).to_csv(HERE / "moments.csv", index=False)
    pd.DataFrame(M[:, len(PATH) + 6:], columns=[f"{n[0]} k{n[1]} {n[2]}h {e}" for n in names() for e in ("filled", "bought", "left")] + ["market"]).assign(T=F["T"]).round(6).to_csv(HERE / "by_moment.csv.gz", index=False)
    out["path"] = path(M, y); out["path, ordinary hours"] = {k: v for k, v in path(N, cy).items() if "-" in k}; out["extremes"] = extremes(X, y); out["extremes, ordinary hours"] = extremes(Z, cy); out["market at once, net"] = {"2022-26": err(M[kz, -1]), "2018-21": err(M[~kz, -1])}
    L = lines(M, y); L2 = lines(M2, y); LK = lines(MK, y[q]); L["one minute later"] = L2["minus market"]; L["Kraken mark"] = LK["minus market"]; L["Kraken mark, error"] = LK["error"]; L.to_csv(HERE / "orders.csv", index=False)
    V = L[L.beyond == "20 bps"]; yr = V[[str(v) for v in range(2022, 2027)]]; ok = (V["minus market"] > 2 * V.error) & ((yr > 0).sum(axis=1) >= 4) & (V["2018-21: minus market"] > 0); out["lines that pass"] = V[ok].iloc[:, :11].to_dict("records")
    G = N[cy >= 2022]; nc = len(PATH); D = np.stack([G[:, nc + 6 + 3 * j + e] - G[:, -1] for j in range(18) for e in (1, 2)], 1); D = D[np.isfinite(D).all(1)]; b = [(lambda s: (s.mean(0) / (s.std(0, ddof=1) / len(s) ** .5)).max())(D[rng.integers(0, len(D), int(kz.sum()))]) for _ in range(1000)]; out["best of 36 on ordinary hours, in errors: middle, 95 of 100 under"] = [round(float(np.quantile(b, v)), 2) for v in (.5, .95)]
    out["ordinary hours, minus market, bps"] = {f"k{k} {v}h {e}": err(D[:, 2 * j + (e == "left")])[0] for j, (_, k, v) in enumerate(names()[:18]) for e in ("bought", "left")}
    out["k4 half"] = {}
    for folder, z in (("final", kz), ("choose", ~kz)):
        cs = [c for c in COINS if (sim.CACHE / folder / f"{c}.npz").exists()]
        with ProcessPoolExecutor(3) as ex: R = pd.concat(ex.map(k4, [(c, folder, T[z]) for c in cs]))
        R = R[R.t >= pd.Timestamp("2022-01-01" if folder == "final" else "2018-01-01").timestamp() / 60]
        for th, g in R.groupby("beyond"):
            i, x = g[g.m >= 0], g[g.m < 0]; hv = lambda s: s.groupby("t").net.mean(); mv = i.groupby("m").net.mean(); out["k4 half"][f"{'2022-26' if folder == 'final' else '2018-21'}, {'20 bps' if th else 'a tick'}"] = {"inside: fills": len(i), "moments with a fill": int(i.m.nunique()), "of moments": int(z.sum()), "net a fill": err(i.net.to_numpy()), "net, a moment one vote": err(mv.to_numpy()), "net, an hour one vote": err(hv(i).to_numpy()), "outside: fills": len(x), "outside, net a fill": err(x.net.to_numpy()), "outside, an hour one vote": err(hv(x).to_numpy()), "inside, by year": {str(Y): err(g2.net.groupby(g2.m).mean().to_numpy()) for Y, g2 in i.groupby(y[z][i.m.to_numpy()])}}
    (HERE / "wait.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
