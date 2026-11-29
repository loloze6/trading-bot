def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            s = df["close"].astype(float).reset_index(drop=True)
            hi = df["high"].astype(float).reset_index(drop=True)
            lo = df["low"].astype(float).reset_index(drop=True)
            n = len(s)
            r1 = s.pct_change()
            r30 = s / s.shift(30) - 1
            sd30 = r1.rolling(30).std()
            sd90 = r1.rolling(90, min_periods=60).std()
            pc = s.shift(1)
            hz = (hi / pc - 1) / sd30
            clv = (s - lo) / (hi - lo)
            wick = (hi - s) / pc / sd30
            ts = pd.to_datetime(df["timestamp"])
            for h in (1, 2, 3, 5):
                fwd = s.shift(-h) / s - 1
                for i in range(0, n, h):
                    rows.append((coin, w, h, ts.iloc[i].year, ts.iloc[i].normalize(), r1.iloc[i], r30.iloc[i], sd30.iloc[i], sd90.iloc[i], hz.iloc[i], clv.iloc[i], wick.iloc[i], fwd.iloc[i]))
    D = pd.DataFrame(rows, columns=["coin","w","h","year","day","r1","r30","sd","sd90","hz","clv","wick","fwd"])
    D = D.dropna(subset=["fwd","r1","r30","sd"])
    D["drift"] = D.groupby(["coin","h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D["z"] = D["r1"] / D["sd"]
    def summ(sub, col="ex"):
        dev = sub[col] - sub[col].mean()
        gd = dev.groupby(sub["day"]).sum()
        G = len(gd)
        se = np.sqrt((gd**2).sum() * G/(G-1)) / len(sub) if G > 1 else np.nan
        return pd.Series({"n": len(sub), "days": G, "mean_ex_%": 100*sub[col].mean(), "t": sub[col].mean()/se if se else np.nan})
    out = {}
    U = D[D.r1 > 0].copy()
    U["fall"] = np.where(U.r30 < 0, "fall30", "rise30")
    U["zb"] = pd.cut(U["z"], [0, 0.5, 1, 2, 100])
    out["up_days_fall_vs_rise_by_z_h"] = U.groupby(["h","fall","zb"]).apply(summ).round(3)
    S = U[U.fall == "fall30"].copy()
    S["clvb"] = pd.cut(S["clv"], [-0.01, 0.33, 0.67, 1.01], labels=["low","mid","high"])
    out["fall_up_by_closeloc_h"] = S.groupby(["h","clvb"]).apply(summ).round(3)
    S["wb"] = pd.qcut(S["wick"], 3, labels=["small","mid","large"])
    out["fall_up_by_upperwick_h"] = S.groupby(["h","wb"]).apply(summ).round(3)
    S["ag"] = np.where(S["sd"] > S["sd90"], "agitated", "calm")
    S.loc[S.sd90.isna(), "ag"] = "na"
    out["fall_up_by_agitation_h"] = S.groupby(["h","ag"]).apply(summ).round(3)
    sp = {}
    for (h, ag), g in S[S.ag != "na"].groupby(["h","ag"]):
        rho, p = stats.spearmanr(g["z"], g["ex"])
        sp[f"{h}_{ag}"] = (round(rho,4), round(p,4), len(g))
    out["spearman_z_by_h_ag"] = pd.DataFrame(sp, index=["rho","p","n"]).T
    sp2 = {}
    for h, g in S.dropna(subset=["wick"]).groupby("h"):
        rho, p = stats.spearmanr(g["wick"], g["ex"])
        sp2[h] = (round(rho,4), round(p,4), len(g))
    out["spearman_wick_by_h"] = pd.DataFrame(sp2, index=["rho","p","n"]).T
    return out
