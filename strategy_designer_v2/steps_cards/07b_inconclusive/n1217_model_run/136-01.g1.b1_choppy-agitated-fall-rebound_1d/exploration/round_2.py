def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            fall = (-r / s20).clip(lower=0)
            fc = b["forecast"].astype(float)
            n = len(b)
            for h in (1, 2):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i], fwd=fwd.iloc[i],
                                     fall=fall.iloc[i], fc=fc.iloc[i], r=r.iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["unus"] = df["fwd"] - df["drift"]

    def wt(g, wcol):
        g = g[(g[wcol] > 0) & g["unus"].notna()]
        if len(g) < 5:
            return pd.Series(dict(n=len(g)))
        W = g[wcol]
        wm = (g["unus"] * W).sum() / W.sum()
        dev = ((g["unus"] - wm) * W).groupby(g["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / W.sum()
        return pd.Series(dict(n=len(g), days=D, wmean_pct=100 * wm, t=wm / se,
                              spearman=stats.spearmanr(W, g["unus"])[0]))

    out = {}
    ca = df[(df.tr == "choppy") & (df.ag == "agitated") & (df.fall > 0)].copy()
    ca["fall2"] = ca["fall"] ** 2
    ca["excess"] = (ca["fall"] - 1).clip(lower=0)
    res = {}
    for h in (1, 2):
        g = ca[ca.h == h]
        for wc in ("fc", "fall", "fall2", "excess"):
            res[(h, wc)] = wt(g, wc)
    out["CA weighting comparison"] = pd.DataFrame(res).T.round(3)
    g2 = ca[ca.h == 2]
    out["CA h2 corr forecast vs raw fall"] = float(stats.spearmanr(g2["fc"], g2["fall"])[0])
    # unweighted mean by fall bins (in usual daily moves)
    g2 = g2.copy()
    g2["bin"] = pd.cut(g2["fall"], [0, 0.5, 1, 1.5, 2, 10])
    def um(x):
        d = x.groupby("day")["unus"].sum()
        return pd.Series(dict(n=len(x), mean_pct=100 * x["unus"].mean(),
                              t=x["unus"].mean() / (x["unus"].std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    out["CA h2 by fall bin"] = g2.groupby("bin").apply(um).round(3)
    ch = df[(df.tr == "choppy") & (df.fall > 0) & (df.h == 2)].copy()
    ch["bin"] = pd.cut(ch["fall"], [0, 0.5, 1, 1.5, 2, 10])
    out["choppy all h2 by fall bin"] = ch.groupby(["ag", "bin"]).apply(um).round(3)
    ch["excess"] = (ch["fall"] - 1).clip(lower=0)
    out["choppy all h2 excess-weighted"] = wt(ch, "excess").round(3)
    out["CA h2 excess by coin"] = g2.assign(excess=(g2.fall - 1).clip(lower=0)).groupby("coin").apply(lambda x: wt(x, "excess")).round(3)
    return out
