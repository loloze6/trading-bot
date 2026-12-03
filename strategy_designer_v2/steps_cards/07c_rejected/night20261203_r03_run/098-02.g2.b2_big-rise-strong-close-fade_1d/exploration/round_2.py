import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            rise = r1 / sd20.shift(1)
            rng = (d["high"] - d["low"]).astype(float)
            cloc = pd.Series(np.where(rng > 0, (c - d["low"]) / rng, np.nan))
            r5 = c.pct_change(5) / (sd20 * np.sqrt(5))
            rc = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            usd = {}
            for h in (1, 2, 3, 5, 7, 10):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(len(d)) % h) == 0
                for i in np.where(grid & fwd.notna().values)[0]:
                    rows.append(dict(coin=coin, w=w, h=h, fwd=fwd.iloc[i], rc=bool(rc.iloc[i]),
                                     rise=rise.iloc[i], cloc=cloc.iloc[i], r5=r5.iloc[i],
                                     ts=str(d["timestamp"].iloc[i])[:10], yr=str(d["timestamp"].iloc[i])[:4]))
    X = pd.DataFrame(rows)
    X["drift"] = X.groupby(["coin", "h"])["fwd"].transform("mean")
    X["usd"] = X.groupby(["coin", "h"])["fwd"].transform("std")
    X["ex"] = X["fwd"] - X["drift"]
    X["exs"] = X["ex"] / X["usd"]
    R = X[X.rc].dropna(subset=["rise", "cloc"]).copy()
    R["stretch"] = R["rise"].clip(lower=0) * R["cloc"]
    out = {}

    def tclus(v, by):
        g = pd.DataFrame({"v": v.values, "by": by.values}).groupby("by")["v"].sum()
        n = len(g)
        return g.mean() / (g.std() / np.sqrt(n)), n

    # slope of excess (in usual moves) on standardized predictors, day-clustered t (by summing x*e per day)
    res = []
    for h in (1, 2, 3, 5, 7, 10):
        S = R[R.h == h]
        for name, sub in (("all", S), ("upper half (rise>0, cloc>0.5)", S[(S.rise > 0) & (S.cloc > 0.5)]),
                          ("lower half (rise<0 or cloc<0.5)", S[(S.rise <= 0) | (S.cloc <= 0.5)])):
            for var in ("rise", "cloc", "stretch", "r5"):
                q = sub.dropna(subset=[var])
                if len(q) < 15: continue
                x = (q[var] - q[var].mean()) / q[var].std()
                prod = x * q["exs"]
                t, n = tclus(prod, q["ts"])
                res.append(dict(h=h, part=name, var=var, n=len(q), days=n, slope=prod.mean(), t=t))
    out["slope of excess (usual moves) on predictor, day-clustered"] = pd.DataFrame(res).round(3)

    # stretch top tercile vs rest, short-signed, by h
    res = []
    for h in (1, 2, 3, 5, 7):
        S = R[R.h == h]
        q = S["stretch"].quantile(2 / 3)
        top = S[S.stretch >= q]
        t, n = tclus(-top["ex"], top["ts"])
        res.append(dict(h=h, n=len(top), days=n, short_ex_bp=-top["ex"].mean() * 1e4, t=t))
    out["top stretch tercile, short-signed excess"] = pd.DataFrame(res).round(2)

    # h1 & h2 by coin for top-stretch
    for h in (1, 2):
        S = R[R.h == h]
        top = S[S.stretch >= S["stretch"].quantile(2 / 3)]
        out[f"h{h} top stretch by coin (short bp)"] = top.groupby("coin")["ex"].agg(n="size", short_bp=lambda v: -v.mean() * 1e4).round(1)
        out[f"h{h} top stretch by year (short bp)"] = top.groupby("yr")["ex"].agg(n="size", short_bp=lambda v: -v.mean() * 1e4).round(1)

    # all-regime comparison: big rise strong close at h2 outside rising calm
    O = X[~X.rc].dropna(subset=["rise", "cloc"])
    res = []
    for h in (1, 2, 5):
        S = O[O.h == h]
        case = S[(S.rise >= 1) & (S.cloc >= 0.75)]
        t, n = tclus(-case["ex"], case["ts"])
        res.append(dict(h=h, n=len(case), days=n, short_ex_bp=-case["ex"].mean() * 1e4, t=t))
    out["outside rising calm: big rise strong close, short-signed"] = pd.DataFrame(res).round(2)

    # high cloc with small/negative rise (close at high without big rise) in rc
    res = []
    for h in (1, 2, 3):
        S = R[R.h == h]
        for name, sub in (("cloc>=0.75 & rise<1", S[(S.cloc >= 0.75) & (S.rise < 1)]),
                          ("cloc>=0.75 & rise>=1", S[(S.cloc >= 0.75) & (S.rise >= 1)]),
                          ("rise>=1 & cloc<0.75", S[(S.cloc < 0.75) & (S.rise >= 1)])):
            t, n = tclus(-sub["ex"], sub["ts"])
            res.append(dict(h=h, part=name, n=len(sub), days=n, short_ex_bp=-sub["ex"].mean() * 1e4, t=t))
    out["rc subsets short-signed"] = pd.DataFrame(res).round(2)
    return out
