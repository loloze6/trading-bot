def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = b["high"] - b["low"]
            ratio = rng / rng.rolling(20).mean()
            body = (b["close"] - b["open"]) / b["open"]
            loc = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            ret1 = b["close"].pct_change()
            usual = rng.rolling(20).mean() / b["close"]
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for h in H:
                fwd = b["close"].shift(-h) / b["close"] - 1
                idx = np.arange(0, len(b), h)
                for i in idx:
                    if i >= len(b) or pd.isna(fwd.iloc[i]) or pd.isna(ratio.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, ra=bool(ra.iloc[i]),
                                     ratio=ratio.iloc[i], down=body.iloc[i] < 0,
                                     loc=loc.iloc[i], ret1=ret1.iloc[i],
                                     ex=fwd.iloc[i] - drift[(coin, h)], tot=fwd.iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    ra = df[df.ra]
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), mean_tot=g.tot.mean(),
                              t=stats.ttest_1samp(g.ex, 0).statistic if len(g) > 2 else np.nan))
    ra = ra.copy()
    ra["rq"] = ra.groupby("h")["ratio"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["RA by h x ratio quartile"] = ra.groupby(["h", "rq"]).apply(summ).unstack("rq")["mean_ex"].join(
        ra.groupby(["h", "rq"]).apply(summ).unstack("rq")["t"], lsuffix="_ex", rsuffix="_t")
    out["RA by h x down"] = ra.groupby(["h", "down"]).apply(summ)
    ra5 = ra[ra.h == 5]
    out["RA h5 down x ratio quartile"] = ra5.groupby(["down", "rq"]).apply(summ)
    ra5c = ra5.copy()
    ra5c["lq"] = pd.qcut(ra5c["loc"], 3, labels=False, duplicates="drop")
    out["RA h5 close loc tercile"] = ra5c.groupby("lq").apply(summ)
    ra5c["r1q"] = pd.qcut(ra5c["ret1"], 4, labels=False, duplicates="drop")
    out["RA h5 day return quartile"] = ra5c.groupby("r1q").apply(summ)
    out["RA h5 by coin"] = ra5.groupby("coin").apply(summ)
    out["RA h5 by window"] = ra5.groupby("win").apply(summ)
    out["corr ratio vs ex RA by h"] = ra.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g.ratio, g.ex), index=["rho", "p"]))
    out["corr ret1 vs ex RA by h"] = ra.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g.ret1, g.ex), index=["rho", "p"]))
    out["all regimes h5 ratio quartile"] = df[df.h == 5].assign(rq=lambda d: pd.qcut(d.ratio, 4, labels=False)).groupby(["ra", "rq"]).apply(summ)
    return out
