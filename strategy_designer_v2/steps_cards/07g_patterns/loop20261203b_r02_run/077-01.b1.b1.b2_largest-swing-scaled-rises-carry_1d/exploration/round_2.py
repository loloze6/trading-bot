def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 7
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            b["s14"] = (c / c.shift(14) - 1) / (sd30 * np.sqrt(14))
            b["s1"] = r1 / sd30
            hi20 = b["high"].rolling(20, min_periods=10).max()
            lo20 = b["low"].rolling(20, min_periods=10).min()
            b["rangepos"] = (c - lo20) / (hi20 - lo20)
            b["dd60"] = c / c.rolling(60, min_periods=30).max() - 1
            b["fwd7"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["daykey"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    cc_mask = (A["regime_trend"] == "choppy") & (A["regime_agitation"] == "calm")
    out["choppy calm bars"] = pd.Series({"all bars": len(A), "cc bars": int(cc_mask.sum())})
    # 1-day forward: no overlap, use all cc bars
    d1 = A[cc_mask & A["fwd1"].notna()].copy()
    m1 = A[A["fwd1"].notna()].groupby("coin")["fwd1"].mean()
    d1["u1"] = d1["fwd1"] - d1["coin"].map(m1)
    def tc(df, col):
        s = df.groupby("daykey")[col].sum()
        n = len(s)
        return np.nan if n < 3 else s.mean() / (s.std(ddof=1) / np.sqrt(n))
    def qt(df, var, col, q=5):
        d = df[[var, col, "daykey"]].dropna().copy()
        d["q"] = pd.qcut(d[var], q, labels=False, duplicates="drop")
        t = d.groupby("q").agg(lo=(var, "min"), hi=(var, "max"), n=(col, "size"), mean=(col, "mean"))
        t["t_day"] = [tc(d[d["q"] == k], col) for k in t.index]
        return t
    out["cc fwd1 by s14"] = qt(d1, "s14", "u1")
    out["cc fwd1 by rangepos"] = qt(d1, "rangepos", "u1")
    out["cc fwd1 by s1"] = qt(d1, "s1", "u1")
    out["cc fwd1 by dd60"] = qt(d1, "dd60", "u1")
    # 7-day on all 7 grid phases, averaged per phase (each phase non-overlapping)
    m7 = {}
    for ph in range(H):
        g = A[(A["pos"] % H == ph) & A["fwd7"].notna()]
        m7[ph] = g.groupby("coin")["fwd7"].mean()
    res = []
    for ph in range(H):
        g = A[(A["pos"] % H == ph) & A["fwd7"].notna() & cc_mask].copy()
        g["u7"] = g["fwd7"] - g["coin"].map(m7[ph])
        for var in ["s14", "rangepos", "dd60"]:
            x = g[[var, "u7"]].dropna()
            if len(x) > 10:
                rho, p = stats.spearmanr(x[var], x["u7"])
                lowq = x[x[var] <= x[var].quantile(0.4)]["u7"].mean()
                hiq = x[x[var] >= x[var].quantile(0.6)]["u7"].mean()
                res.append({"phase": ph, "var": var, "n": len(x), "rho": rho, "low40": lowq, "high40": hiq})
    R = pd.DataFrame(res)
    out["7d by phase"] = R
    out["7d phases summary"] = R.groupby("var")[["rho", "low40", "high40"]].agg(["mean", "min", "max"])
    # book on cc days by year and window
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; dd.append(x)
    D = pd.concat(dd, ignore_index=True)
    out["d1 cc by year"] = d1.groupby("yr")["u1"].agg(["size", "mean"])
    out["d1 cc by coin"] = d1.groupby("coin")["u1"].agg(["size", "mean"])
    return out
