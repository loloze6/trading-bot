"""When in the 24 hours does the market come back? READ AFTER wait.py's figures (2026-12-24, 12:08 Paris): its path showed +0.3 % at 12 h and +1.3 % at 24 h after T since 2022, and the same step to 2021. So this is a check of something seen, not a find.
  STUDY_CACHE=DIR VENV_PYTHON falls/wait/when.py      -> when.json
- Same moments, coins and vote (a moment one vote) as wait.py. Four windows of 12 h after T: 0-12, 12-24, 24-36, 36-48; each year apart; error between moments.
- Is it the clock? The same moments moved by a whole number of days (same UTC hour, same years), 2,000 times: how often is 12-24 as large; and how often is the BEST of the four windows as large.
- What it would change for a purchase: at market at D (the fact's) or at market at T + 12 h, both sold at T + 25 h: net, worst moment, spread between moments. Also a fine path, by 2 hours, and the UTC hour of T.
Why this can't leak: the purchase 12 hours after a known sign needs nothing later than the sign."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, wait, sim
def hourly(j):
    c, f = j; a = sim.load(c, f); B = sim.bars(a); h = (B["i"] + 1 + a["t0"]) // 60; s = pd.Series(np.log(B["c"]), index=h); s[B["i"] < a["first"] + 30 * 1440] = np.nan; return s.rename(c)
if __name__ == "__main__":
    F = wait.moments(); T = (F["T"].astype("datetime64[s]").astype("int64") // 3600).to_numpy(); y = F["T"].dt.year.to_numpy(); out = {}; rng = np.random.default_rng(5); W = ((0, 12), (12, 24), (24, 36), (36, 48)); S = wait.spreads()
    for era, folder, z in (("2022-26", "final", y >= 2022), ("2018-21", "choose", y < 2022)):
        cs = [c for c in wait.COINS if (sim.CACHE / folder / f"{c}.npz").exists()]
        with ProcessPoolExecutor(3) as ex: P = pd.concat(ex.map(hourly, [(c, folder) for c in cs]), axis=1)
        P = P.reindex(range(P.index.min(), P.index.max() + 1)); g = lambda t, a, b: np.nanmean(np.expm1(P.reindex(t + b).to_numpy() - P.reindex(t + a).to_numpy()), 1); t, yy = T[z], y[z]; r = {}
        r["windows"] = {f"{a}-{b} h": wait.err(g(t, a, b)) for a, b in W}; r["12-24 by year"] = {str(Y): wait.err(g(t[yy == Y], 12, 24)) for Y in np.unique(yy)}; r["0-12 by year"] = {str(Y): wait.err(g(t[yy == Y], 0, 12)) for Y in np.unique(yy)}
        r["by 2 h"] = {f"{a}-{a + 2}": wait.err(g(t, a, a + 2))[0] for a in range(0, 36, 2)}
        lo, hi = (pd.Timestamp(x).timestamp() // 3600 for x in (("2022-01-01", "2026-08-30") if folder == "final" else ("2018-01-01", "2021-12-30"))); G = np.arange(int(lo), int(hi) - 48); A = {w: pd.Series(g(G, *w), G) for w in W}; big = {w: np.nanmean(g(t, *w)) for w in W}; days = int((G[-1] - G[0]) // 24)
        sl = np.array([[np.nanmean(A[w].reindex(G[0] + (t - G[0] + 24 * k) % (24 * days))) for w in W] for k in rng.integers(4, days - 4, 2000)]); r["moved by days: 12-24 as large, of 100"] = round(100 * float((sl[:, 1] >= big[W[1]]).mean()), 2); r["moved by days: the best window as large, of 100"] = round(100 * float((sl.max(1) >= big[W[1]]).mean()), 2)
        d = g(t, 12, 24) - g(t, 0, 12); r["12-24 minus 0-12"] = wait.err(d); cost = np.array([[2 * S.get((c, int(Y)), 9.5) if folder == "final" else 19. for c in cs] for Y in yy]) * 1e-4
        for n, a in (("bought at D", 1), ("bought at T + 12 h", 12)):
            x = np.expm1(P.reindex(t + 25).to_numpy() - P.reindex(t + a).to_numpy()) - cost; x = np.nanmean(x, 1); x = x[np.isfinite(x)]; r[n] = {"net, bps": wait.err(x), "spread between moments, %": round(100 * float(x.std()), 1), "worst, %": round(100 * float(x.min()), 1), "up, of 100": round(100 * float((x > 0).mean())), "without its 5 best, bps": wait.err(np.sort(x)[:-5])[0]}
        r["UTC hour of T, moments in 0-5, 6-11, 12-17, 18-23"] = np.bincount(t % 24 // 6, minlength=4).tolist(); out[era] = r
    (wait.HERE / "when.json").write_text(json.dumps(out, indent=1, default=float) + "\n"); [print(e, *[f"\n  {k}: {v}" for k, v in r.items()]) for e, r in out.items()]
