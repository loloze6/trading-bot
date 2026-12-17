def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; l = df["low"].values; h = df["high"].values; v = df["volume"].values.astype(float)
            n = len(df)
            lowp = pd.Series(l).rolling(6).min().shift(1).values
            highp = pd.Series(h).rolling(6).max().shift(1).values
            volr = v / pd.Series(v).rolling(30).mean().shift(1).values
            ts = pd.to_datetime(df["timestamp"])
            for i in range(n):
                rec = {"coin": coin, "w": w, "i": i, "day": ts.iloc[i].floor("D"), "year": ts.iloc[i].year,
                       "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i],
                       "depth": (c[i] / lowp[i] - 1) if np.isfinite(lowp[i]) else np.nan,
                       "pierce": (l[i] / lowp[i] - 1) if np.isfinite(lowp[i]) else np.nan,
                       "upd": (c[i] / highp[i] - 1) if np.isfinite(highp[i]) else np.nan,
                       "upp": (h[i] / highp[i] - 1) if np.isfinite(highp[i]) else np.nan,
                       "volr": volr[i], "fc": df["forecast"].iloc[i]}
                for H in (1, 3, 6, 12, 18):
                    rec[f"r{H}"] = c[i + H] / c[i] - 1 if i + H < n else np.nan
                rows.append(rec)
    D = pd.DataFrame(rows)
    # coin mean per horizon on non-overlapping grid
    for H in (1, 3, 6, 12, 18):
        g = D[D["i"] % H == 0]
        m = g.groupby("coin")[f"r{H}"].mean()
        D[f"x{H}"] = D[f"r{H}"] - D["coin"].map(m)
    calm = D[D["agit"] == "calm"]
    def tstat(sub, col, sign):
        s = sub[[col, "day"]].dropna()
        if len(s) < 5: return (len(s), np.nan, np.nan)
        x = sign * s[col]
        d = (x - x.mean()).groupby(s["day"]).sum()
        G = len(d)
        se = np.sqrt((d ** 2).sum() * G / (G - 1)) / len(x)
        return (len(x), round(x.mean() * 100, 4), round(x.mean() / se, 2))
    out = {}
    brk = calm[(calm["depth"] < 0)]
    # by horizon on grid of that horizon
    hr = []
    for H in (1, 3, 6, 12, 18):
        s = brk[brk["i"] % H == 0]
        n, m, t = tstat(s, f"x{H}", -1); hr.append({"H": H, "n": n, "mean_short_%": m, "t": t})
    out["break_close_below_calm_by_horizon"] = pd.DataFrame(hr)
    g3 = brk[brk["i"] % 3 == 0]
    out["by_coin"] = pd.DataFrame({k: tstat(s, "x3", -1) for k, s in g3.groupby("coin")}, index=["n", "mean%", "t"]).T
    out["by_trend"] = pd.DataFrame({k: tstat(s, "x3", -1) for k, s in g3.groupby("trend")}, index=["n", "mean%", "t"]).T
    out["by_year"] = pd.DataFrame({k: tstat(s, "x3", -1) for k, s in g3.groupby("year")}, index=["n", "mean%", "t"]).T
    q = g3.copy(); q["dq"] = pd.qcut(q["depth"], 4, labels=["deepest", "d2", "d3", "shallow"]); q["vq"] = pd.qcut(q["volr"], 4, labels=["v_low", "v2", "v3", "v_high"])
    out["by_depth_q"] = pd.DataFrame({k: tstat(s, "x3", -1) for k, s in q.groupby("dq")}, index=["n", "mean%", "t"]).T
    out["by_vol_q"] = pd.DataFrame({k: tstat(s, "x3", -1) for k, s in q.groupby("vq")}, index=["n", "mean%", "t"]).T
    # sweep and reclaim (brief's situation), long after low sweep, short after high sweep, calm and all
    res = {}
    for name, sub in (("calm", calm), ("all", D[D["agit"] != "unknown"])):
        for H in (3, 6):
            g = sub[sub["i"] % H == 0]
            lo = g[(g["pierce"] < 0) & (g["depth"] >= 0)]
            hi = g[(g["upp"] > 0) & (g["upd"] <= 0)]
            res[f"{name}_lowsweep_long_H{H}"] = tstat(lo, f"x{H}", 1)
            res[f"{name}_highsweep_short_H{H}"] = tstat(hi, f"x{H}", -1)
            bu = g[g["upd"] > 0]
            res[f"{name}_breakup_long_H{H}"] = tstat(bu, f"x{H}", 1)
            bd = g[g["depth"] < 0]
            res[f"{name}_breakdown_short_H{H}"] = tstat(bd, f"x{H}", -1)
    out["sweeps_vs_breaks"] = pd.DataFrame(res, index=["n", "mean%", "t"]).T
    return out
