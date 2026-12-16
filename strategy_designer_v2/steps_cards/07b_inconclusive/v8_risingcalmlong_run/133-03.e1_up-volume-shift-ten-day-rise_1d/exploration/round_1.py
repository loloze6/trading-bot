def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            up = (c.diff() > 0).astype(float)
            upv = v * up
            s10 = upv.rolling(10).sum() / v.rolling(10).sum()
            s20b = (upv.rolling(20).sum() / v.rolling(20).sum()).shift(10)
            raw = s10 - s20b
            lvl = s10
            r1 = c.diff()
            ret5d = c / c.shift(5) - 1
            ret10d = c / c.shift(10) - 1
            n = len(b)
            for h in (5, 10, 20):
                for i in range(0, n, h):
                    if i + h >= n: break
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     fc=b["forecast"].iloc[i], raw=raw.iloc[i], lvl=lvl.iloc[i],
                                     past10=ret10d.iloc[i],
                                     inreg=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                                     fwd=c.iloc[i + h] / c.iloc[i] - 1))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    R = df[df.inreg].copy()

    def slope_t(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 15 or d[x].std() == 0: return (len(d), np.nan, np.nan)
        X = np.column_stack([np.ones(len(d)), d[x].values]); y = d["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G = len(g); V = XtXi @ (g.T @ g) @ XtXi * G / max(G - 1, 1) * (len(d) - 1) / (len(d) - 2)
        return (len(d), beta[1], beta[1] / np.sqrt(V[1, 1]))

    out = {}
    hz = []
    for h in (5, 10, 20):
        d = R[R.h == h]
        for x in ("fc", "raw", "lvl", "past10"):
            n, s, t = slope_t(d, x); hz.append(dict(h=h, x=x, n=n, slope=s, t=t))
    out["by horizon and variable (in regime)"] = pd.DataFrame(hz)
    d10 = R[R.h == 10]
    out["by coin, h10"] = pd.DataFrame([dict(coin=k, **dict(zip(["n", "slope_fc", "t_fc"], slope_t(g, "fc"))),
                                             t_raw=slope_t(g, "raw")[2], mean_ex=g["ex"].mean())
                                        for k, g in d10.groupby("coin")])
    out["by year, h10"] = pd.DataFrame([dict(year=k, **dict(zip(["n", "slope_raw", "t_raw"], slope_t(g, "raw"))),
                                             mean_ex=g["ex"].mean())
                                        for k, g in d10.groupby("year")])
    q = d10.dropna(subset=["raw"]).copy()
    q["qr"] = pd.qcut(q["raw"], 5, labels=False)
    out["raw quintiles h10"] = q.groupby("qr").agg(n=("ex", "size"), raw=("raw", "mean"), ex=("ex", "mean"),
                                                  up=("fwd", lambda s: (s > 0).mean()))
    pos = q[q.raw > 0]; neg = q[q.raw <= 0]
    out["slope raw>0 only"] = str(slope_t(pos, "raw"))
    out["slope raw<=0 only"] = str(slope_t(neg, "raw"))
    out["pos minus neg ex, welch"] = str((pos.ex.mean() - neg.ex.mean(), stats.ttest_ind(pos.ex, neg.ex, equal_var=False)))
    # raw controlling for past10
    dd = d10.dropna(subset=["raw", "past10", "ex"])
    X = np.column_stack([np.ones(len(dd)), dd.raw, dd.past10]); b_, *_ = np.linalg.lstsq(X, dd.ex, rcond=None)
    out["raw+past10 coefs"] = str(np.round(b_, 4))
    out["corr raw past10"] = float(dd[["raw", "past10"]].corr().iloc[0, 1])
    # out of regime too
    O = df[(~df.inreg) & (df.h == 10)]
    out["out of regime h10 raw"] = str(slope_t(O, "raw"))
    return out
