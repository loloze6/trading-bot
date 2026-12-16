def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            up = (c.diff() > 0).astype(float)
            upv = v * up
            s10 = upv.rolling(10).sum() / v.rolling(10).sum()
            s20 = upv.rolling(20).sum() / v.rolling(20).sum()
            raw = s10 - s20.shift(10)
            upd10 = up.rolling(10).sum() / 10
            ret10d = c / c.shift(10) - 1
            n = len(b)
            for h in (10, 20):
                for i in range(0, n, h):
                    if i + h >= n: break
                    rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i],
                                     fc=b["forecast"].iloc[i], raw=raw.iloc[i], lvl=s10.iloc[i], lvl20=s20.iloc[i],
                                     updays=upd10.iloc[i], past10=ret10d.iloc[i],
                                     inreg=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                                     fwd=c.iloc[i + h] / c.iloc[i] - 1))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["lvl_vs_days"] = df["lvl"] - df["updays"]
    R = df[df.inreg].copy()

    def ols_t(d, xs):
        d = d.dropna(subset=xs + ["ex"])
        if len(d) < 15: return {"n": len(d)}
        X = np.column_stack([np.ones(len(d))] + [d[x].values for x in xs]); y = d["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G = len(g); k = X.shape[1]
        V = XtXi @ (g.T @ g) @ XtXi * G / max(G - 1, 1) * (len(d) - 1) / (len(d) - k)
        o = {"n": len(d), "days": G}
        for j, x in enumerate(xs):
            o["b_" + x] = beta[j + 1]; o["t_" + x] = beta[j + 1] / np.sqrt(V[j + 1, j + 1])
        return o

    out = {}
    res = []
    for h in (10, 20):
        d = R[R.h == h]
        for xs in (["lvl"], ["lvl20"], ["updays"], ["lvl", "past10"], ["lvl", "updays"], ["lvl_vs_days"], ["fc", "past10"]):
            res.append(dict(h=h, x="+".join(xs), **ols_t(d, xs)))
    out["in regime regressions"] = pd.DataFrame(res)
    d10 = R[R.h == 10].dropna(subset=["lvl"]).copy()
    d10["q"] = pd.qcut(d10["lvl"], 4, labels=False)
    out["lvl quartiles h10"] = d10.groupby("q").agg(n=("ex", "size"), lvl=("lvl", "mean"), ex=("ex", "mean"),
                                                   fwd=("fwd", "mean"), up=("fwd", lambda s: (s > 0).mean()))
    out["lvl by year h10"] = pd.DataFrame([dict(year=k, **ols_t(g, ["lvl"])) for k, g in d10.groupby("year")])
    out["lvl by coin h10"] = pd.DataFrame([dict(coin=k, **ols_t(g, ["lvl"])) for k, g in d10.groupby("coin")])
    out["fc>0 vs fc==0 ex h10"] = R[R.h == 10].groupby(R[R.h == 10]["fc"] > 0)["ex"].agg(["size", "mean"])
    O = df[(~df.inreg) & (df.h == 10)]
    out["out of regime lvl h10"] = str(ols_t(O, ["lvl"]))
    return out
