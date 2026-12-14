def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean returns on grids per horizon over all windows
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(b)
            r1 = pd.Series(c).pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            z = (r1 / sd).values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for i in range(0, n, 3):
                rec = {"coin": coin, "win": w, "year": yr[i], "fc": float(b["forecast"].iloc[i]),
                       "reg": (b["regime_trend"].iloc[i] == "falling") and (b["regime_agitation"].iloc[i] == "agitated"),
                       "z": z[i]}
                for h in (1, 2, 3, 5, 10):
                    rec[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rec["r2_3"] = c[i + 3] / c[i + 1] - 1 if i + 3 < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in ("r1", "r2", "r3", "r5", "r10", "r2_3"):
        df["x" + h] = df[h] - df.groupby("coin")[h].transform("mean")
    cases = df[(df.fc > 0) & df.r3.notna()].copy()
    out = {}
    def reg(d, y="xr3", x="fc"):
        d = d[[x, y]].dropna()
        if len(d) < 5:
            return pd.Series({"n": len(d)})
        s = stats.linregress(d[x], d[y])
        return pd.Series({"n": len(d), "slope": s.slope, "t_slope": s.slope / s.stderr,
                          "mean_x": d[y].mean(), "t_mean": d[y].mean() / (d[y].std() / np.sqrt(len(d)))})
    out["by_horizon"] = pd.DataFrame({h: reg(cases, "x" + h) for h in ("r1", "r2", "r3", "r2_3", "r5", "r10")}).T
    out["by_coin"] = cases.groupby("coin").apply(reg)
    out["by_year"] = cases.groupby("year").apply(reg)
    cases["q"] = pd.qcut(cases.fc.rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["by_fc_quartile"] = cases.groupby("q").agg(n=("xr3", "size"), fc=("fc", "mean"), z=("z", "mean"),
                                                   xr1=("xr1", "mean"), xr3=("xr3", "mean"), xr5=("xr5", "mean"),
                                                   xr10=("xr10", "mean"), share_up3=("r3", lambda s: (s > 0).mean()))
    # raw scaled fall in regime, all falls (not only forecast>0)
    fa = df[df.reg & (df.z < 0)].copy()
    fa["fall"] = -fa["z"]
    out["regime_falls_raw_z"] = pd.DataFrame({h: reg(fa, "x" + h, "fall") for h in ("r1", "r3", "r5", "r10")}).T
    fa["zq"] = pd.qcut(fa.fall.rank(method="first"), 4, labels=["z1", "z2", "z3", "z4"])
    out["regime_falls_by_zq"] = fa.groupby("zq").agg(n=("xr3", "size"), fall=("fall", "mean"),
                                                     xr1=("xr1", "mean"), xr3=("xr3", "mean"), xr5=("xr5", "mean"),
                                                     xr10=("xr10", "mean"))
    # other regimes for comparison: falls by agitation
    df["agit"] = df.index.map(lambda i: None)
    return out
