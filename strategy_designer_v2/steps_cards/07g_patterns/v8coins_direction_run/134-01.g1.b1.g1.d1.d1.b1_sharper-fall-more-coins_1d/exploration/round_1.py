def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 20
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd
            fwd = c.shift(-H) / c - 1
            fwd5 = c.shift(-5) / c - 1
            n = len(b)
            # situation: sharp fall 2 days back, no close above it since
            zlag = z.shift(2)
            hi3 = c.rolling(3).max()
            failed = (c.shift(2) >= hi3 - 1e-12)
            slide = (c / c.shift(2) - 1) / sd
            ret5 = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            ret20 = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            for i in range(0, n, H):
                rows.append(dict(coin=coin, w=w, i=i, fwd=fwd.iloc[i], fwd5=fwd5.iloc[i],
                                 z=z.iloc[i], zlag=zlag.iloc[i], failed=bool(failed.iloc[i]),
                                 slide=slide.iloc[i], ret5=ret5.iloc[i], ret20=ret20.iloc[i],
                                 sd=sd.iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday(),
                                 year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    g = pd.DataFrame(rows).dropna(subset=["fwd"])
    drift = g.groupby("coin")["fwd"].mean()
    g["unus"] = g["fwd"] - g["coin"].map(drift)
    g["reg"] = g["trend"] + " " + g["agit"]
    out = {}
    def summ(df, col="unus"):
        x = df[col].dropna()
        if len(x) < 3: return pd.Series({"n": len(x)})
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std()/np.sqrt(len(x)))})
    out["by_regime"] = g.groupby("reg").apply(summ)
    # all-day (overlapping-free per situation: every bar where situation holds, but sample by grid via day position) -> use event rows on every bar, dedupe within 20 bars
    ev = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); r1 = c.pct_change(); sd = r1.rolling(20).std(); z = r1/sd
            fwd = c.shift(-H)/c - 1
            hi3 = c.rolling(3).max()
            last = -999
            for i in range(2, len(b)-H):
                zl = z.iloc[i-2]
                if pd.notna(zl) and zl <= -2 and i - last >= H:
                    last = i
                    ev.append(dict(coin=coin, fwd=fwd.iloc[i], zl=zl,
                                   failed=bool(c.iloc[i-2] >= hi3.iloc[i]-1e-12),
                                   slide=(c.iloc[i]/c.iloc[i-2]-1)/sd.iloc[i-2],
                                   reg=b["regime_trend"].iloc[i]+" "+b["regime_agitation"].iloc[i],
                                   year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    e = pd.DataFrame(ev)
    e["unus"] = e["fwd"] - e["coin"].map(drift)
    out["sharpfall_by_reg_failed"] = e.groupby(["reg","failed"]).apply(summ)
    e["slide_q"] = pd.qcut(e["slide"], 3, labels=["deep","mid","rebound"])
    out["sharpfall_by_slide"] = e.groupby("slide_q").apply(summ)
    out["sharpfall_by_year"] = e.groupby("year").apply(summ)
    # grid: by recent 20d return tercile within regime
    g["r20q"] = g.groupby("reg")["ret20"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["grid_reg_by_ret20"] = g.groupby(["reg","r20q"]).apply(summ)
    g["sdq"] = pd.qcut(g["sd"], 4, labels=False)
    out["grid_by_vol_q"] = g.groupby("sdq").apply(summ)
    out["grid_by_wd"] = g.groupby("wd").apply(summ, col="fwd5")
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w; dd.append(d)
    D = pd.concat(dd)
    out["book_by_w"] = D.groupby("w")["book_return"].agg(["count","mean","sum"])
    out["coins_grid_n"] = g.groupby("coin").size()
    return out
