def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for c in bars:
        for w in bars[c]:
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            d = days[c][w].copy(); d["day"] = pd.to_datetime(d["day"]).dt.floor("D")
            d = d.set_index("day")
            d["reg"] = (last["regime_trend"] + " " + last["regime_agitation"]).reindex(d.index)
            d["pos"] = last["postRebalance_current_allocation"].reindex(d.index)
            d["prevreg"] = d["reg"].shift(1); d["prevpos"] = d["pos"].shift(1)
            cl = d["close"]; r1 = cl.pct_change(); sd = r1.rolling(20).std()
            d["sd"] = sd
            d["z1"] = r1 / sd
            for k in [3, 5, 10, 20]:
                d[f"z{k}"] = (cl / cl.shift(k) - 1) / (sd * np.sqrt(k))
            for h in [3, 5, 10]:
                d[f"f{h}"] = cl.shift(-h) / cl - 1
            d["coin"] = c; d["win"] = w; d["year"] = d.index.year
            d["pos_i"] = np.arange(len(d))
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    # drift vs timing by window
    cm = D.groupby("coin")["coin_return"].mean(); D["cmean"] = D["coin"].map(cm)
    R = D[D["prevreg"] == "rising calm"].dropna(subset=["book_return"])
    R = R.assign(drift=R["prevpos"] * R["cmean"], timing=R["book_return"] - R["prevpos"] * R["cmean"],
                 lev_hold=R["prevpos"] * R["coin_return"])
    out["timing_by_window"] = R.groupby("win").agg(n=("timing", "size"), book_sum=("book_return", "sum"),
        drift_sum=("drift", "sum"), timing_sum=("timing", "sum"), mean_pos=("prevpos", "mean"))
    daily = R.groupby("day").agg(book=("book_return", "mean"))
    s = daily["book"].sort_values(ascending=False)
    out["book_concentration"] = pd.Series({"total_mean_bps": s.mean()*1e4,
        "mean_without_top10_days_bps": s.iloc[10:].mean()*1e4,
        "mean_without_top20_days_bps": s.iloc[20:].mean()*1e4,
        "share_pos_days": (s > 0).mean(),
        "corr_book_vs_coinret": R[["book_return", "coin_return"]].corr().iloc[0, 1]})
    # per horizon/lookback: day-clustered slope of excess on zk, rising calm, non-overlapping grid
    res = []
    for h in [3, 5, 10]:
        allm = D[D["pos_i"] % h == 0].groupby("coin")[f"f{h}"].mean()
        for k in [1, 3, 5, 10, 20]:
            g = D[(D["reg"] == "rising calm") & (D["pos_i"] % h == 0)].dropna(subset=[f"z{k}", f"f{h}"])
            ex = g[f"f{h}"] - g["coin"].map(allm)
            x = g[f"z{k}"]
            X = np.column_stack([np.ones(len(x)), x.values]); y = ex.values
            beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
            XtXi = np.linalg.inv(X.T @ X)
            gid = g["day"].values
            S = np.zeros((2, 2))
            for dd in np.unique(gid):
                m = gid == dd; u = (X[m] * e[m][:, None]).sum(0); S += np.outer(u, u)
            G = len(np.unique(gid)); V = XtXi @ S @ XtXi * G / (G - 1)
            pos = x > 0
            sl2 = stats.linregress(x[pos], ex[pos]) if pos.sum() > 5 else None
            res.append({"h": h, "k": k, "n": len(g), "days": G, "slope_pct": beta[1]*100,
                        "t_clust": beta[1]/np.sqrt(V[1, 1]),
                        "t_slope_pos_only": (sl2.slope/sl2.stderr) if sl2 else np.nan,
                        "ex_top_third_pct": ex[x >= x.quantile(2/3)].mean()*100,
                        "ex_bottom_third_pct": ex[x <= x.quantile(1/3)].mean()*100})
    out["slopes"] = pd.DataFrame(res)
    # by window, h=5 k=5 slope sign
    allm = D[D["pos_i"] % 5 == 0].groupby("coin")["f5"].mean()
    g = D[(D["reg"] == "rising calm") & (D["pos_i"] % 5 == 0)].dropna(subset=["z5", "f5"])
    g = g.assign(ex=g["f5"] - g["coin"].map(allm))
    out["h5k5_by_year"] = g.groupby("year").apply(lambda q: pd.Series({"n": len(q),
        "corr": q["z5"].corr(q["ex"]) if len(q) > 3 else np.nan,
        "ex_hi_pct": q.loc[q["z5"] > q["z5"].median(), "ex"].mean()*100,
        "ex_lo_pct": q.loc[q["z5"] <= q["z5"].median(), "ex"].mean()*100}))
    out["h5k5_by_coin"] = g.groupby("coin").apply(lambda q: pd.Series({"n": len(q),
        "corr": q["z5"].corr(q["ex"]) if len(q) > 3 else np.nan}))
    return out
