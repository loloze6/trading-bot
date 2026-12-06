def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sma = c.rolling(20).mean()
            sd = r.rolling(20).std()
            dist = (c / sma - 1) / sd
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            n = len(b)
            for h in (3, 5, 10, 20):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if i + h >= n or pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, reg=bool(reg.iloc[i]),
                                     dist=dist.iloc[i], fwd=fwd.iloc[i], yr=yr.iloc[i],
                                     day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows).dropna(subset=["dist", "fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    cc = df[df.reg]
    out = {}
    # by horizon and distance bucket
    cc = cc.copy()
    cc["bucket"] = pd.cut(cc["dist"], [-99, -2, -1, 0, 1, 2, 99])
    g = cc.groupby(["h", "bucket"], observed=True)["ex"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan])
    g.columns = ["n", "mean_ex", "t"]
    out["choppycalm_ex_by_h_bucket"] = g
    # slope of ex on dist by horizon, above and below
    res = []
    for h in (3, 5, 10, 20):
        for side, sub in (("above", cc[(cc.h == h) & (cc.dist > 0)]), ("below", cc[(cc.h == h) & (cc.dist <= 0)]), ("all", cc[cc.h == h])):
            if len(sub) > 5:
                s = stats.linregress(sub["dist"], sub["ex"])
                res.append(dict(h=h, side=side, n=len(sub), slope=s.slope, t=s.slope / s.stderr, mean_ex=sub["ex"].mean(), mean_tot=sub["fwd"].mean()))
    out["slopes"] = pd.DataFrame(res)
    # per coin, h=10, above
    sub = cc[(cc.h == 10)]
    out["coin_h10"] = sub.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), corr=x["dist"].corr(x["ex"]), ex_above=x.loc[x.dist > 0, "ex"].mean(), ex_below=x.loc[x.dist <= 0, "ex"].mean())))
    out["year_h10"] = sub.groupby("yr").apply(lambda x: pd.Series(dict(n=len(x), corr=x["dist"].corr(x["ex"]), ex_above=x.loc[x.dist > 0, "ex"].mean(), ex_below=x.loc[x.dist <= 0, "ex"].mean())))
    # outside regime for comparison
    oo = df[~df.reg]
    res = []
    for h in (3, 5, 10, 20):
        sub = oo[oo.h == h]
        s = stats.linregress(sub["dist"], sub["ex"])
        res.append(dict(h=h, n=len(sub), slope=s.slope, t=s.slope / s.stderr))
    out["outside_regime_slopes"] = pd.DataFrame(res)
    return out
