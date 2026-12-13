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
                idx = np.arange(0, len(df), h)
                for i in idx:
                    if i + h >= len(df) or np.isnan(depth.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, depth=depth.iloc[i], past20=r20past.iloc[i],
                                     fwd=fwd.iloc[i], trend=df["regime_trend"].iloc[i],
                                     agit=df["regime_agitation"].iloc[i],
                                     fc=df["debug_info.components.depth_below_high.post_pipeline_value"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    R = pd.DataFrame(rows)
    mu = R.groupby(["coin", "h"])["fwd"].mean().rename("mu")
    R = R.join(mu, on=["coin", "h"])
    R["ex"] = R["fwd"] - R["mu"]
    out = {}
    # slope of excess on depth by trend and horizon
    res = []
    for (h, tr), g in R.groupby(["h", "trend"]):
        g = g.dropna(subset=["depth", "ex"])
        if len(g) < 20: continue
        s = stats.linregress(g["depth"], g["ex"])
        res.append(dict(h=h, trend=tr, n=len(g), slope=s.slope, t=s.slope / s.stderr, mean_ex=g["ex"].mean(),
                        mean_fwd=g["fwd"].mean()))
    out["slope_ex_on_depth_by_trend_h (positive slope = deeper -> lower)"] = pd.DataFrame(res)
    F = R[(R.trend == "falling")].copy()
    for h in (10, 20):
        g = F[F.h == h].copy()
        g["q"] = pd.qcut(g["depth"], 5, labels=False)
        out[f"falling_h{h}_by_depth_quintile"] = g.groupby("q").agg(n=("ex", "size"), depth=("depth", "mean"),
                                                                     fwd=("fwd", "mean"), ex=("ex", "mean"),
                                                                     share_up=("fwd", lambda x: (x > 0).mean()))
        res = []
        for a, gg in g.groupby("agit"):
            if len(gg) < 15: continue
            s = stats.linregress(gg["depth"], gg["ex"])
            res.append(dict(agit=a, n=len(gg), slope=s.slope, t=s.slope / s.stderr, ex=gg["ex"].mean()))
        out[f"falling_h{h}_by_agitation"] = pd.DataFrame(res)
    g = F[F.h == 20]
    res = []
    for k, gg in g.groupby("coin"):
        if len(gg) < 8: continue
        s = stats.linregress(gg["depth"], gg["ex"])
        res.append(dict(coin=k, n=len(gg), slope=s.slope, t=s.slope / s.stderr, ex=gg["ex"].mean(), fwd=gg["fwd"].mean()))
    out["falling_h20_by_coin"] = pd.DataFrame(res)
    res = []
    for k, gg in g.groupby("year"):
        if len(gg) < 8: continue
        s = stats.linregress(gg["depth"], gg["ex"])
        res.append(dict(year=k, n=len(gg), slope=s.slope, t=s.slope / s.stderr, ex=gg["ex"].mean(), fwd=gg["fwd"].mean(), depth=gg["depth"].mean()))
    out["falling_h20_by_year"] = pd.DataFrame(res)
    # past 20d return as alternate measure of weakness
    res = []
    for (h, tr), gg in R.dropna(subset=["past20"]).groupby(["h", "trend"]):
        if len(gg) < 20: continue
        s = stats.linregress(gg["past20"], gg["ex"])
        res.append(dict(h=h, trend=tr, n=len(gg), slope=s.slope, t=s.slope / s.stderr))
    out["slope_ex_on_past20_by_trend_h (positive = momentum)"] = pd.DataFrame(res)
    return out
