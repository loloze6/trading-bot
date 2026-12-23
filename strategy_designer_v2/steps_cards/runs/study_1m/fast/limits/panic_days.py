"""Is the candidate the crowd's panic seen twice? And how far does the price run through a waiting order in a panic? (measures, no choice, no variant; days 2018-08-26 to 2021, members of the time)
  STUDY_CACHE=DIR VENV_PYTHON limits/panic_days.py
Panic (crowd/minutes.py `worst`): over 4 hours the average coin fell at least 3 of its own usual swings; read here on hourly closes of the members' coins; "in a panic" = the order's hour, or one of the 4 before or the 1 after, is one.
Shown: share of the candidate's fills, and of its gain, in a panic; the same trades outside; how many panic days it fills on; and for each group how far the price goes beyond the limit within 5, 15 and 60 minutes and at worst before the exit.
Written before: seen twice if more than half of the gain comes from panics.
Why this can't leak: measures on finished trades."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim, book, c_falls, at_the_time as T
def one(c):
    a = T.load(c, 0); B = sim.bars(a); hour = pd.to_datetime((B["i"] + 1 + a["t0"]) * 60, unit="s"); C = pd.Series(B["c"], index=hour, name=c).where(B["i"] >= a["first"]); O = c_falls.rule(a, *c_falls.V["k4 half"]); d = pd.to_datetime((O.i // 1440 * 1440 + a["t0"]) * 60, unit="s"); O = O[M[c].reindex(d).fillna(False).to_numpy(bool)]; k = sim.walk(a, O); k = k[k.em >= 0].copy()
    k["hour"] = pd.to_datetime((k.i + 1 + a["t0"]) * 60, unit="s"); k["coin"] = c; k["net"] = (k.g - k.fee) * k["size"]
    for n in (0, 5, 15, 60): k[f"in {n} min"] = [1e4 * (1 - a["l"][m:m + n + 1].min() / p) for m, p in zip(k.em, k.ep)]
    k["before the exit"] = [1e4 * (1 - a["l"][m:x + 1].min() / p) for m, x, p in zip(k.em, k.xm, k.ep)]; return C, k
if __name__ == "__main__":
    M = pd.read_pickle(T.F); M = M.loc[:, M.any()]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, M.columns))
    C = pd.concat([c for c, _ in R], axis=1).asfreq("h"); mem = M.reindex(C.index.normalize()).set_axis(C.index).fillna(False).astype(bool); K = pd.concat([k for _, k in R]); K = K[K.hour >= T.A]; m = np.log(C).diff().where(mem).mean(axis=1); e = m.rolling(4).sum() / (m.rolling(720, min_periods=480).std() * 2) <= -3; e = e[T.A:]
    near = e.rolling(5, min_periods=1).max().astype(bool) | e.shift(-1).fillna(False).astype(bool); p = near.reindex(K.hour).fillna(False).to_numpy(bool); out = {"hours of panic": int(e.sum()), "days with a panic": int(e.resample("D").max().sum()), "of these, days the candidate fills on": int(e.resample("D").max()[lambda x: x].index.isin(K.hour.dt.normalize()).sum()), "days the candidate fills on": int(K.hour.dt.normalize().nunique()), "share of its fills in a panic %": round(100 * float(p.mean())), "share of its gain in a panic %": round(100 * float(K.net[p].sum() / K.net.sum()))}
    for n, g in (("in a panic", K[p]), ("outside", K[~p])): x = g.net.groupby(g.hour.dt.normalize()).sum(); out[n] = {"fills": len(g), "after costs, bps": book.bps(g.net.sum() / g["size"].sum()), "right": round(100 * float((g.g > 0).mean())), "t by day": round(float(x.mean() / x.std() * len(x) ** .5), 2)} | {f"beyond the limit {q}, bps: middle, 1 in 10, 1 in 100": [round(float(g[q].quantile(z))) for z in (.5, .9, .99)] for q in ("in 0 min", "in 5 min", "in 15 min", "in 60 min", "before the exit")}
    print(json.dumps(out, indent=1)); (sim.HERE / "panic_days.json").write_text(json.dumps(out, indent=1) + "\n")
