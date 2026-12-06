def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c / c.shift(1) - 1
            sd = r1.rolling(30, min_periods=20).std()
            rng = (b["high"] - b["low"]).astype(float)
            cl = ((c - b["low"]) / rng.replace(0, np.nan))
            r5p = c / c.shift(5) - 1
            ts = pd.to_datetime(b["timestamp"])
            for h in [1, 2, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(len(b)) % h) == 0
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd, "r1": r1, "z": r1 / sd,
                                  "cl": cl, "r5p": r5p, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                                  "year": ts.dt.year, "day": ts.dt.floor("D")})[grid]
                rows.append(d)
    A = pd.concat(rows).dropna(subset=["fwd", "z"])
    drift = A.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    A = A.join(drift, on=["coin", "h"])
    A["ex"] = A["fwd"] - A["drift"]
    A["fa"] = (A["trend"] == "falling") & (A["agit"] == "agitated")
    out = {}
    def tday(s, days):
        g = s.groupby(days).sum()
        n = len(g)
        return s.mean(), (g.mean() / (g.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan), n
    res = []
    for h in [1, 2, 3, 5, 10]:
        for reg, m in [("FA", True), ("other", False)]:
            S = A[(A.h == h) & (A.fa == m) & (A.z < 0)]
            if len(S) < 10: continue
            sl, ic, rr, p, se = stats.linregress(-S["z"], S["ex"])
            mu, t, n = tday(S["ex"], S["day"])
            big = S[S.z < -1.5]
            mub, tb, nb = tday(big["ex"], big["day"]) if len(big) > 5 else (np.nan, np.nan, 0)
            res.append(dict(h=h, reg=reg, n=len(S), slope=sl, slope_t=sl / se, mean_ex=mu, t_day=t,
                            n_big=len(big), big_mean=mub, big_t=tb))
    out["by_h_regime_downdays"] = pd.DataFrame(res)
    F = A[A.fa]
    q = F[F.h == 1].copy()
    q["zbin"] = pd.cut(q["z"], [-99, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 99])
    out["FA_h1_by_z"] = q.groupby("zbin", observed=True)["ex"].agg(["count", "mean", "std"])
    q3 = F[F.h == 3].copy()
    q3["zbin"] = pd.cut(q3["z"], [-99, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 99])
    out["FA_h3_by_z"] = q3.groupby("zbin", observed=True)["ex"].agg(["count", "mean", "std"])
    dd = F[(F.h == 1) & (F.z < 0)]
    out["FA_h1_down_by_coin"] = dd.groupby("coin")["ex"].agg(["count", "mean"]).assign(
        corr=dd.groupby("coin").apply(lambda g: np.corrcoef(-g.z, g.ex)[0, 1]))
    out["FA_h1_down_by_year"] = dd.groupby("year")["ex"].agg(["count", "mean"]).assign(
        corr=dd.groupby("year").apply(lambda g: np.corrcoef(-g.z, g.ex)[0, 1] if len(g) > 3 else np.nan))
    dd = dd.copy()
    dd["clbin"] = pd.cut(dd["cl"], [0, 0.25, 0.5, 1.0], include_lowest=True)
    dd["big"] = dd.z < -1.5
    out["FA_h1_down_by_closeloc_big"] = dd.groupby(["clbin", "big"], observed=True)["ex"].agg(["count", "mean"])
    dd["r5bin"] = pd.qcut(dd["r5p"], 4)
    out["FA_h1_down_by_5dret"] = dd.groupby(["r5bin", "big"], observed=True)["ex"].agg(["count", "mean"])
    out["FA_share_bars"] = float(A[A.h == 1].fa.mean())
    return out
