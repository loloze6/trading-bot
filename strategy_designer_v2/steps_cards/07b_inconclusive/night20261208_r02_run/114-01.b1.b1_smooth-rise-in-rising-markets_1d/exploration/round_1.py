def explore(data):
    import pandas as pd, numpy as np
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # coin mean h-return on all windows' grids, for several horizons
        for h in (7, 14, 28):
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    allr.append(c[i + h] / c[i] - 1)
            mu = np.mean(allr) if allr else np.nan
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                lr = np.log(c)
                d = np.abs(np.diff(lr, prepend=np.nan))
                s = pd.Series(d).rolling(28).sum().values
                net = pd.Series(lr).diff(28).values
                er = np.abs(net) / s
                r28 = pd.Series(c).pct_change(28).values
                for i in range(0, len(c) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=df["timestamp"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                     f=df["forecast"].iloc[i], er=er[i], r28=r28[i],
                                     ex=c[i + h] / c[i] - 1 - mu))
    R = pd.DataFrame(rows)
    R = R[R.trend == "rising"].dropna(subset=["f", "ex"])

    def slope_t(g, x="f"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10 or g[x].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = g[x].values; y = g["ex"].values
        xm = X - X.mean(); b = (xm * (y - y.mean())).sum() / (xm ** 2).sum()
        res = y - y.mean() - b * xm
        sc = pd.Series(xm * res).groupby(g["ts"].values).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (xm ** 2).sum()
        return pd.Series(dict(n=len(g), days=G, slope=b, t=b / se))

    out = {}
    out["by_horizon"] = R.groupby("h").apply(slope_t)
    r14 = R[R.h == 14].copy()
    out["by_coin"] = r14.groupby("coin").apply(slope_t)
    out["by_year"] = r14.groupby("year").apply(slope_t)
    out["by_agit"] = r14.groupby("agit").apply(slope_t)
    pos = r14[r14.f > 0].copy()
    pos["fq"] = pd.qcut(pos.f.rank(method="first"), 4, labels=False)
    out["ex_by_fq_pos"] = pos.groupby("fq").agg(n=("ex", "size"), fmean=("f", "mean"), ex=("ex", "mean"),
                                                tstat=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    out["ex_f0_vs_pos"] = r14.assign(p=r14.f > 0).groupby("p")["ex"].agg(["size", "mean"])
    # smoothness vs return: among r28>0 cases, split by ER and r28 medians
    up = r14[(r14.r28 > 0)].dropna(subset=["er"]).copy()
    up["erH"] = up.er > up.er.median(); up["rH"] = up.r28 > up.r28.median()
    out["er_x_ret"] = up.groupby(["rH", "erH"])["ex"].agg(["size", "mean", "std"])
    out["slope_on_er_upcases"] = slope_t(up, "er")
    out["slope_on_r28_upcases"] = slope_t(up, "r28")
    for h in (7, 28):
        out[f"by_agit_h{h}"] = R[R.h == h].groupby("agit").apply(slope_t)
    return out
