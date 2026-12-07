def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [1, 3, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            s = pd.Series(c)
            k = np.full(n, np.nan)
            for t in range(29, n):
                seg = c[t-29:t+1]
                k[t] = 29 - np.where(seg == seg.min())[0][-1]
            low30 = s.rolling(30, min_periods=30).min()
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            idx = np.arange(n)
            d = pd.DataFrame({"coin": coin, "win": w, "i": idx, "k": k,
                              "dist": (s / low30 - 1).values, "fa": fa,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values})
            for h in H:
                d[f"f{h}"] = s.shift(-h).values / c - 1
                d[f"g{h}"] = (idx % h == 0)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in H:
        m = D[D[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(m)
    F = D[D.fa & D.k.notna()].copy()
    F["near"] = 1.0 / (1.0 + F["k"])
    F["lk"] = np.log1p(F["k"])
    res = []
    for h in H:
        g = F[F[f"g{h}"]].dropna(subset=[f"x{h}"])
        for var in ["near", "lk", "dist"]:
            sl = stats.linregress(g[var], g[f"x{h}"])
            res.append({"h": h, "var": var, "n": len(g), "slope": sl.slope, "t": sl.slope / sl.stderr})
        X = np.column_stack([np.ones(len(g)), g["near"], g["dist"]])
        beta, *_ = np.linalg.lstsq(X, g[f"x{h}"].values, rcond=None)
        r = g[f"x{h}"].values - X @ beta
        se = np.sqrt(np.diag(r @ r / (len(g) - 3) * np.linalg.inv(X.T @ X)))
        res.append({"h": h, "var": "near|dist joint", "n": len(g), "slope": beta[1], "t": beta[1] / se[1]})
        res.append({"h": h, "var": "dist|near joint", "n": len(g), "slope": beta[2], "t": beta[2] / se[2]})
    out["grading_tests"] = pd.DataFrame(res)
    # k<=2 vs k>2, Welch, per horizon, plus day-clustered mean t for near group
    wl = []
    for h in H:
        g = F[F[f"g{h}"]].dropna(subset=[f"x{h}"])
        a = g[g.k <= 2][f"x{h}"]; bb = g[g.k > 2][f"x{h}"]
        tt = stats.ttest_ind(a, bb, equal_var=False)
        dd = g[g.k <= 2].groupby("day")[f"x{h}"].sum()
        tday = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 1 else np.nan
        wl.append({"h": h, "n_near": len(a), "mean_near": a.mean(), "n_far": len(bb), "mean_far": bb.mean(),
                   "welch_t": tt.statistic, "near_days": len(dd), "near_t_day": tday})
    out["near_low_vs_rest"] = pd.DataFrame(wl)
    # per coin / per window / per year of near-low slope at 5d
    g = F[F["g5"]].dropna(subset=["x5"])
    for key in ["coin", "win", "year"]:
        pr = []
        for kv, gg in g.groupby(key):
            if len(gg) >= 6:
                sl = stats.linregress(gg["near"], gg["x5"])
                pr.append({key: kv, "n": len(gg), "slope_near": sl.slope, "t": sl.slope / sl.stderr,
                           "mean_x5_k<=2": gg[gg.k <= 2]["x5"].mean(), "mean_x5_k>2": gg[gg.k > 2]["x5"].mean()})
        out[f"near_by_{key}_5d"] = pd.DataFrame(pr)
    # all-regime comparison: near slope outside FA, 5d
    G = D[(~D.fa) & D.k.notna() & D["g5"]].dropna(subset=["x5"]).copy()
    G["near"] = 1 / (1 + G["k"])
    sl = stats.linregress(G["near"], G["x5"])
    out["outside_FA_near_5d"] = pd.DataFrame([{"n": len(G), "slope": sl.slope, "t": sl.slope / sl.stderr}])
    return out
