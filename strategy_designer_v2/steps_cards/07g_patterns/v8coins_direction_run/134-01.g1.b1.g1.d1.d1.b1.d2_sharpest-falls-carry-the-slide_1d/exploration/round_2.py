def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20).std()
            z = r / vol
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "z": z, "zlag2": z.shift(2),
                               "slide_z": (c / c.shift(2) - 1) / vol.shift(2),
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "day": ts.dt.floor("D"), "wd": ts.dt.weekday, "yr": ts.dt.year,
                               "f1": c.shift(-1) / c - 1})
            for h in (10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    dr = {h: D[D["pos"] % h == 0].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean() for h in (10, 20)}
    def clus_t(E, col):
        s = E.groupby("day")[col].sum(); n = E.groupby("day")[col].count()
        m = E[col].mean()
        dev = (E[col] - m).groupby(E["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(E)
        return len(E), E["day"].nunique(), m, m / se if se > 0 else np.nan
    # sharp moves on the day itself (z at t), first per cell, by trend x agit and sign
    for h in (10, 20):
        res = {}
        for sign, cond in (("fall", D["z"] <= -2), ("rise", D["z"] >= 2)):
            E = D[cond].dropna(subset=[f"f{h}"]).copy()
            E["cell"] = E["pos"] // h
            E = E.drop_duplicates(["coin", "w", "cell"])
            E["ex"] = E[f"f{h}"] - E["coin"].map(dr[h])
            for key, g in E.groupby(["agit", "trend"]):
                if len(g) >= 5:
                    res[(sign,) + key] = clus_t(g, "ex")
            for key, g in E.groupby("agit"):
                if len(g) >= 5:
                    res[(sign, key, "ALL")] = clus_t(g, "ex")
        out[f"sharp day0 h{h} (n, days, mean ex, t)"] = pd.DataFrame(res, index=["n", "days", "mean", "t"]).T.round(4)
    # calm sharp falls: graded by sharpness and by slide depth, by year
    E = D[(D["z"] <= -2) & (D["agit"] == "calm")].dropna(subset=["f20"]).copy()
    E["cell"] = E["pos"] // 20
    E = E.drop_duplicates(["coin", "w", "cell"])
    E["ex"] = E["f20"] - E["coin"].map(dr[20])
    rr = stats.spearmanr(-E["z"], E["ex"])
    out["calm fall day0 h20: spearman(-z, ex)"] = f"n {len(E)} rho {rr.correlation:.3f} p {rr.pvalue:.3f}"
    E["sq"] = pd.qcut(E["z"], 3, labels=["sharpest", "mid", "mildest"])
    out["calm fall day0 h20 by sharpness tercile"] = E.groupby("sq")["ex"].agg(["count", "mean", "median"])
    out["calm fall day0 h20 by year"] = E.groupby("yr")["ex"].agg(["count", "mean"])
    out["calm fall day0 h20 by coin"] = E.groupby("coin")["ex"].agg(["count", "mean"])
    out["calm fall day0 h20 share below drift"] = float((E["ex"] < 0).mean())
    # lag-2 situation in calm: graded by slide depth
    F = D[(D["zlag2"] <= -2) & (D["agit"] == "calm")].dropna(subset=["f20", "slide_z"]).copy()
    F["cell"] = F["pos"] // 20
    F = F.drop_duplicates(["coin", "w", "cell"])
    F["ex"] = F["f20"] - F["coin"].map(dr[20])
    rr = stats.spearmanr(F["slide_z"], F["ex"])
    out["calm lag2 h20: spearman(slide_z, ex)"] = f"n {len(F)} rho {rr.correlation:.3f} p {rr.pvalue:.3f}"
    out["calm lag2 h20 cluster t all"] = str(tuple(np.round(clus_t(F, "ex"), 4)))
    # control: random calm grid bars
    G = D[(D["pos"] % 20 == 0) & (D["agit"] == "calm")].dropna(subset=["f20"]).copy()
    G["ex"] = G["f20"] - G["coin"].map(dr[20])
    out["calm grid control h20"] = str(tuple(np.round(clus_t(G, "ex"), 4)))
    # weekday, day-clustered (mean of coins per day)
    dd = D.dropna(subset=["f1"]).groupby(["day", "wd"])["f1"].mean().reset_index()
    out["weekday day-mean f1"] = dd.groupby("wd")["f1"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    dd2 = D.dropna(subset=["f1"]).groupby(["day", "wd", "agit"])["f1"].mean().reset_index()
    out["weekday x agit day-mean f1 t"] = dd2.groupby(["agit", "wd"])["f1"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    return out
