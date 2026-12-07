def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"]; h = b["high"]; l = b["low"]
            rr = (h - l) / c
            b["mrr30"] = rr.rolling(30, min_periods=15).mean()
            b["s1"] = c.pct_change(1) / b["mrr30"]
            b["s3"] = c.pct_change(3) / b["mrr30"]
            b["s5"] = c.pct_change(5) / b["mrr30"]
            b["dhigh20"] = c / h.rolling(20, min_periods=10).max() - 1
            b["dhigh60"] = c / h.rolling(60, min_periods=30).max() - 1
            b["clv"] = ((c - l) / (h - l)).where(h > l)
            for k in [1, 3, 5, 10]:
                b[f"fwd{k}"] = c.shift(-k) / c - 1
            b["i"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w; b["wn"] = int(str(w).lstrip("w"))
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["day"] = b["ts"].dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    def clus_t(d, col):
        x = d[col] - d[col].mean()
        s = x.groupby(d["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / len(d)
        return d[col].mean() / se, G
    res = {}
    for k in [1, 3, 5, 10]:
        grid = df[(df["i"] % k == 0) & df[f"fwd{k}"].notna()]
        drift = grid.groupby("coin")[f"fwd{k}"].mean()
        df[f"ex{k}"] = df[f"fwd{k}"] - df["coin"].map(drift)
        G = df[(df["i"] % k == 0) & df["ra"] & df[f"ex{k}"].notna()].copy()
        for col in ["s1", "s3", "s5", "dhigh20", "dhigh60"]:
            d = G[G[col].notna()].copy()
            q = d[col].quantile(0.8)
            top = d[d[col] >= q]; rest = d[d[col] < q]
            t, nd = clus_t(top, f"ex{k}")
            rho, p = stats.spearmanr(d[col], d[f"ex{k}"])
            res[(k, col)] = dict(n_top=len(top), days=nd, top_mean=top[f"ex{k}"].mean(), top_t_clus=t,
                                 rest_mean=rest[f"ex{k}"].mean(), welch=stats.ttest_ind(top[f"ex{k}"], rest[f"ex{k}"], equal_var=False).statistic,
                                 rho=rho, p=p)
    out["top quintile by horizon and signal"] = pd.DataFrame(res).T.round(4)
    # robustness of s1, s3, dhigh20 top at 3d by window halves and by year
    G = df[(df["i"] % 3 == 0) & df["ra"] & df["ex3"].notna()].copy()
    G["year"] = G["ts"].dt.year
    for col in ["s1", "s3", "dhigh20"]:
        d = G[G[col].notna()].copy()
        d["top"] = d[col] >= d[col].quantile(0.8)
        r = d[d["top"]].groupby("year")["ex3"].agg(["size", "mean"])
        r["rest_mean"] = d[~d["top"]].groupby("year")["ex3"].mean()
        out["by year top " + col] = r.round(4)
        r2 = d[d["top"]].groupby("coin")["ex3"].agg(["size", "mean"])
        out["by coin top " + col] = r2.round(4)
    # joint: s3 top half x dhigh20 top half
    d = G.dropna(subset=["s3", "dhigh20"]).copy()
    d["s3h"] = d["s3"] >= d["s3"].median(); d["dhh"] = d["dhigh20"] >= d["dhigh20"].median()
    r = d.groupby(["s3h", "dhh"])["ex3"].agg(["size", "mean", "std"]); r["t"] = r["mean"] / (r["std"] / np.sqrt(r["size"]))
    out["s3 x near-high"] = r.round(4)
    # big single day: clv split among top s1
    d = G.dropna(subset=["s1", "clv"]).copy()
    d = d[d["s1"] >= d["s1"].quantile(0.8)]
    d["clvh"] = d["clv"] >= 0.7
    r = d.groupby("clvh")["ex3"].agg(["size", "mean", "std"]); r["t"] = r["mean"] / (r["std"] / np.sqrt(r["size"]))
    out["top s1 by close location"] = r.round(4)
    # Book's largest days: preceding s3 and position
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            dd = dd.copy(); dd["coin"] = coin; days.append(dd)
    D = pd.concat(days, ignore_index=True).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    out["book nonzero days"] = pd.Series({"n": len(D), "mean": D.book_return.mean(),
        "share top10 days of sum": D.book_return.nlargest(10).sum() / D.book_return.sum(),
        "share worst10 of sum": D.book_return.nsmallest(10).sum() / D.book_return.sum()}).round(4)
    return out
