def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            sd = pd.Series(r1).rolling(30, min_periods=20).std().values
            ts = pd.to_datetime(df["timestamp"])
            for k in range(n):
                d = {"coin": coin, "win": w, "pos": k, "year": ts.iloc[k].year,
                     "trend": df["regime_trend"].iloc[k], "agit": df["regime_agitation"].iloc[k],
                     "r1": r1[k], "sd": sd[k]}
                for L in (3, 5):
                    d[f"past{L}"] = c[k]/c[k-L]-1 if k >= L else np.nan
                for h in (1, 2, 3, 5, 10):
                    d[f"f{h}"] = c[k+h]/c[k]-1 if k+h < n else np.nan
                rows.append(d)
    A = pd.DataFrame(rows)
    A["fall_sw"] = np.clip(-A["r1"], 0, None)/A["sd"]
    A["fall3_sw"] = np.clip(-A["past3"], 0, None)/(A["sd"]*np.sqrt(3))
    A["fall5_sw"] = np.clip(-A["past5"], 0, None)/(A["sd"]*np.sqrt(5))
    # drift per coin per horizon on own grid
    drift = {}
    for h in (1, 2, 3, 5, 10):
        g = A[A["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    out = {}
    fa = (A["trend"] == "falling") & (A["agit"] == "agitated")
    res = []
    for h in (1, 2, 3, 5, 10):
        g = A[(A["pos"] % h == 0) & fa & (A["r1"] < 0)].dropna(subset=[f"f{h}", "fall_sw"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        sl = stats.linregress(g["fall_sw"], g["ex"])
        g["q"] = pd.qcut(g["fall_sw"], 3, labels=False)
        qm = g.groupby("q")["ex"].mean()
        res.append({"h": h, "n": len(g), "mean_ex": g["ex"].mean(),
                    "t_mean": stats.ttest_1samp(g["ex"], 0).statistic,
                    "slope": sl.slope, "t_slope": sl.slope/sl.stderr,
                    "low_q": qm.iloc[0], "mid_q": qm.iloc[1], "top_q": qm.iloc[2]})
    out["FA down days: excess fwd by horizon, scaled fall"] = pd.DataFrame(res)
    # multi-day falls in FA, all days
    res = []
    for var in ("fall3_sw", "fall5_sw"):
        for h in (1, 3, 5, 10):
            g = A[(A["pos"] % h == 0) & fa].dropna(subset=[f"f{h}", var]).copy()
            g = g[g[var] > 0]
            g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
            sl = stats.linregress(g[var], g["ex"])
            g["q"] = pd.qcut(g[var], 3, labels=False)
            qm = g.groupby("q")["ex"].mean()
            res.append({"var": var, "h": h, "n": len(g), "mean_ex": g["ex"].mean(),
                        "t_slope": sl.slope/sl.stderr, "low_q": qm.iloc[0], "top_q": qm.iloc[2]})
    out["FA multi-day falls"] = pd.DataFrame(res)
    # other regimes, h=3 and 1
    res = []
    for (tr, ag), _ in A.groupby(["trend", "agit"]):
        for h in (1, 3):
            g = A[(A["pos"] % h == 0) & (A["trend"] == tr) & (A["agit"] == ag) & (A["r1"] < 0)].dropna(subset=[f"f{h}", "fall_sw"]).copy()
            if len(g) < 30: continue
            g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
            sl = stats.linregress(g["fall_sw"], g["ex"])
            res.append({"reg": f"{tr} {ag}", "h": h, "n": len(g), "mean_ex": g["ex"].mean(), "t_slope": sl.slope/sl.stderr})
    out["by regime, down days"] = pd.DataFrame(res)
    # by coin and year, h=1 and h=3 in FA
    for h in (1, 3):
        g = A[(A["pos"] % h == 0) & fa & (A["r1"] < 0)].dropna(subset=[f"f{h}", "fall_sw"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        out[f"FA h{h} by coin"] = g.groupby("coin").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
            corr=("ex", lambda s: np.corrcoef(s, g.loc[s.index, "fall_sw"])[0, 1]))
        out[f"FA h{h} by year"] = g.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
            corr=("ex", lambda s: np.corrcoef(s, g.loc[s.index, "fall_sw"])[0, 1]))
    return out
