def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            b["rng3"] = (h.rolling(3).max() - l.rolling(3).min()) / c / vol20
            b["rng1"] = (h - l) / c / vol20
            b["ret3"] = c.pct_change(3) / vol20
            b["ret10"] = c.pct_change(10) / vol20
            b["ret20"] = c.pct_change(20)
            b["near_hi20"] = (c - h.rolling(20).max()) / c / vol20
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["clv3"] = (c - l.rolling(3).min()) / (h.rolling(3).max() - l.rolling(3).min()).replace(0, np.nan)
            b["vol_ratio"] = vol20 / r1.rolling(90).std()
            b["volz"] = b["volume"] / b["volume"].rolling(20).mean()
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            for hh in (3, 10):
                b[f"f{hh}"] = c.shift(-hh) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","win","pos","day","wd","yr","ra","rng3","rng1","ret3","ret10","ret20","near_hi20","clv","clv3","vol_ratio","volz","f3","f10","forecast","postRebalance_current_allocation"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    out["share_ra"] = df.groupby("coin")["ra"].mean()
    res = {}
    for hh in (3, 10):
        g = df[(df["pos"] % hh == 0) & df["ra"]].dropna(subset=[f"f{hh}"]).copy()
        drift = df[(df["pos"] % hh == 0)].groupby("coin")[f"f{hh}"].mean()
        g["ex"] = g[f"f{hh}"] - g["coin"].map(drift)
        out[f"n_h{hh}"] = len(g)
        out[f"mean_ex_h{hh}"] = g["ex"].mean()
        for feat in ["rng3","rng1","ret3","ret10","ret20","near_hi20","clv","clv3","vol_ratio","volz"]:
            gg = g.dropna(subset=[feat])
            if len(gg) < 20: continue
            rho, p = stats.spearmanr(gg[feat], gg["ex"])
            q = pd.qcut(gg[feat].rank(method="first"), 3, labels=False)
            m = gg.groupby(q)["ex"].mean()
            res[(hh, feat)] = {"n": len(gg), "rho": rho, "p": p, "lo": m.iloc[0], "mid": m.iloc[1], "hi": m.iloc[2],
                               "t_hi_lo": stats.ttest_ind(gg.loc[q==2,"ex"], gg.loc[q==0,"ex"], equal_var=False).statistic}
        out[f"by_wd_h{hh}" ] = g.groupby("wd")["ex"].agg(["mean","count"]) if hh==3 else g.groupby("yr")["ex"].agg(["mean","count"])
        out[f"by_coin_h{hh}"] = g.groupby("coin")["ex"].agg(["mean","count"])
    out["features"] = pd.DataFrame(res).T
    # book daily
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; dd.append(d)
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book_by_wd"] = D.groupby("wd")[["book_return","coin_return"]].mean()
    return out
