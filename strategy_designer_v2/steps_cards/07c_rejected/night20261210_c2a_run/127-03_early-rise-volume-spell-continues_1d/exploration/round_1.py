def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean 5-bar and 10-bar return over all windows grid
        g5 = []; g10 = []; g20 = []
        for w, b in wins.items():
            c = b["close"].values
            for h, g in ((5, g5), (10, g10), (20, g20)):
                for i in range(0, len(c) - h, h):
                    g.append(c[i + h] / c[i] - 1)
        m = {5: np.mean(g5), 10: np.mean(g10) if g10 else np.nan, 20: np.mean(g20) if g20 else np.nan}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            short = v.rolling(5).mean()
            long_ = v.shift(5).rolling(30).mean()
            lvr = np.log(short / long_)
            sma = c.rolling(20).mean()
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            dist = (c / sma - 1) / sd
            ret5p = c / c.shift(5) - 1
            n = len(b)
            for i in range(0, n - 5, 5):
                d = dict(coin=coin, w=w, i=i, lvr=lvr.iloc[i], dist=dist.iloc[i], past5=ret5p.iloc[i],
                         trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                         fc=b["forecast"].iloc[i], year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                for h in (5, 10, 20):
                    if i + h < n:
                        d["x%d" % h] = c.iloc[i + h] / c.iloc[i] - 1 - m[h]
                    else:
                        d["x%d" % h] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    def summ(s):
        s = s.dropna()
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    r = df[df.trend == "rising"].dropna(subset=["lvr", "dist"])
    r = r.assign(burst=r.lvr > 0)
    out["rising_burst_vs_not_x5"] = r.groupby("burst")["x5"].apply(summ).unstack()
    out["rising_burst_vs_not_x10"] = r.groupby("burst")["x10"].apply(summ).unstack()
    rb = r[r.burst].copy()
    rb["dist_q"] = pd.qcut(rb.dist, 5, labels=False)
    rb["lvr_q"] = pd.qcut(rb.lvr, 5, labels=False)
    out["burst_by_stretch_q"] = rb.groupby("dist_q").agg(dist=("dist", "mean"), n=("x5", "count"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"))
    out["burst_by_vol_q"] = rb.groupby("lvr_q").agg(lvr=("lvr", "mean"), n=("x5", "count"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"))
    rn = r[~r.burst].copy()
    rn["dist_q"] = pd.qcut(rn.dist, 5, labels=False)
    out["noburst_by_stretch_q"] = rn.groupby("dist_q").agg(dist=("dist", "mean"), n=("x5", "count"), x5=("x5", "mean"), x10=("x10", "mean"))
    regs = {}
    for name, sub in (("burst", rb), ("noburst", rn)):
        for var in ("lvr", "dist"):
            for h in ("x5", "x10"):
                s = sub.dropna(subset=[var, h])
                lr = stats.linregress(s[var], s[h])
                regs[f"{name}_{var}_{h}"] = {"n": len(s), "slope": lr.slope, "t": lr.slope / lr.stderr}
    out["regs"] = pd.DataFrame(regs).T
    out["burst_by_agit"] = rb.groupby("agit")["x5"].apply(summ).unstack()
    out["burst_by_coin"] = rb.groupby("coin")["x5"].apply(summ).unstack()
    out["burst_by_year"] = rb.groupby("year")["x5"].apply(summ).unstack()
    # cross: stretch high/low x vol high/low
    rb["hiS"] = rb.dist > rb.dist.median(); rb["hiV"] = rb.lvr > rb.lvr.median()
    out["burst_cross_x5"] = rb.groupby(["hiS", "hiV"])["x5"].apply(summ).unstack()
    out["burst_cross_x10"] = rb.groupby(["hiS", "hiV"])["x10"].apply(summ).unstack()
    fp = rb[rb.fc > 0].copy()
    fp["fc_q"] = pd.qcut(fp.fc, 4, labels=False, duplicates="drop")
    out["fc_q"] = fp.groupby("fc_q").agg(fc=("fc", "mean"), dist=("dist", "mean"), lvr=("lvr", "mean"), n=("x5", "count"), x5=("x5", "mean"))
    return out
