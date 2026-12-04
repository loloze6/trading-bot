def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            # features from closes (within window)
            lo30 = c.rolling(30, min_periods=30).min()
            hi30 = c.rolling(30, min_periods=30).max()
            def bsl(x):
                return len(x) - 1 - int(np.argmin(x[::-1][::-1])) if False else (len(x) - 1 - (len(x) - 1 - int(np.argmin(x[::-1]))))
            dsl = c.rolling(30, min_periods=30).apply(lambda x: (len(x) - 1) - (len(x) - 1 - int(np.argmin(x[::-1]))), raw=True)
            # dsl: days since the latest 30-day low
            r1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            bounce = c / lo30 - 1
            depth = c / hi30 - 1
            vol20 = r1.rolling(20).std()
            rng = (b["high"] - b["low"]).astype(float)
            clv = ((c - b["low"]) / rng.replace(0, np.nan)).astype(float)
            wid = (rng / c) / (rng / c).rolling(20).mean()
            vrat = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
            ts = pd.to_datetime(b["timestamp"])
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            df = pd.DataFrame(dict(coin=coin, win=w, fwd=fwd, dsl=dsl, r1=r1, r5=r5, r20=r20,
                                   bounce=bounce, depth=depth, vol20=vol20, clv=clv, wid=wid, vrat=vrat,
                                   wd=ts.dt.weekday, yr=ts.dt.year, reg=reg,
                                   alloc=b["postRebalance_current_allocation"].astype(float)))
            g = df.iloc[::H]
            allgrid.append(g)
    G = pd.concat(allgrid)
    G = G.dropna(subset=["fwd"])
    drift = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(drift)
    R = G[G.reg].copy()
    out = {}
    out["n_by_coin_regime"] = R.groupby("coin")["ex"].agg(["count", "mean"])
    out["drift"] = drift
    res = []
    for f in ["dsl", "r1", "r5", "r20", "bounce", "depth", "vol20", "clv", "wid", "vrat"]:
        s = R.dropna(subset=[f])
        q = pd.qcut(s[f].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        m = s.groupby(q)["ex"].mean()
        a = s[q == "hi"]["ex"]; z = s[q == "lo"]["ex"]
        t = stats.ttest_ind(a, z, equal_var=False).statistic
        rho = stats.spearmanr(s[f], s["ex"]).correlation
        res.append(dict(f=f, n=len(s), lo=m["lo"], mid=m["mid"], hi=m["hi"], t_hi_lo=t, rho=rho))
    out["thirds_in_regime"] = pd.DataFrame(res).set_index("f")
    out["by_year"] = R.groupby("yr")["ex"].agg(["count", "mean"])
    out["by_weekday"] = R.groupby("wd")["ex"].agg(["count", "mean"])
    # dsl buckets
    R["dslb"] = pd.cut(R["dsl"], [-1, 0, 2, 6, 14, 29])
    out["dsl_buckets"] = R.groupby("dslb")["ex"].agg(["count", "mean", "std"])
    # interaction: fresh low (dsl<=2) by r5 halves
    fr = R[R.dsl <= 2]
    out["fresh_by_r5_half"] = fr.groupby(fr["r5"] > fr["r5"].median())["ex"].agg(["count", "mean"])
    out["fresh_by_vol_half"] = fr.groupby(fr["vrat"] > fr["vrat"].median())["ex"].agg(["count", "mean"])
    out["all_regime_mean_ex"] = float(R["ex"].mean())
    return out
