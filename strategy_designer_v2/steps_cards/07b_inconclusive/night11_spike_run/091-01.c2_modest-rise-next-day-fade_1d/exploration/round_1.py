def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        allr = []
        for w, b in ws.items():
            c = b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        drift[coin] = pd.concat(allr).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30).std()
            z = r / sd
            tr60 = c / c.shift(60) - 1
            sd365med = sd.rolling(365, min_periods=200).median()
            fc = b["forecast"].astype(float)
            n = len(c)
            for i in range(n):
                row = {"coin": coin, "w": w, "i": i, "z": z.iloc[i], "tr60": tr60.iloc[i],
                       "fc": fc.iloc[i], "agit": (sd.iloc[i] > sd365med.iloc[i]) if pd.notna(sd365med.iloc[i]) else np.nan,
                       "day": str(b["timestamp"].iloc[i])[:10], "year": str(b["timestamp"].iloc[i])[:4]}
                for h in (1, 2, 3, 5):
                    row[f"f{h}"] = c.iloc[i+h]/c.iloc[i]-1 if i+h < n else np.nan
                rows.append(row)
    df = pd.DataFrame(rows)
    df["d1"] = df["coin"].map(drift)
    out = {}
    case = df[(df.fc < 0)].copy()
    case["u1"] = -(case.f1 - case.d1)
    def pooled_t(s, days):
        g = s.groupby(days).sum()
        return g.mean()/ (g.std()/np.sqrt(len(g))) if len(g) > 2 else np.nan
    def summ(g):
        return pd.Series({"n": len(g), "mean_u1": g.u1.mean(), "t": pooled_t(g.u1, g.day)})
    case["zq"] = pd.qcut(case.z, 5, labels=False)
    out["by_z_quintile"] = case.groupby("zq").apply(summ).join(case.groupby("zq").z.mean().rename("zmean"))
    out["by_coin"] = case.groupby("coin").apply(summ)
    out["by_window"] = case.groupby("w").apply(summ)
    out["by_agit"] = case.dropna(subset=["agit"]).groupby("agit").apply(summ)
    case["trq"] = pd.qcut(case.tr60, 3, labels=False)
    out["by_trend_tercile"] = case.groupby("trq").apply(summ).join(case.groupby("trq").tr60.mean().rename("trmean"))
    # horizons, non-overlap grid, falling up days (all z>0)
    hz = []
    for h in (1, 2, 3, 5):
        g = df[(df.i % h == 0) & (df.z > 0) & (df.tr60 < -0.10)].dropna(subset=[f"f{h}"]).copy()
        g["u"] = -(g[f"f{h}"] - h*g.d1)
        g["zq"] = pd.qcut(g.z, 3, labels=False)
        for q, gg in g.groupby("zq"):
            hz.append({"h": h, "zterc": q, "n": len(gg), "zmean": gg.z.mean(), "mean_u": gg.u.mean(),
                       "t": pooled_t(gg.u, gg.day)})
        hz.append({"h": h, "zterc": "all", "n": len(g), "zmean": g.z.mean(), "mean_u": g.u.mean(), "t": pooled_t(g.u, g.day)})
    out["horizon_by_zterc_falling_updays"] = pd.DataFrame(hz)
    # comparison: falling down days and all days next-day
    g = df[(df.tr60 < -0.10) & (df.z <= 0)].dropna(subset=["f1"]).copy()
    g["u"] = -(g.f1 - g.d1)
    out["falling_downdays_short_u1"] = pd.Series({"n": len(g), "mean": g.u.mean(), "t": pooled_t(g.u, g.day)})
    return out
