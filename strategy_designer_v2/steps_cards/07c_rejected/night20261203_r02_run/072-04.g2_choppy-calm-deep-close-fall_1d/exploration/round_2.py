def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            hi = c.rolling(20, min_periods=20).max()
            sd = r1.rolling(20, min_periods=20).std()
            dep = (c - hi) / hi / sd
            rec = b.get("debug_info.components.depth.last_history_value")
            if rec is not None:
                dep = rec.astype(float).where(rec.notna(), dep)
            pp = b.get("debug_info.components.depth.post_pipeline_value")
            pp = pp.astype(float) if pp is not None else pd.Series(np.nan, index=b.index)
            ret20 = c / c.shift(20) - 1
            tr = b["regime_trend"].astype(str)
            # last non-choppy trend state seen before (within window)
            prev = tr.where(tr.isin(["rising", "falling"])).ffill()
            n = len(b)
            for h in (3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=b.loc[i, "timestamp"],
                                     dep=dep.iloc[i], pp=pp.iloc[i], r20=ret20.iloc[i],
                                     ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     tr=tr.iloc[i], ag=b.loc[i, "regime_agitation"],
                                     prev=prev.iloc[i]))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    drift = df.groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    df = df.dropna(subset=["dep", "ret"])

    def clus(d, col="dep"):
        d = d.dropna(subset=[col])
        if len(d) < 15: return (np.nan, np.nan, len(d))
        x = d[col].values; y = d["ex"].values
        X = np.c_[np.ones(len(x)), x]
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G = len(g)
        V = XtX @ (g.T @ g) @ XtX * G / max(G - 1, 1)
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(d))

    def mt(v):
        v = v.dropna()
        return v.mean() / (v.std() / np.sqrt(len(v))) if len(v) > 2 else np.nan

    cc = df[(df.tr == "choppy") & (df.ag == "calm")]
    res = []
    for h in (3, 5, 10):
        d = cc[cc.h == h]
        for lab, sub, col in [("raw all", d, "dep"), ("pp all", d, "pp"),
                              ("raw dep<-1", d[d.dep < -1], "dep"),
                              ("raw dep<-2", d[d.dep < -2], "dep"),
                              ("raw dep>=-2", d[d.dep >= -2], "dep")]:
            s, t, nn = clus(sub, col)
            res.append(dict(h=h, set=lab, slope=s, t=t, n=nn))
    out["cc slopes raw vs standardised, and in deep part"] = pd.DataFrame(res)

    bins = [-99, -5, -3, -2, -1, -0.25, 0.01]
    for h in (3, 5):
        d = cc[cc.h == h].copy()
        d["b"] = pd.cut(d["dep"], bins)
        out[f"cc h{h} by raw depth bin"] = d.groupby("b", observed=True).agg(
            ex=("ex", "mean"), ret=("ret", "mean"), n=("ex", "size"), t=("ex", mt),
            days=("day", "nunique"))
    d = cc[cc.h == 3].copy()
    d["deep"] = np.where(d.dep < -2, "deep<-2", "shallow")
    out["cc h3 by previous trend x deep"] = d.groupby(["prev", "deep"]).agg(
        ex=("ex", "mean"), n=("ex", "size"), t=("ex", mt))
    out["cc h3 by coin x deep"] = d.groupby(["coin", "deep"]).agg(
        ex=("ex", "mean"), ret=("ret", "mean"), n=("ex", "size"), t=("ex", mt))
    d["yr"] = pd.to_datetime(d["ts"]).dt.year
    out["cc h3 by year x deep"] = d.groupby(["yr", "deep"]).agg(
        ex=("ex", "mean"), n=("ex", "size"), t=("ex", mt))
    out["cc h3 pp vs raw corr"] = d[["dep", "pp", "r20"]].corr()
    ca = df[(df.tr == "choppy") & (df.ag == "agitated") & (df.h == 3)].copy()
    ca["b"] = pd.cut(ca["dep"], bins)
    out["choppy agitated h3 by raw depth bin"] = ca.groupby("b", observed=True).agg(
        ex=("ex", "mean"), n=("ex", "size"), t=("ex", mt))
    return out
