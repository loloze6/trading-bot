def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; l = df["low"].values; v = df["volume"].values.astype(float)
            n = len(df)
            lowp = pd.Series(l).rolling(6).min().shift(1).values
            volr = v / pd.Series(v).rolling(30).mean().shift(1).values
            ts = pd.to_datetime(df["timestamp"])
            for i in range(n):
                rec = {"coin": coin, "w": w, "i": i, "day": ts.iloc[i].floor("D"), "year": ts.iloc[i].year,
                       "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i],
                       "depth": (c[i] / lowp[i] - 1) if np.isfinite(lowp[i]) else np.nan,
                       "volr": volr[i]}
                for H in (3, 6, 12):
                    rec[f"r{H}"] = c[i + H] / c[i] - 1 if i + H < n else np.nan
                rows.append(rec)
    D = pd.DataFrame(rows)
    for H in (3, 6, 12):
        g = D[D["i"] % H == 0]
        m = g.groupby("coin")[f"r{H}"].mean()
        D[f"x{H}"] = D[f"r{H}"] - D["coin"].map(m)
    def tstat(sub, col, sign=-1):
        s = sub[[col, "day"]].dropna()
        if len(s) < 5: return (len(s), np.nan, np.nan)
        x = sign * s[col]
        d = (x - x.mean()).groupby(s["day"]).sum()
        G = len(d)
        se = np.sqrt((d ** 2).sum() * G / (G - 1)) / len(x)
        return (len(x), round(x.mean() * 100, 4), round(x.mean() / se, 2))
    out = {}
    calm = D[(D["agit"] == "calm") & (D["depth"] < 0)].copy()
    allr = D[(D["agit"] != "unknown") & (D["depth"] < 0)].copy()
    med = calm["volr"].median()
    out["calm_volr_median"] = float(med)
    for nm, sub in (("calm", calm), ("all", allr)):
        r = {}
        for H in (3, 6, 12):
            g = sub[sub["i"] % H == 0]
            r[f"heavy_H{H}"] = tstat(g[g["volr"] >= med], f"x{H}")
            r[f"light_H{H}"] = tstat(g[g["volr"] < med], f"x{H}")
        out[f"{nm}_heavy_vs_light"] = pd.DataFrame(r, index=["n", "mean%", "t"]).T
    g3 = calm[calm["i"] % 3 == 0]
    hv = g3[g3["volr"] >= med]
    out["heavy_by_year"] = pd.DataFrame({k: tstat(s, "x3") for k, s in hv.groupby("year")}, index=["n", "mean%", "t"]).T
    out["heavy_by_coin"] = pd.DataFrame({k: tstat(s, "x3") for k, s in hv.groupby("coin")}, index=["n", "mean%", "t"]).T
    out["heavy_by_trend"] = pd.DataFrame({k: tstat(s, "x3") for k, s in hv.groupby("trend")}, index=["n", "mean%", "t"]).T
    q = g3.copy(); q["vq"] = pd.qcut(q["volr"], 6, labels=False)
    out["volr_sextiles"] = pd.DataFrame({k: tstat(s, "x3") + (round(s["volr"].mean(), 2),) for k, s in q.groupby("vq")}, index=["n", "mean%", "t", "volr"]).T
    # weighted by volr (graded on volume only) and by volr*|depth|
    s = g3.dropna(subset=["x3", "volr", "depth"]).copy()
    def wt(s, wcol):
        x = -s["x3"]; w = s[wcol]
        m = (x * w).sum() / w.sum()
        d = (w * (x - m)).groupby(s["day"]).sum(); G = len(d)
        se = np.sqrt((d ** 2).sum() * G / (G - 1)) / w.sum()
        return (len(s), round(m * 100, 4), round(m / se, 2))
    s["w_vol"] = s["volr"]; s["w_vd"] = s["volr"] * (-s["depth"])
    out["weighted"] = pd.DataFrame({"by_volr": wt(s, "w_vol"), "by_volr_x_depth": wt(s, "w_vd")}, index=["n", "mean%", "t"]).T
    out["corr_volr_signedret"] = round(float(np.corrcoef(s["volr"].clip(upper=s["volr"].quantile(0.99)), -s["x3"])[0, 1]), 4)
    return out
