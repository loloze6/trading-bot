def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allc = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "lr": lr, "mr": mr, "gap": lr - mr,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in [1, 3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            # gap over the past 3 days
            df["gap3"] = df["gap"].rolling(3).sum()
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon from non-overlapping grids
    for h in [1, 3, 5, 10]:
        g = d[(d["pos"] % h == 0)]
        dr = g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(dr)
    out = {}
    out["mr describe"] = d["mr"].describe()
    out["corr lr mr"] = float(d[["lr", "mr"]].corr().iloc[0, 1])
    # quintiles of gap (per coin standardised), horizon 3 grid
    d["gz"] = d.groupby("coin")["gap"].transform(lambda s: (s - s.mean()) / s.std())
    g3 = d[d["pos"] % 3 == 0].dropna(subset=["gap", "x3"]).copy()
    g3["q"] = pd.qcut(g3["gz"], 5, labels=False)
    out["h3 by gap quintile"] = g3.groupby("q").agg(n=("x3", "size"), mean_x3=("x3", "mean"),
                                                     gz=("gz", "mean"))
    res = {}
    for h in [1, 3, 5, 10]:
        g = d[d["pos"] % h == 0].dropna(subset=["gap", f"x{h}", "mr"])
        sl = stats.linregress(g["gz"], g[f"x{h}"])
        X = np.column_stack([np.ones(len(g)), g["gap"], g["mr"]])
        beta, *_ = np.linalg.lstsq(X, g[f"x{h}"].values, rcond=None)
        resid = g[f"x{h}"].values - X @ beta
        s2 = resid.var(ddof=3) * np.linalg.inv(X.T @ X)
        res[h] = {"n": len(g), "slope_gz": sl.slope, "t_gz": sl.slope / sl.stderr,
                  "b_gap": beta[1], "t_gap": beta[1] / np.sqrt(s2[1, 1]),
                  "b_mkt": beta[2], "t_mkt": beta[2] / np.sqrt(s2[2, 2])}
    out["slopes by horizon (x_h on gap and mkt)"] = pd.DataFrame(res).T
    # by regime, h3, sign of gap: mean x3 for gap>0 (short side, flip sign) and gap<0
    g3["side_ret"] = np.where(g3["gap"] > 0, -g3["x3"], g3["x3"])
    g3["sideg"] = np.where(g3["gap"] > 0, "outran", "lagged")
    def tt(s):
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    out["h3 reversal by side"] = g3.groupby("sideg")["side_ret"].apply(tt).unstack()
    out["h3 reversal by trend x side"] = g3.groupby(["trend", "sideg"])["side_ret"].apply(tt).unstack()
    out["h3 reversal by agit x side"] = g3.groupby(["agit", "sideg"])["side_ret"].apply(tt).unstack()
    out["h3 reversal by coin (outran)"] = g3[g3["sideg"] == "outran"].groupby("coin")["side_ret"].apply(tt).unstack()
    out["h3 reversal by year (outran)"] = g3[g3["sideg"] == "outran"].groupby("year")["side_ret"].apply(tt).unstack()
    # top tail
    top = g3[g3["gz"] > 2]
    bot = g3[g3["gz"] < -2]
    out["tails h3 x3 mean (gz>2, gz<-2)"] = pd.DataFrame({"n": [len(top), len(bot)], "mean_x3": [top["x3"].mean(), bot["x3"].mean()],
        "t": [top["x3"].mean() / (top["x3"].std() / np.sqrt(len(top))), bot["x3"].mean() / (bot["x3"].std() / np.sqrt(len(bot)))]}, index=["gz>2", "gz<-2"])
    # 3-day gap
    g10 = d[d["pos"] % 10 == 0].dropna(subset=["gap3", "x10"])
    sl = stats.linregress(g10["gap3"], g10["x10"])
    out["x10 on 3-day gap slope,t,n"] = f"{sl.slope:.4f}, {sl.slope/sl.stderr:.2f}, {len(g10)}"
    return out
