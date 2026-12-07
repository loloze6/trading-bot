def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10, 20]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            ratio = (c / c.shift(20) - 1) / (r.rolling(20).std() * np.sqrt(20))
            upshare = (r > 0).astype(float).rolling(20).mean()
            ret20 = c / c.shift(20) - 1
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            ts = pd.to_datetime(df["timestamp"])
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(df), h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, i=i, fwd=fwd.iloc[i], rc=bool(rc.iloc[i]),
                                     fc=float(df["forecast"].iloc[i]) if not pd.isna(df["forecast"].iloc[i]) else 0.0,
                                     ratio=ratio.iloc[i], up=upshare.iloc[i], r20=ret20.iloc[i],
                                     year=ts.iloc[i].year, day=ts.iloc[i].normalize()))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    rcd = d[d.rc].copy()
    out = {}

    def slope_t(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = g[x] - g[x].mean()
        b = (X * g["ex"]).sum() / (X ** 2).sum()
        e = g["ex"] - g["ex"].mean() - b * X
        sc = (X * e).groupby(g["day"]).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return pd.Series(dict(n=len(g), slope=b, t=b / se))

    out["by_h_ratio"] = rcd.groupby("h").apply(lambda g: slope_t(g, "ratio"))
    out["by_h_up"] = rcd.groupby("h").apply(lambda g: slope_t(g, "up"))
    out["by_h_r20"] = rcd.groupby("h").apply(lambda g: slope_t(g, "r20"))
    out["by_h_fc"] = rcd.groupby("h").apply(lambda g: slope_t(g, "fc"))
    g5 = rcd[rcd.h == 5].copy()
    out["h5_by_coin_ratio"] = g5.groupby("coin").apply(lambda g: slope_t(g, "ratio"))
    out["h5_by_year_ratio"] = g5.groupby("year").apply(lambda g: slope_t(g, "ratio"))
    g5["q"] = pd.qcut(g5["ratio"], 5, labels=False, duplicates="drop")
    out["h5_ratio_quintile"] = g5.groupby("q").agg(n=("ex", "size"), ex_mean=("ex", "mean"), fwd_mean=("fwd", "mean"), ratio_mean=("ratio", "mean"))
    g10 = rcd[rcd.h == 10].copy()
    g10["q"] = pd.qcut(g10["ratio"], 5, labels=False, duplicates="drop")
    out["h10_ratio_quintile"] = g10.groupby("q").agg(n=("ex", "size"), ex_mean=("ex", "mean"), fwd_mean=("fwd", "mean"))
    g5["uq"] = pd.qcut(g5["up"], 4, labels=False, duplicates="drop")
    out["h5_up_quartile"] = g5.groupby("uq").agg(n=("ex", "size"), ex_mean=("ex", "mean"), up_mean=("up", "mean"))
    # up share controlling for r20 (residualise)
    for h in [5, 10, 20]:
        g = rcd[rcd.h == h].dropna(subset=["up", "r20", "ex"]).copy()
        b = np.polyfit(g["r20"], g["up"], 1)
        g["up_res"] = g["up"] - np.polyval(b, g["r20"])
        out[f"h{h}_up_resid_on_r20"] = slope_t(g, "up_res")
    out["h5_fc_pos_vs_zero"] = g5.assign(pos=g5.fc > 0).groupby("pos").agg(n=("ex", "size"), ex_mean=("ex", "mean"), fwd_mean=("fwd", "mean"))
    return out
