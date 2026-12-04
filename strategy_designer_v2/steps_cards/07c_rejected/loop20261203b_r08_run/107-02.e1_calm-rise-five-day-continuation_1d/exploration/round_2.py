def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    drift = {}
    for coin, wins in bars.items():
        for h in (5, 10):
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs)
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            c = d["close"]
            ret1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            vol60 = ret1.rolling(60).std()
            up20 = (ret1 > 0).astype(float).rolling(20).mean()
            fc = d["forecast"]
            raw = d.get("debug_info.components.rise5.last_history_value")
            rc = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            for h in (5, 10):
                for off in range(h):
                    idx = np.arange(off, len(c) - h, h)
                    for i in idx:
                        if not rc.iloc[i]:
                            continue
                        rows.append(dict(coin=coin, win=w, h=h, off=off,
                                         year=pd.Timestamp(d["timestamp"].iloc[i]).year,
                                         day=str(pd.Timestamp(d["timestamp"].iloc[i]).date()),
                                         r5=r5.iloc[i], r5z=r5.iloc[i] / (vol60.iloc[i] * np.sqrt(5)) if vol60.iloc[i] > 0 else np.nan,
                                         r20=r20.iloc[i], up20=up20.iloc[i], fc=fc.iloc[i],
                                         ex=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]))
    R = pd.DataFrame(rows)
    # per offset grid, h=10: t of slope on r5, r5z, fc
    res = []
    for (h, off), g in R.groupby(["h", "off"]):
        g = g.dropna(subset=["r5", "r5z", "fc", "ex"])
        if len(g) < 10:
            continue
        a = stats.linregress(g["r5"], g["ex"]); b = stats.linregress(g["r5z"], g["ex"]); f = stats.linregress(g["fc"], g["ex"])
        res.append(dict(h=h, off=off, n=len(g), mean_ex=g["ex"].mean(), t_r5=a.slope / a.stderr, t_r5z=b.slope / b.stderr,
                        t_fc=f.slope / f.stderr, corr_fc_r5=np.corrcoef(g["fc"], g["r5"])[0, 1]))
    out["grid_offsets"] = pd.DataFrame(res)
    g = R[(R.h == 10) & (R.off == 0)].dropna(subset=["r5", "ex"])
    lo = []
    for coin in g["coin"].unique():
        gg = g[g.coin != coin]
        a = stats.linregress(gg["r5"], gg["ex"])
        lo.append(dict(left_out=coin, n=len(gg), t_r5=a.slope / a.stderr))
    out["h10_leave_coin_out"] = pd.DataFrame(lo)
    # all offsets pooled, h=10, by r5 quintile (overlapping -> descriptive), with long side only r5>0
    A = R[R.h == 10].dropna(subset=["r5", "ex"]).copy()
    A["q"] = pd.qcut(A["r5"], 5, labels=False)
    out["h10_alloff_r5_quintile"] = A.groupby("q").agg(n=("ex", "size"), r5=("r5", "mean"), ex=("ex", "mean"),
                                                       fc=("fc", "mean"), up20=("up20", "mean"))
    out["h10_alloff_by_coin"] = A.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"),
                                                      corr_r5=("ex", lambda s: np.corrcoef(s, A.loc[s.index, "r5"])[0, 1]))
    out["h10_alloff_by_year"] = A.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"),
                                                      corr_r5=("ex", lambda s: np.corrcoef(s, A.loc[s.index, "r5"])[0, 1]))
    P = A[A.r5 > 0]
    a = stats.linregress(P["r5"], P["ex"])
    out["h10_alloff_pos_r5_slope"] = pd.Series(dict(n=len(P), slope=a.slope, corr=a.rvalue, mean_ex=P["ex"].mean()))
    N = A[A.r5 <= 0]
    out["h10_alloff_neg_r5"] = pd.Series(dict(n=len(N), mean_ex=N["ex"].mean(), corr=np.corrcoef(N["r5"], N["ex"])[0, 1]))
    return out
