def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    hold = {}; hold20 = {}
    for coin, wins in data["bars"].items():
        r10 = []; r20 = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(b) - H, H):
                r10.append(c[i + H] / c[i] - 1)
            for i in range(0, len(b) - 20, 20):
                r20.append(c[i + 20] / c[i] - 1)
        hold[coin] = np.mean(r10); hold20[coin] = np.mean(r20) if r20 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            lr = c.pct_change()
            sd30 = lr.rolling(30, min_periods=20).std()
            b["s5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            b["s10"] = (c / c.shift(10) - 1) / (sd30 * np.sqrt(10))
            b["s20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            b["s40"] = (c / c.shift(40) - 1) / (sd30 * np.sqrt(40))
            hi = c.rolling(20, min_periods=15).max(); lo = c.rolling(20, min_periods=15).min()
            b["rpos20"] = (c - lo) / (hi - lo)
            b["dd20"] = (c / hi - 1) / sd30
            b["ma50"] = (c / c.rolling(50, min_periods=40).mean() - 1) / sd30
            b["f10"] = c.shift(-H) / c - 1
            b["f20"] = c.shift(-20) / c - 1
            b["ex10s"] = -(b["f10"] - hold[coin])
            b["ex20s"] = -(b["f20"] - hold20[coin])
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    cc = d[d["cc"]].copy()
    out = {}
    feats = ["s5", "s10", "s20", "s40", "rpos20", "dd20", "ma50"]
    # all 10 grid offsets: spearman, and top-minus-bottom half difference (low value half minus high value half)
    res = []
    for f in feats:
        rhos = []; diffs = []; ns = []
        for off in range(H):
            x = cc[(cc["pos"] % H) == off].dropna(subset=[f, "ex10s"])
            if len(x) < 10: continue
            rhos.append(stats.spearmanr(x[f], x["ex10s"])[0])
            med = x[f].median()
            diffs.append(x.loc[x[f] <= med, "ex10s"].mean() - x.loc[x[f] > med, "ex10s"].mean())
            ns.append(len(x))
        res.append({"feat": f, "mean_rho": np.mean(rhos), "share_rho_neg": np.mean(np.array(rhos) < 0),
                    "mean_lowhalf_minus_highhalf": np.mean(diffs), "share_diff_pos": np.mean(np.array(diffs) > 0),
                    "mean_n": np.mean(ns)})
    out["offsets_cc_10d"] = pd.DataFrame(res)
    # day-clustered slope of ex10s on -s20 (grid 0), and ex20s on 20-day grid
    def clus(x, f, y):
        x = x.dropna(subset=[f, y]).copy()
        z = -(x[f] - x[f].mean()) / x[f].std()
        yy = x[y] - x[y].mean()
        beta = (z * yy).sum() / (z * z).sum()
        u = z * (yy - beta * z)
        s = u.groupby(x["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (z * z).sum()
        return beta, beta / se, len(x), x["day"].nunique()
    res = []
    for f in feats:
        g10 = cc[(cc["pos"] % H) == 0]
        g20 = cc[(cc["pos"] % 20) == 0]
        b1, t1, n1, d1 = clus(g10, f, "ex10s")
        b2, t2, n2, d2 = clus(g20, f, "ex20s")
        res.append({"feat": f, "beta10_per_sd_fall": b1, "t10": t1, "n10": n1, "days10": d1,
                    "beta20": b2, "t20": t2, "n20": n2})
    out["clustered_slopes_cc"] = pd.DataFrame(res)
    # mean short excess by s20 tercile, all cc bars (overlapping, descriptive) and by year
    x = cc.dropna(subset=["s20", "ex10s"]).copy()
    x["t3"] = pd.qcut(x["s20"], 3, labels=["deep_fall", "mid", "high"])
    out["cc_s20_terciles_allbars"] = x.groupby("t3")["ex10s"].agg(["mean", "count"])
    out["cc_s20_by_year"] = x.groupby(["yr", "t3"])["ex10s"].mean().unstack()
    out["cc_s20_by_coin"] = x.groupby(["coin", "t3"])["ex10s"].mean().unstack()
    # book's own forecast vs s20 overlap
    y = cc.dropna(subset=["s20"])
    fc = y["debug_info.components.scaled_fall.post_pipeline_value"].astype(float)
    out["corr_fc_s20"] = pd.Series({"spearman_fc_s5": stats.spearmanr(fc, y["s5"], nan_policy="omit")[0],
                                    "spearman_fc_s20": stats.spearmanr(fc, y["s20"], nan_policy="omit")[0]})
    return out
