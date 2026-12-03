def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            hi = df["high"].astype(float).rolling(20, min_periods=20).max()
            lo = df["low"].astype(float).rolling(20, min_periods=20).min()
            rp = (c - lo) / (hi - lo)
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            vol20 = c.pct_change().rolling(20).std()
            yr = pd.to_datetime(df["timestamp"]).dt.year
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            n = len(df)
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                for i in idx:
                    if np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, ret=fwd.iloc[i], rp=rp.iloc[i],
                                     r5=r5.iloc[i], r20=r20.iloc[i], vol=vol20.iloc[i],
                                     reg=bool(reg.iloc[i]), year=yr.iloc[i],
                                     day=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    d["mu"] = d.groupby(["coin", "h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["mu"]
    out = {}
    g = d[d.reg & d.rp.notna()].copy()
    g["rpq"] = pd.cut(g.rp, [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01], labels=["0-.2", ".2-.4", ".4-.6", ".6-.8", ".8-1"])
    def tstat(x):
        x = x.dropna()
        return x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
    tab = g.groupby(["h", "rpq"]).agg(n=("ex", "size"), ex=("ex", "mean"), tot=("ret", "mean"),
                                       t=("ex", tstat)).reset_index()
    out["by_h_rangepos_inregime"] = tab
    # outside regime for comparison
    o = d[(~d.reg) & d.rp.notna()].copy()
    o["rpq"] = pd.cut(o.rp, [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01], labels=["0-.2", ".2-.4", ".4-.6", ".6-.8", ".8-1"])
    out["by_h_rangepos_outside"] = o.groupby(["h", "rpq"]).agg(n=("ex", "size"), ex=("ex", "mean"), t=("ex", tstat)).reset_index()
    # slope per h of ex on (1-rp) in regime
    sl = []
    for h in (1, 3, 5, 10):
        s = g[g.h == h]
        r = stats.linregress(1 - s.rp, s.ex)
        r5 = s.dropna(subset=["r5"])
        r2 = stats.linregress(-r5.r5, r5.ex)
        r20 = s.dropna(subset=["r20"])
        r3 = stats.linregress(-r20.r20, r20.ex)
        sl.append(dict(h=h, n=len(s), slope_rp=r.slope, t_rp=r.slope / r.stderr,
                       slope_neg_r5=r2.slope, t_r5=r2.slope / r2.stderr,
                       slope_neg_r20=r3.slope, t_r20=r3.slope / r3.stderr))
    out["slopes_inregime"] = pd.DataFrame(sl)
    s3 = g[g.h == 3]
    out["h3_coin_low_vs_high"] = s3.assign(low=s3.rp < 0.5).groupby(["coin", "low"]).agg(n=("ex", "size"), ex=("ex", "mean")).unstack()
    out["h3_year_low_vs_high"] = s3.assign(low=s3.rp < 0.5).groupby(["year", "low"]).agg(n=("ex", "size"), ex=("ex", "mean")).unstack()
    s10 = g[g.h == 10]
    out["h10_year_low_vs_high"] = s10.assign(low=s10.rp < 0.5).groupby(["year", "low"]).agg(n=("ex", "size"), ex=("ex", "mean")).unstack()
    out["coin_mean_ret_h3"] = d[d.h == 3].groupby("coin")["ret"].mean()
    return out
