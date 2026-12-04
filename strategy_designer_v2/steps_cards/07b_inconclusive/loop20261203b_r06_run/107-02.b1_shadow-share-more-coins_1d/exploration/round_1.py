def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            o, h, l, c = df.open.values, df.high.values, df.low.values, df.close.values
            rng = h - l
            share = np.where(rng > 0, (np.minimum(o, c) - l) / np.where(rng > 0, rng, 1), np.nan)
            ret1 = np.log(c[1:] / c[:-1]) if len(c) > 1 else np.array([])
            # usual swing: 20-day std of daily returns (within window)
            r = pd.Series(np.r_[np.nan, c[1:] / c[:-1] - 1])
            vol20 = r.rolling(20, min_periods=10).std().values
            shadow_vol = (np.minimum(o, c) - l) / c / vol20
            ra = (df.regime_trend.values == "rising") & (df.regime_agitation.values == "agitated")
            dayret = c / o - 1
            ret5past = pd.Series(c).pct_change(5).values
            for H in (1, 3, 5, 10):
                for i in range(0, len(df) - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, i=i, ra=ra[i], share=share[i],
                                     shvol=shadow_vol[i], fwd=c[i + H] / c[i] - 1,
                                     dayret=dayret[i], past5=ret5past[i],
                                     year=pd.Timestamp(df.timestamp.iloc[i]).year,
                                     day=str(pd.Timestamp(df.timestamp.iloc[i]).date())))
    X = pd.DataFrame(rows)
    X["mean"] = X.groupby(["coin", "H"]).fwd.transform("mean")
    X["ex"] = X.fwd - X["mean"]
    R = X[X.ra].dropna(subset=["share"])

    def slope_t(d, col="share"):
        d = d.dropna(subset=[col, "ex"])
        if len(d) < 10: return (np.nan, np.nan, len(d))
        x = d[col] - d[col].mean(); y = d.ex
        b = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b * x
        g = (x * e).groupby(d.day).sum()
        se = np.sqrt((g ** 2).sum() * len(g) / (len(g) - 1)) / (x * x).sum()
        return (b, b / se, len(g))

    res = []
    for H in (1, 3, 5, 10):
        d = R[R.H == H]
        for col in ("share", "shvol"):
            b, t, n = slope_t(d, col)
            res.append(dict(H=H, x=col, slope=b, t=t, days=n))
    out["slope by horizon and measure"] = pd.DataFrame(res)

    d3 = R[R.H == 3].copy()
    d3["tq"] = pd.qcut(d3.share.rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["H3 tercile share"] = d3.groupby("tq").ex.agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    d3["vq"] = pd.qcut(d3.shvol.rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["H3 tercile shadow/vol"] = d3.dropna(subset=["shvol"]).groupby("vq").ex.agg(["mean", "count"])
    out["H3 by coin"] = pd.DataFrame({c: dict(zip(["slope", "t", "days"], slope_t(g))) for c, g in d3.groupby("coin")}).T
    out["H3 by year"] = pd.DataFrame({y: dict(zip(["slope", "t", "days"], slope_t(g))) for y, g in d3.groupby("year")}).T
    d3["updn"] = np.where(d3.dayret > 0, "up day", "down day")
    out["H3 by day colour"] = pd.DataFrame({k: dict(zip(["slope", "t", "days"], slope_t(g))) for k, g in d3.groupby("updn")}).T
    d3["p5"] = np.where(d3.past5 > 0, "past5 up", "past5 down")
    out["H3 by past5"] = pd.DataFrame({k: dict(zip(["slope", "t", "days"], slope_t(g))) for k, g in d3.dropna(subset=["past5"]).groupby("p5")}).T
    out["H3 regime mean ex"] = float(d3.ex.mean())
    out["H3 all mean ex in RA (all bars)"] = float(X[(X.H == 3) & X.ra].ex.mean())
    out["n cases H3"] = len(d3)
    return out
