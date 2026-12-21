def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float).values
            n = len(b)
            for t in range(3, n):
                own3 = c[t]/c[t-3]-1
                prev = O[t-3]; cur = O[t]
                ok = ~np.isnan(prev) & ~np.isnan(cur)
                if ok.sum() < 3: continue
                fs = np.mean((cur[ok]/prev[ok]-1) < 0)
                mk3 = np.mean(cur[ok]/prev[ok]-1)
                r = {"coin": coin, "w": w, "pos": t, "own3": own3, "fs": fs, "mk3": mk3,
                     "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                     "year": pd.Timestamp(b["timestamp"].iloc[t]).year}
                for h in (1, 3, 5, 10):
                    r[f"f{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                    if t+h < n:
                        fo = O[t+h]
                        ok2 = ok & ~np.isnan(fo)
                        r[f"m{h}"] = np.mean(fo[ok2]/cur[ok2]-1) if ok2.sum() else np.nan
                    else: r[f"m{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    for h in (1, 3, 5, 10):
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        g["rel"] = g[f"f{h}"] - g[f"m{h}"]
        g["own"] = np.where(g["own3"] < 0, "own_down", "own_up")
        g["fsb"] = pd.cut(g["fs"], [-0.01, 0.2, 0.5, 0.8, 1.0], labels=["<=.2", ".2-.5", ".5-.8", ">.8"])
        def agg(x):
            x = x.dropna(subset=["u"])
            tt = stats.ttest_1samp(x["u"], 0).statistic if len(x) > 2 else np.nan
            tr = stats.ttest_1samp(x["rel"].dropna(), 0).statistic if len(x) > 2 else np.nan
            return pd.Series({"n": len(x), "mean_u%": 100*x["u"].mean(), "t_u": tt,
                              "mean_rel%": 100*x["rel"].mean(), "t_rel": tr})
        out[f"h{h}_own_x_share"] = g.groupby(["own", "fsb"], observed=True).apply(agg)
        if h == 5:
            sit = g[(g["own3"] < 0) & (g["fs"] > 0.5)]
            out["h5_sit_by_trend"] = sit.groupby("trend").apply(agg)
            out["h5_sit_by_agit"] = sit.groupby("agit").apply(agg)
            out["h5_sit_by_year"] = sit.groupby("year").apply(agg)
            out["h5_sit_by_coin"] = sit.groupby("coin").apply(agg)
            sit2 = sit.copy()
            sit2["mk3q"] = pd.qcut(sit2["mk3"], 4, labels=False)
            out["h5_sit_by_market3_quartile"] = sit2.groupby("mk3q").apply(agg)
            sit2["ownq"] = pd.qcut(sit2["own3"], 4, labels=False)
            out["h5_sit_by_own3_quartile"] = sit2.groupby("ownq").apply(agg)
    return out
