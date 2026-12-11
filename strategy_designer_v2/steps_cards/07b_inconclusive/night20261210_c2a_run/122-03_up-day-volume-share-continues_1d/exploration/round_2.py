def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values
            up = np.r_[False, c[1:] > c[:-1]]
            upv = pd.Series(np.where(up, v, 0.0)).rolling(10).sum()
            tv = pd.Series(v).rolling(10).sum()
            share = (upv / tv).values
            relv = (tv / pd.Series(v).rolling(60).sum() * 6).values
            ret10 = pd.Series(c).pct_change(10).values
            ret5 = pd.Series(c).pct_change(5).values
            n = len(b)
            h = 5
            for i in range(0, n - h, h):
                rows.append(dict(coin=coin, w=w, i=i, fc=b["forecast"].iloc[i], share=share[i], r10=ret10[i], r5=ret5[i],
                                 relv=relv[i], trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 ret=c[i + h] / c[i] - 1))
    df = pd.DataFrame(rows)
    df["mu"] = df.groupby("coin")["ret"].transform("mean")
    df["ex"] = df["ret"] - df["mu"]
    a = df[(df.fc > 0)].dropna(subset=["share", "r10", "ex", "relv"]).copy()
    def ols(g, xs):
        X = np.column_stack([np.ones(len(g))] + [g[x].values for x in xs])
        y = g["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        s2 = res @ res / (len(y) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        return pd.Series({f"b_{x}": beta[k + 1] for k, x in enumerate(xs)} | {f"t_{x}": beta[k + 1] / se[k + 1] for k, x in enumerate(xs)} | {"n": len(y)})
    out["rising: ex on share alone"] = ols(a, ["share"])
    out["rising: ex on r10 alone"] = ols(a, ["r10"])
    out["rising: ex on share + r10"] = ols(a, ["share", "r10"])
    out["rising: ex on share + relv"] = ols(a, ["share", "relv"])
    up = a[a.r10 > 0].copy()
    out["rising, r10>0: ex on share + r10"] = ols(up, ["share", "r10"])
    up["sq"] = pd.qcut(up["share"], 3, labels=False)
    out["rising, r10>0: by share tercile"] = up.groupby("sq").agg(n=("ex", "size"), share=("share", "mean"), r10=("r10", "mean"), mean_ex=("ex", "mean"), sd=("ex", "std"))
    a["rq"] = pd.qcut(a["r10"], 5, labels=False)
    out["rising: by r10 quintile"] = a.groupby("rq").agg(n=("ex", "size"), r10=("r10", "mean"), share=("share", "mean"), mean_ex=("ex", "mean"))
    out["rising: by agitation, share+r10"] = a.groupby("agit").apply(lambda g: ols(g, ["share", "r10"]))
    return out
