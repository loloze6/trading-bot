def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            r1 = c / c.shift(1) - 1
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            vol20 = r1.rolling(20).std()
            vol90 = r1.rolling(90, min_periods=60).std()
            lo90 = b["low"].astype(float).shift(1).rolling(90, min_periods=60).min()
            hi90 = b["high"].astype(float).shift(1).rolling(90, min_periods=60).max()
            rng = (b["high"] - b["low"]) / c
            clpos = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "fwd": fwd, "r1": r1, "r5": r5, "r20": r20,
                "volratio": vol20 / vol90, "dlo": c / lo90 - 1, "dhi": c / hi90 - 1,
                "rngz": rng / vol20, "clpos": clpos, "fc": b["forecast"].astype(float),
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "wd": ts.dt.weekday, "grid": (np.arange(len(b)) % H == 0)})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    g = d[d["grid"] & d["fwd"].notna()].copy()
    # coin's drift over all windows
    drift = g.groupby("coin")["fwd"].mean()
    g["ux"] = g["fwd"] - g["coin"].map(drift)

    def summ(x):
        n = len(x)
        m = x.mean()
        t = m / (x.std() / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": n, "mean%": 100 * m, "t": t})

    out = {}
    out["by regime"] = g.groupby("reg")["ux"].apply(summ).unstack()
    fc = g[g["reg"] == "falling calm"]
    out["FC: forecast bins"] = fc.groupby(pd.cut(fc["fc"], [-21, -10, -5, -2, -0.01, 0.01, 21]))["ux"].apply(summ).unstack()
    res = {}
    for f in ["r1", "r5", "r20", "volratio", "dlo", "dhi", "rngz", "clpos"]:
        for name, sub in [("all", g), ("FC", fc)]:
            s = sub[[f, "ux"]].dropna()
            q = pd.qcut(s[f], 5, labels=False, duplicates="drop")
            mm = s.groupby(q)["ux"].mean() * 100
            top = s.loc[q == q.max(), "ux"]; bot = s.loc[q == q.min(), "ux"]
            tt = stats.ttest_ind(top, bot, equal_var=False).statistic
            res[(f, name)] = list(mm.round(2).values) + [round(tt, 2), len(s)]
    out["quintile means % (q1..q5, t top-bot, n)"] = pd.DataFrame(res).T
    out["weekday all"] = g.groupby("wd")["ux"].apply(summ).unstack()
    # book daily by regime
    dr = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            br = b["postRebalance_total_value"].astype(float).pct_change()
            dr.append(pd.DataFrame({"reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                                    "br": br, "pos": b["postRebalance_current_allocation"].astype(float)}))
    dr = pd.concat(dr)
    out["book bar returns, falling calm"] = summ(dr.loc[dr["reg"] == "falling calm", "br"].dropna())
    return out
