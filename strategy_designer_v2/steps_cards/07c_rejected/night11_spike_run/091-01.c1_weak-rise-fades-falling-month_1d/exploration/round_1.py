def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            s = pd.Series(c)
            r1 = s.pct_change()
            r30 = s / s.shift(30) - 1
            r60 = s / s.shift(60) - 1
            sd30 = r1.rolling(30).std()
            ts = pd.to_datetime(df["timestamp"])
            for h in (1, 3, 5, 10):
                fwd = s.shift(-h) / s - 1
                for i in range(0, n, h):
                    rows.append((coin, w, h, i, ts.iloc[i].year, ts.iloc[i].normalize(), r1.iloc[i], r30.iloc[i], r60.iloc[i], sd30.iloc[i], fwd.iloc[i]))
    D = pd.DataFrame(rows, columns=["coin","w","h","i","year","day","r1","r30","r60","sd","fwd"])
    D = D.dropna(subset=["fwd"])
    D["drift"] = D.groupby(["coin","h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D["z"] = D["r1"] / D["sd"]
    D = D.dropna(subset=["z","r30"])
    def tday(x):
        g = x.groupby(x.index).sum() if False else None
        return np.nan
    def summ(sub, col="ex"):
        g = sub.groupby("day")[col].sum()
        dev = sub[col] - sub[col].mean()
        gd = dev.groupby(sub["day"]).sum()
        G = len(gd)
        se = np.sqrt((gd**2).sum() * G/(G-1)) / len(sub) if G > 1 else np.nan
        return pd.Series({"n": len(sub), "days": G, "mean_ex_%": 100*sub[col].mean(), "t": sub[col].mean()/se if se else np.nan})
    out = {}
    S = D[(D.r30 < 0) & (D.r1 > 0)].copy()
    # z buckets by horizon
    S["zq"] = pd.qcut(S["z"], 5, labels=False, duplicates="drop") if len(S) else 0
    S["zb"] = pd.cut(S["z"], [0, 0.5, 1, 1.5, 2, 3, 100])
    out["falling_up_by_zbin_h"] = S.groupby(["h","zb"]).apply(summ).round(3)
    # comparisons at h=3
    D3 = D[D.h == 3].copy()
    D3["grp"] = np.where(D3.r30 < 0, np.where(D3.r1 > 0, "fall_up", "fall_down"), np.where(D3.r1 > 0, "rise_up", "rise_down"))
    out["h3_groups"] = D3.groupby("grp").apply(summ).round(3)
    S3 = S[S.h == 3]
    out["h3_falling_up_by_coin"] = S3.groupby("coin").apply(summ).round(3)
    out["h3_falling_up_by_year"] = S3.groupby("year").apply(summ).round(3)
    S3 = S3.copy()
    S3["tr"] = pd.cut(S3["r60"], [-10, -0.10, 0.10, 100], labels=["falling","choppy","rising"])
    out["h3_falling_up_by_trend60"] = S3.groupby("tr").apply(summ).round(3)
    S3["r30b"] = pd.qcut(S3["r30"], 4)
    out["h3_falling_up_by_r30"] = S3.groupby("r30b").apply(summ).round(3)
    # spearman z vs ex per h
    sp = {}
    for h, g in S.groupby("h"):
        rho, p = stats.spearmanr(g["z"], g["ex"])
        sp[h] = (round(rho, 4), round(p, 4), len(g))
    out["spearman_z_ex_by_h"] = pd.DataFrame(sp, index=["rho","p","n"]).T
    return out
