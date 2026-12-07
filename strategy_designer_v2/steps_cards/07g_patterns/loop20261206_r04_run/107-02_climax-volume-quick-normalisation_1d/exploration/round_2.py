def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    drift = {}
    for H in [3, 5, 10]:
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(b) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]; lo = b["low"]
            vr = v / v.shift(1).rolling(20).mean()
            b["lvr"] = np.log(vr.replace(0, np.nan))
            b["lvmax5"] = b["lvr"].rolling(5).max()
            # day of the max in last 5, and whether low of that day held on closes since
            held = np.full(len(b), np.nan)
            lvr = b["lvr"].values
            for i in range(5, len(b)):
                seg = lvr[i-4:i+1]
                if np.all(np.isnan(seg)):
                    continue
                j = i - 4 + int(np.nanargmax(seg))
                held[i] = float(np.all(c.values[j:i+1] >= lo.values[j]))
            b["held"] = held
            b["r20"] = c / c.shift(20) - 1
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["reg"] = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for H in [3, 5, 10]:
                fwd = c.shift(-H) / c - 1
                for off in range(H):
                    g = b.iloc[off:len(b):H].copy()
                    g["fwd"] = fwd.iloc[off:len(b):H]
                    g["unus"] = g["fwd"] - drift[(coin, H)]
                    g["H"] = H; g["off"] = off; g["coin"] = coin; g["win"] = w
                    recs.append(g[["coin", "win", "day", "H", "off", "fa", "reg", "lvmax5", "held", "r20", "unus"]])
    df = pd.concat(recs).dropna(subset=["unus", "lvmax5"])

    def clus_t(x):
        s = x.groupby("day")["dev"].sum()
        n = len(x); D = len(s)
        if D < 3: return np.nan
        m = x["dev"].mean()
        se = np.sqrt((s - 0).pow(2).sum() * D / (D - 1)) / n
        return m / se

    # main grid H=5 off 0: slope of unus on lvmax5 in fa, with day-clustered t
    res = {}
    for H in [3, 5, 10]:
        for off in [0] + ([1, 2, 3, 4] if H == 5 else []):
            x = df[(df.H == H) & (df.off == off) & df.fa].copy()
            if len(x) < 20: continue
            z = (x["lvmax5"] - x["lvmax5"].mean())
            beta = (z * x["unus"]).sum() / (z ** 2).sum()
            resid = x["unus"] - x["unus"].mean() - beta * z
            x["sc"] = z * resid
            s = x.groupby("day")["sc"].sum(); D = len(s)
            se = np.sqrt((s ** 2).sum() * D / (D - 1)) / (z ** 2).sum()
            med = x["lvmax5"].median()
            up = x[x.lvmax5 > med]["unus"]; dn = x[x.lvmax5 <= med]["unus"]
            res[f"H{H}_off{off}"] = {"n": len(x), "days": D, "beta": beta, "t_beta_clu": beta / se,
                                     "rho": stats.spearmanr(x.lvmax5, x.unus)[0],
                                     "up_mean": up.mean(), "dn_mean": dn.mean(),
                                     "welch_t": stats.ttest_ind(up, dn, equal_var=False).statistic}
    out["fa_slope_by_H_offset"] = pd.DataFrame(res).T
    x = df[(df.H == 5) & df.fa].copy()
    x["hi"] = x.lvmax5 > x.groupby("off")["lvmax5"].transform("median")
    out["fa_H5_alloffsets_hi_lo_by_coin"] = x.groupby(["coin", "hi"])["unus"].agg(["count", "mean"]).unstack()
    out["fa_H5_alloffsets_hi_lo_by_win"] = x.groupby(["win", "hi"])["unus"].agg(["count", "mean"]).unstack()
    out["fa_H5_alloffsets_by_held_hi"] = x.groupby(["held", "hi"])["unus"].agg(["count", "mean"]).unstack()
    x["q"] = pd.qcut(x.lvmax5.rank(method="first"), 5, labels=False)
    out["fa_H5_alloffsets_quintiles"] = x.groupby("q").agg(n=("unus", "count"), mean=("unus", "mean"), lv=("lvmax5", "mean"))
    # other regimes, H5 off0
    o = {}
    y = df[(df.H == 5) & (df.off == 0)]
    for r, g in y.groupby("reg"):
        if len(g) < 30: continue
        med = g.lvmax5.median()
        up = g[g.lvmax5 > med]["unus"]; dn = g[g.lvmax5 <= med]["unus"]
        o[r] = {"n": len(g), "rho": stats.spearmanr(g.lvmax5, g.unus)[0],
                "up_minus_dn": up.mean() - dn.mean(),
                "welch_t": stats.ttest_ind(up, dn, equal_var=False).statistic}
    out["other_regimes_H5"] = pd.DataFrame(o).T
    return out
