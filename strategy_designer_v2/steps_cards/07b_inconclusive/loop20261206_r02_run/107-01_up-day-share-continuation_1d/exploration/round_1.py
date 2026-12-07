def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    rows = []
    allgrid = {h: [] for h in H}
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float)
            n = len(c)
            up = pd.Series(np.r_[np.nan, (np.diff(c) > 0).astype(float)])
            share = up.rolling(20).mean().values
            r20 = pd.Series(c).pct_change(20).values
            inreg = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            fc = df["forecast"].values.astype(float)
            for h in H:
                for i in range(0, n - h, h):
                    allgrid[h].append(dict(coin=coin, w=w, h=h, fwd=c[i + h] / c[i] - 1, inreg=inreg[i],
                                           share=share[i], r20=r20[i], fc=fc[i]))
    out = {}
    summ = []
    for h in H:
        g = pd.DataFrame(allgrid[h])
        cm = g.groupby("coin")["fwd"].mean()
        g["ex"] = g["fwd"] - g["coin"].map(cm)
        gi = g[g.inreg].dropna(subset=["share", "r20"])
        s = stats.linregress(gi["share"], gi["ex"])
        X = np.c_[np.ones(len(gi)), gi["share"], gi["r20"]]
        b, res, *_ = np.linalg.lstsq(X, gi["ex"].values, rcond=None)
        e = gi["ex"].values - X @ b
        cov = (e @ e / (len(gi) - 3)) * np.linalg.inv(X.T @ X)
        sr = stats.linregress(gi["r20"], gi["ex"])
        summ.append(dict(h=h, n=len(gi), slope_share=s.slope, t_share=s.slope / s.stderr,
                         t_share_ctrl_r20=b[1] / np.sqrt(cov[1, 1]), t_r20_alone=sr.slope / sr.stderr,
                         corr_share_r20=gi[["share", "r20"]].corr().iloc[0, 1]))
        if h == 10:
            gi = gi.copy()
            gi["q"] = pd.qcut(gi["share"].rank(method="first"), 4, labels=False)
            out["h10 by share quartile"] = gi.groupby("q").agg(n=("ex", "size"), share=("share", "mean"),
                                                                 ex_mean=("ex", "mean"), fwd_mean=("fwd", "mean"),
                                                                 r20=("r20", "mean"))
            gi["fcpos"] = gi["fc"] > 0
            out["h10 by forecast>0"] = gi.groupby("fcpos")["ex"].agg(["size", "mean", "std"])
            def tt(x):
                if len(x) < 5: return pd.Series(dict(n=len(x), t=np.nan, mean=x["ex"].mean()))
                l = stats.linregress(x["share"], x["ex"])
                return pd.Series(dict(n=len(x), t=l.slope / l.stderr, mean=x["ex"].mean()))
            out["h10 by coin"] = gi.groupby("coin").apply(tt)
            out["h10 by window"] = gi.groupby("w").apply(tt)
            # residual share (steadiness beyond trend), by quartile
            l = stats.linregress(gi["r20"], gi["share"])
            gi["rs"] = gi["share"] - (l.intercept + l.slope * gi["r20"])
            gi["qr"] = pd.qcut(gi["rs"], 4, labels=False)
            out["h10 by residual share quartile"] = gi.groupby("qr")["ex"].agg(["size", "mean"])
    out["summary"] = pd.DataFrame(summ)
    return out
