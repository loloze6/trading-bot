def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            rng = (b["high"] - b["low"]) / b["close"]
            mult = rng / rng.rolling(20, min_periods=20).mean()
            ret1 = b["close"].pct_change()
            vol20 = ret1.rolling(20, min_periods=20).std()
            n = len(b)
            for h in (1, 3, 5, 10):
                fwd = b["close"].shift(-h) / b["close"] - 1
                for i in range(0, n, h):
                    if i + h >= n:
                        break
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                                     day=str(b["timestamp"].iloc[i])[:10],
                                     year=str(b["timestamp"].iloc[i])[:4],
                                     cc=(b["regime_trend"].iloc[i] == "choppy") and (b["regime_agitation"].iloc[i] == "calm"),
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     mult=mult.iloc[i], dret=ret1.iloc[i],
                                     rngvol=rng.iloc[i] / vol20.iloc[i] if vol20.iloc[i] > 0 else np.nan,
                                     fwd=fwd.iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["fwd", "mult"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    out = {}
    cc = df[df.cc]
    def tstat(x):
        x = x.dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    # slope / corr by horizon
    r = []
    for h, g in cc.groupby("h"):
        s = stats.linregress(g["mult"], g["ex"])
        sp = stats.spearmanr(g["mult"], g["ex"])
        r.append(dict(h=h, n=len(g), slope=s.slope, t=s.slope / s.stderr, spear=sp.correlation, mean_ex=g.ex.mean(), mean_tot=g.fwd.mean()))
    out["cc_slope_by_h"] = pd.DataFrame(r)
    # all regimes, horizon 5
    r = []
    for (tr, ag), g in df[df.h == 5].groupby(["trend", "agit"]):
        if len(g) < 20: continue
        s = stats.linregress(g["mult"], g["ex"])
        r.append(dict(trend=tr, agit=ag, n=len(g), slope=s.slope, t=s.slope / s.stderr, mean_ex=g.ex.mean()))
    out["h5_by_regime"] = pd.DataFrame(r)
    g5 = cc[cc.h == 5].copy()
    g5["q"] = pd.qcut(g5["mult"], 4, labels=False)
    out["cc_h5_quartiles"] = g5.groupby("q").agg(n=("ex", "size"), mult=("mult", "mean"), ex=("ex", "mean"), tot=("fwd", "mean"))
    g5["up"] = np.where(g5["dret"] > 0, "up", "down")
    g5["wide"] = np.where(g5["mult"] > g5["mult"].median(), "wide", "narrow")
    out["cc_h5_dir_x_width"] = g5.groupby(["up", "wide"]).agg(n=("ex", "size"), ex=("ex", "mean"), tot=("fwd", "mean"))
    out["cc_h5_by_coin"] = g5.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), corr=g["mult"].corr(g["ex"]), ex=g.ex.mean())))
    out["cc_h5_by_year"] = g5.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), corr=g["mult"].corr(g["ex"]), ex=g.ex.mean())))
    # signed day return -> forward, cc
    r = []
    for h, g in cc.groupby("h"):
        s = stats.linregress(g["dret"], g["ex"])
        g2 = g.dropna(subset=["rngvol"])
        s2 = stats.linregress(g2["rngvol"], g2["ex"])
        r.append(dict(h=h, slope_dret=s.slope, t_dret=s.slope / s.stderr, t_rngvol=s2.slope / s2.stderr))
    out["cc_other_signals"] = pd.DataFrame(r)
    return out
