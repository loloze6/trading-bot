def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    gridrows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20, min_periods=20).std()
            z1 = r / vol
            z1_lag2 = z1.shift(2)
            slide = (c / c.shift(2) - 1) / vol
            fwd = c.shift(-H) / c - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "z1": z1, "z1l2": z1_lag2, "slide": slide, "fwd": fwd,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "alloc": b["postRebalance_current_allocation"].astype(float).values,
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                               "vol": vol})
            df["cell"] = df["pos"] // H
            rows.append(df)
            g = df[df["pos"] % H == 0]
            gridrows.append(g)
    A = pd.concat(rows, ignore_index=True)
    G = pd.concat(gridrows, ignore_index=True)
    drift = G.dropna(subset=["fwd"]).groupby("coin")["fwd"].mean()
    A["drift"] = A["coin"].map(drift)
    A["ex"] = A["fwd"] - A["drift"]
    A["reg"] = A["trend"].astype(str) + " " + A["agit"].astype(str)
    usual = G.dropna(subset=["fwd"]).groupby("coin")["fwd"].std()
    A["usual"] = A["coin"].map(usual)
    out = {}
    out["coins_bars_by_regime"] = A.groupby("reg").size()

    def cases(mask):
        s = A[mask & A["ex"].notna()]
        s = s.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
        return s

    def summ(s, sign=-1):
        if len(s) < 3:
            return pd.Series({"n": len(s)})
        v = sign * s["ex"]
        t = v.mean() / (v.std() / np.sqrt(len(v))) if v.std() > 0 else np.nan
        return pd.Series({"n": len(s), "mean_short_ex": v.mean(), "t": t,
                          "strength": (v / s["usual"]).mean()})

    # sharp fall 2 days back, slide vs rebound, by regime
    sf = A["z1l2"] <= -2
    res = {}
    for reg in A["reg"].unique():
        m = A["reg"] == reg
        res[(reg, "slide")] = summ(cases(sf & m & (A["slide"] < 0)))
        res[(reg, "rebound")] = summ(cases(sf & m & (A["slide"] >= 0)))
    out["sharpfall_by_regime_short"] = pd.DataFrame(res).T
    # slide without sharp fall (control), by regime
    res = {}
    for reg in A["reg"].unique():
        m = A["reg"] == reg
        res[(reg, "slide<-1 nofall")] = summ(cases((A["z1l2"] > -1) & m & (A["slide"] < -1)))
    out["slide_nofall_by_regime"] = pd.DataFrame(res).T
    # mirror: sharp rise then further rise (long), by regime
    sr = A["z1l2"] >= 2
    res = {}
    for reg in A["reg"].unique():
        m = A["reg"] == reg
        res[(reg, "rise_cont")] = summ(cases(sr & m & (A["slide"] > 0)), sign=1)
        res[(reg, "rise_fade")] = summ(cases(sr & m & (A["slide"] <= 0)), sign=1)
    out["sharprise_by_regime_long"] = pd.DataFrame(res).T
    # 1-day z bins, all regimes, next 10d excess (long sign)
    s = A[A["ex"].notna() & A["z1"].notna()].copy()
    s = s[s["pos"] % H == 0]
    s["zb"] = pd.cut(s["z1"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    out["z1_bins_grid_long_ex"] = s.groupby(["zb"], observed=True)["ex"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    s["vb"] = s.groupby("coin")["vol"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
    out["vol_tercile_by_regime_long_ex"] = s.groupby(["reg", "vb"])["ex"].agg(["count", "mean"]).round(4)
    # weekday daily returns, all bars
    A["r1n"] = A.groupby(["coin", "win"])["fwd"].transform(lambda x: x)  # placeholder
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd = d.copy(); dd["coin"] = coin; dd["win"] = w
            D.append(dd)
    D = pd.concat(D, ignore_index=True)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["weekday_coin_return"] = D.groupby("wd")["coin_return"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    # book: positions
    pos = A[A["alloc"].abs() > 1e-9]
    out["book_alloc_bars_by_reg"] = pos.groupby("reg").size()
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            tt = t.copy(); tt["coin"] = coin; T.append(tt)
    if T:
        T = pd.concat(T, ignore_index=True)
        out["trades"] = T.groupby("side")["net_profit_loss_percent"].agg(["count", "mean", "median", "std"])
        out["trades_by_coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean"])
    return out
