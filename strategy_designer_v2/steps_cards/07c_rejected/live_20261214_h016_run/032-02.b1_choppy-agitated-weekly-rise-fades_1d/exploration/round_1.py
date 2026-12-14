def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            for i in range(n):
                r = {"coin": coin, "win": w, "pos": i,
                     "trend": b["regime_trend"].iat[i], "agit": b["regime_agitation"].iat[i],
                     "fc": b["forecast"].iat[i]}
                for p in (3, 7, 14):
                    r[f"past{p}"] = c[i]/c[i-p]-1 if i-p >= 0 else np.nan
                for h in (1, 3, 7, 14):
                    r[f"fwd{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)
    out = {}
    # drift per coin per horizon on grid
    for h in (3, 7, 14):
        g = df[df["pos"] % h == 0]
        df[f"drift{h}"] = df["coin"].map(g.groupby("coin")[f"fwd{h}"].mean())
        df[f"ex{h}"] = df[f"fwd{h}"] - df[f"drift{h}"]
    # 1. by regime: corr of past7 and ex7 on grid 7
    g7 = df[(df["pos"] % 7 == 0)].dropna(subset=["past7", "ex7"])
    res = []
    for reg, s in g7.groupby("reg"):
        if len(s) < 15: continue
        sl = stats.linregress(s["past7"], s["ex7"])
        up = s[s["past7"] > 0]; dn = s[s["past7"] <= 0]
        res.append({"reg": reg, "n": len(s), "slope": sl.slope, "t": sl.slope/sl.stderr,
                    "ex7_after_rise": up["ex7"].mean(), "n_rise": len(up),
                    "ex7_after_fall": dn["ex7"].mean(), "n_fall": len(dn)})
    out["by_regime_past7_vs_ex7"] = pd.DataFrame(res)
    ca = df[df["reg"] == "choppy agitated"]
    # 2. horizons x past lengths, choppy agitated, grid of horizon
    res = []
    for p in (3, 7, 14):
        for h in (1, 3, 7, 14):
            s = ca[ca["pos"] % h == 0].dropna(subset=[f"past{p}", f"fwd{h}"])
            dr = df[df["pos"] % h == 0].groupby("coin")[f"fwd{h}"].mean()
            ex = s[f"fwd{h}"] - s["coin"].map(dr)
            sl = stats.linregress(s[f"past{p}"], ex)
            res.append({"past": p, "h": h, "n": len(s), "slope": sl.slope, "t": sl.slope/sl.stderr})
    out["ca_past_h_slopes"] = pd.DataFrame(res)
    # 3. quintiles of past7 in CA, grid 7
    s = ca[ca["pos"] % 7 == 0].dropna(subset=["past7", "ex7"]).copy()
    s["q"] = pd.qcut(s["past7"], 5, labels=False)
    out["ca_quintiles"] = s.groupby("q").agg(n=("ex7", "size"), past7=("past7", "mean"),
                                            ex7=("ex7", "mean"), fwd7=("fwd7", "mean"),
                                            tstat=("ex7", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    # 4. by coin in CA
    res = []
    for coin, t in s.groupby("coin"):
        if len(t) < 8: continue
        sl = stats.linregress(t["past7"], t["ex7"])
        res.append({"coin": coin, "n": len(t), "slope": sl.slope, "t": sl.slope/sl.stderr,
                    "ex7_rise": t.loc[t.past7 > 0, "ex7"].mean(), "ex7_fall": t.loc[t.past7 <= 0, "ex7"].mean()})
    out["ca_by_coin"] = pd.DataFrame(res)
    # 5. by year
    s["year"] = [None]*len(s)
    yrs = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            yrs[(coin, w)] = pd.to_datetime(b["timestamp"]).dt.year.values
    s["year"] = [yrs[(c, w)][p] for c, w, p in zip(s["coin"], s["win"], s["pos"])]
    out["ca_by_year"] = s.groupby("year").apply(lambda t: pd.Series({"n": len(t),
        "corr": t["past7"].corr(t["ex7"]), "ex7_rise": t.loc[t.past7 > 0, "ex7"].mean(),
        "ex7_fall": t.loc[t.past7 <= 0, "ex7"].mean()}))
    # 6. regime drift in CA
    out["ca_mean_ex7_all"] = float(s["ex7"].mean())
    out["ca_mean_fwd7_all"] = float(s["fwd7"].mean())
    out["ca_n"] = len(s)
    return out
