def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            idx = np.arange(0, n - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = (h - l)
            avgr = rng.shift(1).rolling(20).mean()
            lr = np.log(c).diff()
            vol20 = lr.rolling(20).std()
            f = pd.DataFrame({
                "lshadow": (np.minimum(o, c) - l) / avgr,
                "ushadow": (h - np.maximum(o, c)) / avgr,
                "cloc": (c - l) / rng.replace(0, np.nan),
                "r1": lr / vol20,
                "r5": np.log(c / c.shift(5)) / (vol20 * np.sqrt(5)),
                "r20": np.log(c / c.shift(20)) / (vol20 * np.sqrt(20)),
                "dist_low20": (c - l.shift(1).rolling(20).min()) / avgr,
                "dist_high20": (h.shift(1).rolling(20).max() - c) / avgr,
                "range_rel": rng / avgr,
                "vol_rel": b["volume"] / b["volume"].shift(1).rolling(20).mean(),
                "volz": vol20 / lr.rolling(90).std(),
            })
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["fwd"] = c.shift(-H) / c - 1 - drift[coin]
            f["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            f["grid"] = (np.arange(len(b)) % H == 0)
            f["coin"] = coin; f["win"] = w
            f["pos"] = b["postRebalance_current_allocation"]
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    g = d[d["ca"] & d["grid"]].dropna(subset=["fwd"])
    out = {}
    out["n_grid_ca"] = len(g)
    out["mean_excess_ca"] = g["fwd"].mean()
    out["t_ca"] = stats.ttest_1samp(g["fwd"], 0).statistic
    feats = ["lshadow","ushadow","cloc","r1","r5","r20","dist_low20","dist_high20","range_rel","vol_rel","volz"]
    res = []
    for ft in feats:
        x = g[[ft,"fwd"]].dropna()
        rho, p = stats.spearmanr(x[ft], x["fwd"])
        q = pd.qcut(x[ft], 5, labels=False, duplicates="drop")
        m = x.groupby(q)["fwd"].mean()
        top = x[q == q.max()]["fwd"]; bot = x[q == q.min()]["fwd"]
        res.append({"feat": ft, "n": len(x), "rho": rho, "p": p,
                    "q1": m.iloc[0], "q2": m.iloc[1] if len(m)>1 else np.nan,
                    "q3": m.iloc[2] if len(m)>2 else np.nan, "q4": m.iloc[3] if len(m)>3 else np.nan,
                    "q5": m.iloc[-1], "t_q5": stats.ttest_1samp(top,0).statistic,
                    "t_q1": stats.ttest_1samp(bot,0).statistic})
    out["features"] = pd.DataFrame(res).set_index("feat").round(4)
    out["weekday"] = g.groupby("wd")["fwd"].agg(["count","mean",lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["by_coin"] = g.groupby("coin")["fwd"].agg(["count","mean"]).round(4)
    out["by_window"] = g.groupby("win")["fwd"].agg(["count","mean"]).round(4)
    return out
