def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            hi = c.rolling(60, min_periods=20).max()
            depth = c / hi - 1
            r20past = c / c.shift(20) - 1
            for h in (5, 10, 20, 40):
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(df), h):
                    if i + h >= len(df) or np.isnan(depth.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, depth=depth.iloc[i], past20=r20past.iloc[i],
                                     fwd=fwd.iloc[i], trend=df["regime_trend"].iloc[i],
                                     agit=df["regime_agitation"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    R = pd.DataFrame(rows)
    mu = R.groupby(["coin", "h"])["fwd"].mean().rename("mu")
    R = R.join(mu, on=["coin", "h"])
    R["ex"] = R["fwd"] - R["mu"]
    out = {}
    def lr(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 15: return None
        s = stats.linregress(g[x], g["ex"])
        return s.slope, s.slope / s.stderr, len(g)
    res = []
    for (h, tr), g in R.groupby(["h", "trend"]):
        a = lr(g, "depth"); b = lr(g, "past20")
        if a is None: continue
        res.append(dict(h=h, trend=tr, n=a[2], slope_depth=a[0], t_depth=a[1],
                        t_past20=(b[1] if b else np.nan), mean_ex=g["ex"].mean(), mean_fwd=g["fwd"].mean()))
    out["by_h_trend (positive slope/t = deeper/weaker -> lower, i.e. continuation)"] = pd.DataFrame(res)
    F = R[R.trend == "falling"].copy()
    for h in (10, 20):
        g = F[F.h == h].copy()
        g["q"] = pd.qcut(g["depth"], 5, labels=False)
        out[f"falling_h{h}_depth_quintile"] = g.groupby("q").agg(n=("ex", "size"), depth=("depth", "mean"),
            fwd=("fwd", "mean"), ex=("ex", "mean"), share_up=("fwd", lambda x: (x > 0).mean()))
        g["p"] = pd.qcut(g["past20"], 5, labels=False)
        out[f"falling_h{h}_past20_quintile"] = g.groupby("p").agg(n=("ex", "size"), past20=("past20", "mean"),
            fwd=("fwd", "mean"), ex=("ex", "mean"), share_up=("fwd", lambda x: (x > 0).mean()))
        res = []
        for a_, gg in g.groupby("agit"):
            a = lr(gg, "depth"); b = lr(gg, "past20")
            if a is None: continue
            res.append(dict(agit=a_, n=a[2], slope_depth=a[0], t_depth=a[1], t_past20=(b[1] if b else np.nan),
                            ex=gg["ex"].mean(), fwd=gg["fwd"].mean()))
        out[f"falling_h{h}_by_agitation"] = pd.DataFrame(res)
    g = F[F.h == 20]
    res = []
    for k, gg in g.groupby("coin"):
        a = lr(gg, "depth") if len(gg) >= 15 else None
        if a is None: continue
        res.append(dict(coin=k, n=a[2], t_depth=a[1], ex=gg["ex"].mean(), fwd=gg["fwd"].mean()))
    out["falling_h20_by_coin"] = pd.DataFrame(res)
    res = []
    for k, gg in g.groupby("year"):
        a = lr(gg, "depth")
        if a is None: continue
        res.append(dict(year=k, n=a[2], t_depth=a[1], ex=gg["ex"].mean(), fwd=gg["fwd"].mean(), depth=gg["depth"].mean()))
    out["falling_h20_by_year"] = pd.DataFrame(res)
    return out
