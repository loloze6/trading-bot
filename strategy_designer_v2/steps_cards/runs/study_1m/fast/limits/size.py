"""The candidate has no protection: what does the account lose at a larger size? (figures, no choice, no stop tuned; days to 2021)
  STUDY_CACHE=DIR VENV_PYTHON limits/size.py
At size m every order is m times larger (above 1 / the most money at work at once, that is borrowed money). The account is valued at every minute where something is held; funding left out (hours held). Both coin lists, both fills.
Shown: the worst hour and the worst day (any 60 and 1,440 minutes in a row) at size 1 and 10; the size whose worst fall, valued by the minute, is 20 % and what it earns a year; the most money at work.
Why this can't leak: the published trades, revalued."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim, book, c_falls, at_the_time as T, fast
def one(j):
    c, mem = j; a = T.load(c, 0); O = c_falls.rule(a, *c_falls.V["k4 half"]); O = O[O.i >= a["first"] + 90 * 1440]; out = {}
    if mem is not None: O = O[mem.reindex(pd.to_datetime((O.i // 1440 * 1440 + a["t0"]) * 60, unit="s")).fillna(False).to_numpy(bool)]
    live = None if mem is not None else pd.date_range(pd.to_datetime(a["t0"] * 60, unit="s") + pd.Timedelta(days=a["first"] // 1440 + 90), "2021-12-31")
    for th in (0, 20e-4):
        k = sim.walk(a, O, th); k = k[k.em >= 0]; I, V, W = [], [], []
        for q in k.itertuples():
            v = np.diff(np.concatenate([[q.ep], a["c"][q.em:q.xm], [q.xp]])) / q.ep * q.size; v[0] -= q.size * (sim.MAKER if q.ek else sim.MARKET); v[-1] -= q.size * (sim.MAKER if q.xk else sim.MARKET) * q.xp / q.ep; I.append(np.arange(q.em, q.xm + 1) + a["t0"]); V.append(v); W.append(np.full(len(v), q.size))
        out[th] = pd.DataFrame({"v": np.concatenate(V), "w": np.concatenate(W)}, index=np.concatenate(I)).groupby(level=0).sum() if V else None
    return out, live
if __name__ == "__main__":
    M = pd.read_pickle(T.F); M = M.loc[:, M.any()]; res = {}
    for name, J in (("our coins", [(c, None) for c in T.OURS]), ("most traded at the time", [(c, M[c]) for c in M.columns])):
        with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, J))
        n = M.sum(axis=1) if name != "our coins" else pd.concat([pd.Series(1, index=l) for _, l in R]).groupby(level=0).sum()
        for th in (0, 20e-4):
            x = pd.concat([o[th] for o, _ in R if o[th] is not None]).groupby(level=0).sum(); day = pd.to_datetime(x.index // 1440 * 1440 * 60, unit="s"); x = x.div(n.reindex(day).to_numpy(), axis=0); x.index = pd.to_datetime(x.index * 60, unit="s"); x = x[T.A:] if name != "our coins" else x
            if len(x[x.v.isna()]): raise SystemExit("a day without its number of coins")
            at = lambda m: {"worst hour %": round(100 * m * float(x.v.rolling("60min").sum().min()), 1), "worst day %": round(100 * m * float(x.v.rolling("1440min").sum().min()), 1), "worst fall %": round(100 * fast.fall(x.v.to_numpy(), m), 1), "most money at work, times the account": round(m * float(x.w.max()), 2)}
            lo, hi = 0., 100.
            for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if fast.fall(x.v.to_numpy(), m) < .2 else (lo, m)
            yrs = (pd.Timestamp("2021-12-31") - x.index[0]).days / 365; g = 100 * (np.exp(np.log(np.maximum(1 + x.v * lo, 1e-6)).sum() / yrs) - 1)
            res[f"{name}, {'a tick' if th == 0 else '20 bps'}"] = {"size 1": at(1), "size 10": at(10), "worst hour ends": str(x.v.rolling("60min").sum().idxmin()), "worst day ends": str(x.v.rolling("1440min").sum().idxmin()), "size for a 20 % worst fall": round(lo, 2), "a year there %": round(float(g), 1), "most money at work there, times the account": round(lo * float(x.w.max()), 2)}
    for k, v in res.items(): print(k, v)
    (sim.HERE / "size.json").write_text(json.dumps(res, indent=1) + "\n")
