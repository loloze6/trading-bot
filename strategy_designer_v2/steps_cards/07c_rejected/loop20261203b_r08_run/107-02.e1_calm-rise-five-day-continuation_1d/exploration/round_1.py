def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        # coin's mean h-bar return over all windows, non-overlapping grid
        for h in (3, 5, 10, 20):
            rs = []
            for w, df in wins.items():
                c = df["close"].reset_index(drop=True)
                idx = np.arange(0, len(c) - h, h)
                rs += list((c.values[idx + h] / c.values[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            c = d["close"]
            ret1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            up20 = (ret1 > 0).astype(float).rolling(20).mean()
            up10 = (ret1 > 0).astype(float).rolling(10).mean()
            # largest single day share of 20d gain proxy: max day return over 20 days
            maxday20 = ret1.rolling(20).max()
            vol20 = ret1.rolling(20).std()
            rc = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            for h in (3, 5, 10, 20):
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not rc.iloc[i]:
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, year=pd.Timestamp(d["timestamp"].iloc[i]).year,
                                     r5=r5.iloc[i], r20=r20.iloc[i], up20=up20.iloc[i], up10=up10.iloc[i],
                                     maxday=maxday20.iloc[i], vol20=vol20.iloc[i],
                                     ex=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)],
                                     tot=c.iloc[i + h] / c.iloc[i] - 1))
    R = pd.DataFrame(rows).dropna()
    out = {}
    # 1. by horizon: mean excess all rising calm cases, and slope on r5, up20
    hs = []
    for h, g in R.groupby("h"):
        s5 = stats.linregress(g["r5"], g["ex"])
        su = stats.linregress(g["up20"], g["ex"])
        s20 = stats.linregress(g["r20"], g["ex"])
        hs.append(dict(h=h, n=len(g), mean_ex=g["ex"].mean(), t_mean=g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g))),
                       t_r5=s5.slope / s5.stderr, t_r20=s20.slope / s20.stderr, t_up20=su.slope / su.stderr))
    out["by_horizon"] = pd.DataFrame(hs)
    g = R[R.h == 10].copy()
    g["q5"] = pd.qcut(g["r5"], 4, labels=False)
    out["h10_by_r5_quartile"] = g.groupby("q5").agg(n=("ex", "size"), r5=("r5", "mean"), ex=("ex", "mean"), tot=("tot", "mean"))
    g["qu"] = pd.qcut(g["up20"].rank(method="first"), 4, labels=False)
    out["h10_by_up20_quartile"] = g.groupby("qu").agg(n=("ex", "size"), up20=("up20", "mean"), r20=("r20", "mean"), ex=("ex", "mean"), tot=("tot", "mean"))
    # multivariate: ex ~ up20 + r20, h=10 and h=5, h=20
    mv = []
    for h in (5, 10, 20):
        gg = R[R.h == h]
        X = np.column_stack([np.ones(len(gg)), gg["up20"], gg["r20"]])
        y = gg["ex"].values
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ b
        s2 = res @ res / (len(y) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        mv.append(dict(h=h, n=len(gg), b_up20=b[1], t_up20=b[1] / se[1], b_r20=b[2], t_r20=b[2] / se[2]))
    out["mv_up20_r20"] = pd.DataFrame(mv)
    out["h10_by_coin"] = g.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"),
                                               corr_r5=("ex", lambda s: np.corrcoef(s, g.loc[s.index, "r5"])[0, 1]),
                                               corr_up20=("ex", lambda s: np.corrcoef(s, g.loc[s.index, "up20"])[0, 1]))
    out["h10_by_year"] = g.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"),
                                               corr_r5=("ex", lambda s: np.corrcoef(s, g.loc[s.index, "r5"])[0, 1]))
    # r5 negative vs positive
    out["h10_r5_sign"] = g.groupby(g["r5"] > 0).agg(n=("ex", "size"), ex=("ex", "mean"), sd=("ex", "std"))
    return out
