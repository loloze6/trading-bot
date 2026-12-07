def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def tday(s, ts):
        d = pd.DataFrame({"s": s, "ts": ts}).dropna().groupby("ts")["s"].sum()
        n = len(d)
        if n < 3 or (d**2).sum() == 0: return np.nan
        return d.sum() / np.sqrt((d**2).sum() * n / (n-1))
    allrows = []
    for H in [3, 5, 10]:
        rows = []
        for coin, wins in data["bars"].items():
            cr = []
            for w, b in wins.items():
                b = b.sort_values("timestamp").reset_index(drop=True)
                c = b["close"].astype(float)
                r1 = c.pct_change()
                sd20 = r1.rolling(20, min_periods=15).std()
                sc = r1 / sd20
                minsc10 = sc.rolling(10).min()
                # largest scaled fall in last 10 days, its pre-fall close, recovery, days since
                rec = np.full(len(b), np.nan); since = np.full(len(b), np.nan); fsc = np.full(len(b), np.nan)
                for i in range(11, len(b)):
                    s = sc.iloc[i-9:i+1]
                    if s.isna().all(): continue
                    j = s.idxmin()
                    rec[i] = c.iloc[i] / c.iloc[j-1] - 1
                    since[i] = i - j
                    fsc[i] = sc.iloc[j]
                fwd = c.shift(-H) / c - 1
                dhi20 = c / c.rolling(20).max() - 1
                dhi60 = c / c.rolling(60, min_periods=40).max() - 1
                hl = (b["high"] - b["low"]) / c
                hlrel = hl / hl.rolling(20, min_periods=15).mean()
                grid = np.arange(len(b)) % H == 0
                df = pd.DataFrame({"coin": coin, "win": w, "ts": b["timestamp"].astype(str),
                    "ra": ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values,
                    "fwd": fwd, "rec": rec, "since": since, "fsc": fsc, "dhi20": dhi20,
                    "dhi60": dhi60, "hl": hl, "hlrel": hlrel})
                cr.append(df[grid & df["fwd"].notna()])
            cd = pd.concat(cr)
            cd["ex"] = cd["fwd"] - cd["fwd"].mean()
            cd["H"] = H
            rows.append(cd)
        allrows.append(pd.concat(rows))
    A = pd.concat(allrows)
    R = A[A["ra"]]
    res = []
    for H in [3, 5, 10]:
        RH = R[R["H"] == H]
        # sharp fall in last 10 days (fsc<=-2), graded by recovery
        S = RH[RH["fsc"] <= -2]
        for lab, g in [("sharpfall rec<0", S[S["rec"] < 0]), ("sharpfall rec>=0", S[S["rec"] >= 0]),
                       ("sharpfall rec>=0 since<=3", S[(S["rec"] >= 0) & (S["since"] <= 3)])]:
            res.append({"H": H, "set": lab, "n": len(g), "days": g["ts"].nunique(), "mean_ex": g["ex"].mean(), "t": tday(g["ex"], g["ts"])})
        if len(S) > 5:
            rho = stats.spearmanr(S["rec"], S["ex"])
            res.append({"H": H, "set": "sharpfall rho rec", "n": len(S), "mean_ex": rho[0], "t": rho[1]})
        for f in ["dhi20", "dhi60", "hlrel"]:
            s = RH[[f, "ex", "ts"]].dropna()
            q = pd.qcut(s[f].rank(method="first"), 4, labels=False)
            for k in [0, 3]:
                g = s[q == k]
                res.append({"H": H, "set": f"{f} q{k}", "n": len(g), "days": g["ts"].nunique(), "mean_ex": g["ex"].mean(), "t": tday(g["ex"], g["ts"])})
            rho = stats.spearmanr(s[f], s["ex"])
            res.append({"H": H, "set": f"{f} rho", "n": len(s), "mean_ex": rho[0], "t": rho[1]})
    out["RA tests"] = pd.DataFrame(res)
    R5 = R[R["H"] == 5].dropna(subset=["dhi20"])
    R5 = R5.assign(top=R5["dhi20"] >= -0.01)
    out["RA H5 at 20d high by window"] = R5.groupby(["win", "top"])["ex"].mean().unstack()
    out["RA H5 at 20d high by coin"] = R5.groupby(["coin", "top"])["ex"].agg(["mean", "size"]).unstack()
    return out
