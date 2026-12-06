def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            low3 = c.rolling(3, min_periods=3).min()
            high3 = c.rolling(3, min_periods=3).max()
            push = (c - low3) / low3 / sd30
            pull = (high3 - c) / high3 / sd30
            ret1 = r1 / sd30
            ret5 = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            ret10 = (c / c.shift(10) - 1) / (sd30 * np.sqrt(10))
            hi20 = c.rolling(20, min_periods=20).max(); lo20 = c.rolling(20, min_periods=20).min()
            pos20 = (c - lo20) / (hi20 - lo20)
            rng = (b["high"] - b["low"]).astype(float)
            clv = (c - b["low"]) / rng.replace(0, np.nan)
            wid = rng / c / sd30
            vol_ratio = sd30 / r1.rolling(90, min_periods=60).std()
            volz = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            fwd = c.shift(-H) / c - 1
            grid = (np.arange(len(b)) % H) == 0
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            df = pd.DataFrame(dict(coin=coin, win=w, ts=pd.to_datetime(b["timestamp"]), push=push, pull=pull,
                                   ret1=ret1, ret5=ret5, ret10=ret10, pos20=pos20, clv=clv, wid=wid,
                                   vr=vol_ratio, volz=volz, fwd=fwd, grid=grid, ra=ra,
                                   alloc=b["postRebalance_current_allocation"].astype(float)))
            rows.append(df)
    A = pd.concat(rows)
    allg = A[A.grid & A.fwd.notna()]
    drift = allg.groupby("coin").fwd.mean()
    A["ex"] = A.fwd - A.coin.map(drift)
    G = A[A.grid & A.ra & A.ex.notna()].copy()
    out = {}
    out["n_ra_grid"] = len(G)
    out["ra_mean_ex"] = float(G.ex.mean())
    out["ra_t"] = float(stats.ttest_1samp(G.ex, 0).statistic)
    res = []
    for f in ["push", "pull", "ret1", "ret5", "ret10", "pos20", "clv", "wid", "vr", "volz"]:
        d = G[[f, "ex"]].dropna()
        if len(d) < 30: continue
        rho, p = stats.spearmanr(d[f], d.ex)
        q = pd.qcut(d[f], 4, labels=False, duplicates="drop")
        m = d.groupby(q).ex.mean()
        res.append(dict(feat=f, n=len(d), rho=round(rho, 3), p=round(p, 4),
                        q1=round(m.iloc[0]*100, 2), q2=round(m.iloc[1]*100, 2) if len(m)>1 else np.nan,
                        q3=round(m.iloc[2]*100, 2) if len(m)>2 else np.nan, q4=round(m.iloc[-1]*100, 2),
                        t_q4q1=round(stats.ttest_ind(d.ex[q==q.max()], d.ex[q==0], equal_var=False).statistic, 2)))
    out["features_quartiles_pct"] = pd.DataFrame(res)
    G["wd"] = G.ts.dt.dayofweek
    out["weekday"] = G.groupby("wd").ex.agg(["count", "mean"])
    G["yr"] = G.ts.dt.year
    out["by_year"] = G.groupby("yr").ex.agg(["count", "mean"])
    out["by_coin"] = G.groupby("coin").ex.agg(["count", "mean"])
    # push quartiles by year
    q = pd.qcut(G.push, 4, labels=False, duplicates="drop")
    out["push_q_by_coin"] = G.groupby(["coin", q]).ex.mean().unstack()
    q5 = pd.qcut(G.ret5, 4, labels=False, duplicates="drop")
    out["ret5_q_by_coin"] = G.groupby(["coin", q5]).ex.mean().unstack()
    # book
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            D.append(d.assign(coin=coin, win=w))
    D = pd.concat(D)
    out["book_days"] = D.book_return.describe()
    return out
