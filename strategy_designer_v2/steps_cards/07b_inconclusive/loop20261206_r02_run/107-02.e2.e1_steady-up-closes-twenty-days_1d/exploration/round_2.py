def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            up = pd.Series(np.r_[np.nan, (c[1:] > c[:-1]).astype(float)])
            share = up.rolling(10, min_periods=10).mean().values
            r10 = pd.Series(c).pct_change(10).values
            lr = np.log(pd.Series(c)).diff()
            vol = lr.rolling(60, min_periods=20).std().values
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            n = len(df)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ret=c[i+h]/c[i]-1, share=share[i],
                                     r10=r10[i], z10=r10[i]/(vol[i]*np.sqrt(10)) if vol[i] and vol[i]>0 else np.nan,
                                     rc=rc[i], day=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    d["ex"] = d["ret"] - d.groupby(["coin", "h"])["ret"].transform("mean")
    out = {}
    res = []
    for scope, dd in (("rising calm", d[d.rc]), ("all regimes", d)):
        for h in (5, 10, 20):
            g = dd[dd.h == h].dropna(subset=["share", "z10", "ex"])
            X = np.c_[np.ones(len(g)), g.share, g.z10]
            b, *_ = np.linalg.lstsq(X, g.ex, rcond=None)
            e = g.ex - X @ b
            cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(g) - 3)
            r1 = stats.linregress(g.share, g.ex)
            res.append(dict(scope=scope, h=h, n=len(g), days=g.day.nunique(),
                            share_alone_t=r1.slope / r1.stderr,
                            share_given_z_t=b[1] / np.sqrt(cov[1, 1]),
                            z_given_share_t=b[2] / np.sqrt(cov[2, 2]),
                            corr=np.corrcoef(g.share, g.z10)[0, 1]))
    out["share vs scaled 10d rise"] = pd.DataFrame(res)
    g = d[d.rc & (d.h == 5)].dropna(subset=["share", "z10", "ex"]).copy()
    g["zhalf"] = np.where(g.z10 > g.z10.median(), "rise high", "rise low")
    g["shb"] = pd.cut(g.share, [-0.01, 0.5, 0.65, 1.0])
    out["h5 rc: ex by rise half x share"] = g.groupby(["zhalf", "shb"])["ex"].agg(["count", "mean"])
    g20 = d[d.rc & (d.h == 20)].dropna(subset=["share", "z10", "ex"]).copy()
    g20["zhalf"] = np.where(g20.z10 > g20.z10.median(), "rise high", "rise low")
    g20["shb"] = pd.cut(g20.share, [-0.01, 0.5, 0.65, 1.0])
    out["h20 rc: ex by rise half x share"] = g20.groupby(["zhalf", "shb"])["ex"].agg(["count", "mean"])
    return out
