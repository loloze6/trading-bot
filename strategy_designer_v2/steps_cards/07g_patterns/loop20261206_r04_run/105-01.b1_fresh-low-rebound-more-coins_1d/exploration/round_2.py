def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    def clt(x, y, day):
        x = (x - x.mean()) / x.std()
        beta = (x * y).sum() / (x * x).sum()
        res = y - y.mean() - beta * x
        s = pd.DataFrame({"s": x * res, "day": day}).groupby("day")["s"].sum()
        Gn = len(s)
        se = np.sqrt((s ** 2).sum() * Gn / (Gn - 1)) / (x * x).sum()
        return beta, beta / se, Gn
    out = {}
    feats_all = {}
    for H in (3, 5, 10):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c, hi, lo, v = b["close"], b["high"], b["low"], b["volume"]
                f = {}
                f["days_since_low30"] = lo.rolling(30).apply(lambda x: 29 - np.argmin(x), raw=True)
                f["days_since_low10"] = lo.rolling(10).apply(lambda x: 9 - np.argmin(x), raw=True)
                vm30 = v.rolling(30).mean()
                f["vol_ratio_1_30"] = v / vm30
                f["vol_ratio_5_30"] = v.rolling(5).mean() / vm30
                lowday_vol = v.rolling(30).apply(lambda x: 0, raw=True)
                # volume on the day of the 30d low relative to 30d mean
                arg = lo.rolling(30).apply(lambda x: np.argmin(x), raw=True)
                lv = []
                for i in range(len(b)):
                    a = arg.iloc[i]
                    if np.isnan(a) or np.isnan(vm30.iloc[i]): lv.append(np.nan); continue
                    j = i - 29 + int(a)
                    lv.append(v.iloc[j] / vm30.iloc[i])
                f["lowday_vol_ratio"] = pd.Series(lv)
                r1 = c.pct_change()
                f["upvol_share_10"] = (v * (r1 > 0)).rolling(10).sum() / v.rolling(10).sum()
                fwd = c.shift(-H) / c - 1
                idx = np.arange(0, len(b), H)
                g = pd.DataFrame({k: s.iloc[idx].values for k, s in f.items()})
                g["fwd"] = fwd.iloc[idx].values
                g["fa"] = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).iloc[idx].values
                g["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx].astype(str).values
                g["coin"] = coin; g["win"] = w
                rows.append(g)
        G = pd.concat(rows, ignore_index=True)
        G = G[G["fwd"].notna()]
        G["ex"] = G["fwd"] - G.groupby("coin")["fwd"].transform("mean")
        F = G[G["fa"]]
        res = []
        for k in ["days_since_low30", "days_since_low10", "vol_ratio_1_30", "vol_ratio_5_30", "lowday_vol_ratio", "upvol_share_10"]:
            d = F[[k, "ex", "day", "win"]].dropna()
            beta, t, Gn = clt(d[k], d["ex"], d["day"])
            wn = d["win"].str[1:].astype(int)
            res.append({"feat": k, "n": len(d), "days": Gn, "beta_sd_%": beta * 100, "clust_t": t,
                        "rho_w1_12": stats.spearmanr(d[wn <= 12][k], d[wn <= 12]["ex"])[0],
                        "rho_w13_18": stats.spearmanr(d[wn > 12][k], d[wn > 12]["ex"])[0]})
        out[f"H{H}_feats"] = pd.DataFrame(res).set_index("feat").round(3)
        if H in (5, 10):
            d = F[["days_since_low30", "ex"]].dropna()
            bk = pd.cut(d["days_since_low30"], [-1, 2, 7, 15, 29])
            out[f"H{H}_age_buckets"] = d.groupby(bk, observed=True)["ex"].agg(["count", "mean"]).round(4)
            d = F[["vol_ratio_5_30", "ex"]].dropna()
            bk = pd.qcut(d["vol_ratio_5_30"].rank(method="first"), 4, labels=False)
            out[f"H{H}_volratio_quartiles"] = d.groupby(bk)["ex"].agg(["count", "mean"]).round(4)
            # same features in all regimes (context)
            d = G[["vol_ratio_5_30", "ex", "day"]].dropna()
            b_, t_, g_ = clt(d["vol_ratio_5_30"], d["ex"], d["day"])
            out[f"H{H}_volratio_all_regimes"] = pd.Series({"n": len(d), "days": g_, "beta_sd_%": b_ * 100, "t": t_}).round(3)
    return out
