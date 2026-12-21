def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            sc = (c / c.shift(20) - 1) / (sd20 * np.sqrt(20))
            scz = (sc - sc.rolling(60, min_periods=20).mean()) / sc.rolling(60, min_periods=20).std()
            f10 = c.shift(-10) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), 10):
                rows.append(dict(coin=coin, w=w, wn=int(w[1:]), sc=sc.iloc[i], scz=scz.iloc[i], f10=f10.iloc[i],
                                 agit=b["regime_agitation"].iloc[i], trend=b["regime_trend"].iloc[i],
                                 day=ts.iloc[i].normalize(), year=ts.iloc[i].year))
    g = pd.DataFrame(rows).dropna(subset=["f10", "sc"])
    g["ex"] = g["f10"] - g.groupby("coin")["f10"].transform("mean")
    out = {}
    def clus(df, x, y="ex"):
        df = df.dropna(subset=[x, y]).copy()
        X = np.column_stack([np.ones(len(df)), df[x].values]); Y = df[y].values
        beta = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ beta
        XtXi = np.linalg.inv(X.T @ X); meat = np.zeros((2, 2))
        for _, idx in df.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = df["day"].nunique(); n = len(df)
        V = XtXi @ meat @ XtXi * G / (G - 1) * (n - 1) / (n - 2)
        return f"slope {beta[1]:.4f} t {beta[1]/np.sqrt(V[1,1]):.2f} n {n} days {G}"
    calm = g[g.agit == "calm"]
    out["calm raw sc slope"] = clus(calm, "sc")
    out["calm z sc slope"] = clus(calm, "scz")
    out["calm raw sc slope early w1-9"] = clus(calm[calm.wn <= 9], "sc")
    out["calm raw sc slope late w10-18"] = clus(calm[calm.wn >= 10], "sc")
    out["calm raw sc slope LTC"] = clus(calm[calm.coin == "LTCUSD"], "sc")
    out["calm raw sc slope not LTC"] = clus(calm[calm.coin != "LTCUSD"], "sc")
    out["agitated raw sc slope"] = clus(g[g.agit == "agitated"], "sc")
    out["all raw sc slope"] = clus(g, "sc")
    # calm minus agitated excess, clustered by day means
    dm = g[g.agit.isin(["calm", "agitated"])].groupby(["day", "agit"])["ex"].mean().unstack()
    out["calm vs agit by year"] = g[g.agit.isin(["calm","agitated"])].groupby(["year","agit"])["ex"].mean().unstack().round(4)
    a, b_ = dm["calm"].dropna(), dm["agitated"].dropna()
    tt = stats.ttest_ind(a, b_, equal_var=False)
    out["calm minus agitated (day means)"] = f"{a.mean()-b_.mean():.4f} t {tt.statistic:.2f} ndays {len(a)},{len(b_)}"
    # weekday, day-clustered (mean across coins per day)
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["wn"] = int(w[1:]); dd.append(x)
    D = pd.concat(dd); D["day"] = pd.to_datetime(D["day"]); D["wd"] = D["day"].dt.weekday
    D = D.dropna(subset=["coin_return"])
    per_day = D.groupby(["day"]).agg(r=("coin_return", "mean"), wd=("wd", "first")).reset_index()
    wt = per_day.groupby("wd")["r"].agg(["mean", "count", "std"]); wt["t"] = wt["mean"]/(wt["std"]/np.sqrt(wt["count"]))
    out["weekday day-mean ret"] = wt.round(5)
    per_day["fri_sat"] = per_day.wd.isin([4, 5])
    per_day["year"] = per_day.day.dt.year
    out["fri+sat minus rest by year"] = per_day.groupby(["year", "fri_sat"])["r"].mean().unstack().round(5)
    D["fs"] = D.wd.isin([4, 5])
    out["fri+sat minus rest by coin"] = D.groupby(["coin", "fs"])["coin_return"].mean().unstack().round(5)
    # weekend by regime
    bars_reg = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            t = pd.to_datetime(b["timestamp"]).dt.normalize()
            bars_reg.append(pd.DataFrame({"coin": coin, "day": t, "agit": b["regime_agitation"].shift(1).values,
                                          "trend": b["regime_trend"].shift(1).values}))
    R = pd.concat(bars_reg)
    M = D.merge(R, on=["coin", "day"], how="left")
    out["fri+sat by agitation"] = M.groupby(["agit", "fs"])["coin_return"].agg(["mean", "count"]).round(5)
    out["fri+sat by trend"] = M.groupby(["trend", "fs"])["coin_return"].agg(["mean", "count"]).round(5)
    return out
