def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            run = np.zeros(n); k = 0
            for i, v in enumerate(fa):
                k = k + 1 if v else 0; run[i] = k
            dd = c / c.cummax() - 1
            for H in (3, 5, 10):
                idx = np.arange(0, n - H, H)
                fwd = (c.shift(-H) / c - 1).values
                for i in idx:
                    rows.append([coin, w, H, i, fwd[i], fa[i], run[i],
                                 b["debug_info.components.agit_age.last_history_value"].iloc[i] if "debug_info.components.agit_age.last_history_value" in b else np.nan,
                                 dd.iloc[i], c.pct_change(20).iloc[i]])
    df = pd.DataFrame(rows, columns=["coin", "win", "H", "i", "fwd", "fa", "run", "age", "dd", "r20"])
    res = []
    for H in (3, 5, 10):
        d = df[df["H"] == H].dropna(subset=["fwd"])
        drift = d["fwd"].mean()
        d = d.assign(ex=d["fwd"] - drift)
        g = d[d["fa"]]
        out[f"H{H}_drift_vs_fa"] = pd.Series({"drift_all": drift, "n_fa": len(g), "mean_ex_fa": g["ex"].mean(),
                                              "t_fa": stats.ttest_1samp(g["ex"], 0).statistic})
        for ft in ["run", "age", "dd", "r20"]:
            s = g[[ft, "ex"]].dropna()
            if len(s) < 15: continue
            sl = stats.linregress(s[ft], s["ex"])
            q = pd.qcut(s[ft].rank(method="first"), 3, labels=False)
            res.append([H, ft, len(s), sl.slope, sl.slope / sl.stderr, s["ex"][q == 0].mean(), s["ex"][q == 1].mean(), s["ex"][q == 2].mean()])
    out["slopes"] = pd.DataFrame(res, columns=["H", "feat", "n", "slope", "t", "lo", "mid", "hi"])
    # run buckets at H=5
    g5 = df[(df["H"] == 5) & df["fa"]].dropna(subset=["fwd"])
    g5 = g5.assign(rb=pd.cut(g5["run"], [0, 10, 25, 50, 400]))
    out["run_bucket_H5"] = g5.groupby("rb", observed=True)["fwd"].agg(["count", "mean", "std"])
    # book's daily returns in regime: largest gains/losses context
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            d = d.copy(); d["fa_prev"] = np.r_[False, fa[:-1]] if len(fa) == len(d) else False
            dl.append(d.assign(win=w))
    D = pd.concat(dl)
    Dr = D[D["fa_prev"]].dropna(subset=["book_return"])
    out["book_regime_days"] = pd.Series({"n": len(Dr), "mean": Dr["book_return"].mean(),
                                         "t": stats.ttest_1samp(Dr["book_return"], 0).statistic,
                                         "share_from_top5": Dr["book_return"].nlargest(5).sum() / Dr["book_return"].sum()})
    out["book_by_window"] = Dr.groupby("win")["book_return"].agg(["count", "mean"])
    return out
