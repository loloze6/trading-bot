def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
        usual = np.std(allr, ddof=1) if len(allr) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=20).std()
            z = r1 / sd20
            rng = (b["high"] - b["low"]) / c.shift(1)
            # usual daily range: 20-day mean of range
            rngz = rng / rng.rolling(20, min_periods=20).mean().shift(1)
            closepos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            r5 = c / c.shift(5) - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                    continue
                fwd = c.iloc[i + H] / c.iloc[i] - 1
                rows.append(dict(coin=coin, win=w, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                 z=z.iloc[i], f=b.loc[i, "forecast"], rngz=rngz.iloc[i], cp=closepos.iloc[i],
                                 r5=r5.iloc[i] / sd20.iloc[i] if sd20.iloc[i] else np.nan,
                                 ex=fwd - drift[coin], fwd=fwd, usual=usual))
    d = pd.DataFrame(rows).dropna(subset=["z", "ex"])
    out = {}
    out["n cases"] = len(d)
    def slope(g, x="z"):
        g = g.dropna(subset=[x])
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, mean_ex=g["ex"].mean()))
        s = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr, mean_ex=g["ex"].mean()))
    out["slope ex on z, all"] = slope(d)
    out["slope ex on rangez, all"] = slope(d, "rngz")
    out["by coin (z)"] = d.groupby("coin").apply(slope)
    out["by year (z)"] = d.groupby("year").apply(slope)
    d["zbin"] = pd.cut(d["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    out["by z bin"] = d.groupby("zbin")["ex"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    d["rbin"] = pd.qcut(d["rngz"], 5)
    out["by range bin"] = d.groupby("rbin")["ex"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    d["up"] = d["z"] > 0
    out["range bin x up"] = d.groupby(["rbin", "up"])["ex"].agg(["count", "mean"]).unstack()
    out["up days slope z"] = slope(d[d.up])
    out["down days slope z"] = slope(d[~d.up])
    d["r5bin"] = pd.qcut(d["r5"], 4)
    out["by 5-day run (scaled)"] = d.groupby("r5bin")["ex"].agg(["count", "mean"])
    # other horizons for z, on same grid start
    return out
