def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # normal drift per horizon, pooled over windows
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20, min_periods=20).mean()
            sc = r1 / mabs
            hi = b["high"].astype(float).rolling(20, min_periods=20).max()
            lo = b["low"].astype(float).rolling(20, min_periods=20).min()
            rpos = (c - lo) / (hi - lo)
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            for h in [1, 2, 3, 5, 7, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                for i in idx:
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     fwd=fwd.iloc[i], reg=bool(reg.iloc[i]), r1=r1.iloc[i],
                                     sc=sc.iloc[i], rpos=rpos.iloc[i],
                                     fc=float(b["forecast"].iloc[i]) if pd.notna(b["forecast"].iloc[i]) else 0.0,
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    drift = d.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["un"] = d["fwd"] - d["drift"]
    out = {}
    def slope_t(x, y, g):
        x = np.asarray(x, float); y = np.asarray(y, float)
        X = np.column_stack([np.ones_like(x), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        G = pd.Series(range(len(g))).groupby(np.asarray(g)).apply(list)
        meat = np.zeros((2, 2))
        for ix in G:
            s = (X[ix] * e[ix, None]).sum(0); meat += np.outer(s, s)
        n = len(G)
        V = XtXi @ meat @ XtXi * n / (n - 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(x)
    res = []
    for h in [1, 2, 3, 5, 7, 10]:
        s = d[(d.h == h) & d.reg & (d.r1 < 0) & d.sc.notna()]
        b_, t_, n_ = slope_t(-s.sc, s.un, s.ts)
        s2 = d[(d.h == h) & d.reg & d.rpos.notna()]
        b2, t2, n2 = slope_t(-s2.rpos, s2.un, s2.ts)
        s3 = s2[s2.r1 < 0]
        b3, t3, n3 = slope_t(-s3.rpos, s3.un, s3.ts)
        res.append(dict(h=h, n_down=n_, slope_fall=b_, t_fall=t_, mean_un_down=s.un.mean(),
                        n_rpos=n2, t_rpos_all=t2, n_rpos_down=n3, slope_rpos_down=b3, t_rpos_down=t3))
    out["by_horizon_regime_downdays"] = pd.DataFrame(res)
    s = d[(d.h == 3) & d.reg & (d.r1 < 0) & d.sc.notna()].copy()
    s["q"] = pd.qcut(-s.sc, 4, labels=["q1small", "q2", "q3", "q4big"])
    out["h3_fall_quartile"] = s.groupby("q", observed=True)["un"].agg(["mean", "count", "std"])
    s["rq"] = pd.qcut(s.rpos, 3, labels=["low", "mid", "high"])
    out["h3_down_rangepos_tercile"] = s.groupby("rq", observed=True)["un"].agg(["mean", "count"])
    out["h3_by_coin"] = s.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), mean_un=g.un.mean(),
        corr=np.corrcoef(-g.sc, g.un)[0, 1] if len(g) > 3 else np.nan)))
    out["h3_by_year"] = s.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), mean_un=g.un.mean(),
        corr=np.corrcoef(-g.sc, g.un)[0, 1] if len(g) > 3 else np.nan)))
    s5 = d[(d.h == 5) & d.reg & (d.r1 < 0) & d.sc.notna()].copy()
    s5["q"] = pd.qcut(-s5.sc, 4, labels=["q1small", "q2", "q3", "q4big"])
    out["h5_fall_quartile"] = s5.groupby("q", observed=True)["un"].agg(["mean", "count"])
    return out
