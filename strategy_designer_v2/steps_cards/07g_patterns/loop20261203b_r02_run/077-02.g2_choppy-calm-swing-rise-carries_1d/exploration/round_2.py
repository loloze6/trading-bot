def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            b["ssr14"] = (c / c.shift(14) - 1) / (vol30 * np.sqrt(14))
            b["ret30"] = c / c.shift(30) - 1
            b["r1z"] = r1 / vol30
            b["dd20"] = c / c.rolling(20, min_periods=10).max() - 1
            b["volchg"] = r1.rolling(10).std() / r1.rolling(60, min_periods=40).std()
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            # days since entering cc (within window)
            grp = (b["cc"] != b["cc"].shift()).cumsum()
            b["age"] = b.groupby(grp).cumcount()
            # trend state before choppy: last non-choppy trend
            lt = b["regime_trend"].where(b["regime_trend"].isin(["rising", "falling"])).ffill()
            b["prev_trend"] = lt.fillna("none")
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            for H in [1, 3]:
                b[f"fwd{H}"] = c.shift(-H) / c - 1
            b["coin"] = coin; b["win"] = w
            b["idx"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {H: B[B["idx"] % H == 0][f"fwd{H}"].mean() for H in [1, 3]}
    out["drift 1d, 3d (all bars, grid)"] = pd.Series(drift)
    C = B[B["cc"]].copy()
    for H in [1, 3]:
        g = C[(C["idx"] % H == 0)].dropna(subset=[f"fwd{H}"]).copy()
        g["u"] = g[f"fwd{H}"] - drift[H]
        res = {}
        for f in ["ssr14", "ret30", "r1z", "dd20", "volchg", "age"]:
            x = g.dropna(subset=[f])
            q = pd.qcut(x[f].rank(method="first"), 4, labels=False)
            m = x.groupby(q)["u"].mean()
            res[f] = list(np.round(m.values, 4)) + [round(stats.ttest_ind(x[q == 3]["u"], x[q == 0]["u"], equal_var=False).statistic, 2),
                     round(stats.spearmanr(x[f], x["u"]).correlation, 3), len(x)]
        out[f"H{H}: quartile mean u q1..q4, t q4-q1, spearman, n"] = pd.DataFrame(res).T
        out[f"H{H}: by prev_trend"] = g.groupby("prev_trend")["u"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    # book contribution on cc days
    C1 = C.dropna(subset=["fwd1"]).copy()
    C1["br"] = C1["pos"] * C1["fwd1"]
    out["book cc: sum br by window, n, inpos share"] = C1.groupby("win").agg(sumbr=("br", "sum"), n=("br", "size"), inpos=("pos", lambda s: (s > 0).mean()))
    out["book cc: sum br by coin"] = C1.groupby("coin").agg(sumbr=("br", "sum"), n=("br", "size"))
    s = C1["br"].sort_values()
    out["book cc: share of total from top 10 / bottom 10 coin-days, total"] = pd.Series({
        "total": s.sum(), "top10": s.tail(10).sum(), "bot10": s.head(10).sum(), "n": len(s)})
    # what preceded top gains: mean features on top 20 vs rest
    top = C1.loc[s.tail(20).index]; rest = C1.drop(s.tail(20).index)
    out["features: top20 gain days vs rest"] = pd.DataFrame({
        "top": top[["ssr14", "ret30", "r1z", "dd20", "volchg", "age"]].mean(),
        "rest_inpos": rest[rest["pos"] > 0][["ssr14", "ret30", "r1z", "dd20", "volchg", "age"]].mean()})
    out["book cc: br by pos>0 and ssr14 sign"] = C1[C1["pos"] > 0].groupby(np.sign(C1["ssr14"]))["fwd1"].agg(["mean", "count"])
    return out
