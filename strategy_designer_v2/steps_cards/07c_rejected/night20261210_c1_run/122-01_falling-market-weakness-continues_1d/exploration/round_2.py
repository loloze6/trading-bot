def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    hold = {}
    for coin, ws in data["bars"].items():
        for H in (10, 15, 20, 30):
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            hold[(coin, H)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            c = b["close"].values
            n = len(c)
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            def back(L):
                r = np.full(n, np.nan); r[L:] = c[L:] / c[:-L] - 1; return r
            r10, r20, r40 = back(10), back(20), back(40)
            for H in (10, 15, 20, 30):
                for i in range(0, n - H, H):
                    if tr[i] != "falling" or np.isnan(r20[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, H=H, ag=ag[i], r10=r10[i], r20=r20[i], r40=r40[i],
                                     fwd=c[i + H] / c[i] - 1, yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=pd.Timestamp(b["timestamp"].iloc[i]).floor("D")))
    df = pd.DataFrame(rows)
    df["hold"] = [hold[(a, h)] for a, h in zip(df.coin, df.H)]
    df["ex"] = df.fwd - df.hold
    out = {}
    def sl(d, x="r20"):
        d = d.dropna(subset=[x])
        if len(d) < 8: return dict(n=len(d), slope=np.nan, t=np.nan)
        s = stats.linregress(d[x], d.ex)
        return dict(n=len(d), slope=s.slope, t=s.slope / s.stderr)
    g = []
    for (a, H), d in df.groupby(["ag", "H"]):
        for x in ("r10", "r20", "r40"):
            g.append(dict(ag=a, H=H, look=x, **sl(d, x)))
    out["falling slope by agitation, H, lookback"] = pd.DataFrame(g)
    for a in ("calm", "agitated"):
        f = df[(df.ag == a) & (df.H == 20)].copy()
        f["q"] = pd.qcut(f.r20, 4, labels=False)
        out[f"falling {a} H20 by r20 quartile"] = f.groupby("q").agg(n=("ex", "size"), r20=("r20", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean"), up=("fwd", lambda x: (x > 0).mean()))
    c20 = df[(df.ag == "calm") & (df.H == 20)]
    out["falling calm H20 by coin"] = pd.DataFrame([dict(coin=k, **sl(d)) for k, d in c20.groupby("coin")])
    out["falling calm H20 by year"] = pd.DataFrame([dict(yr=k, **sl(d)) for k, d in c20.groupby("yr")])
    a20 = df[(df.ag == "agitated") & (df.H == 20)]
    out["falling agitated H20 by year"] = pd.DataFrame([dict(yr=k, **sl(d)) for k, d in a20.groupby("yr")])
    # short-side mean excess for drops only in calm H20, day-clustered t
    d = c20[c20.r20 < 0].copy()
    d["sx"] = -d.ex
    pd_ = d.groupby("day").sx.sum()
    out["calm H20 drops: short excess mean, t(day), n, days"] = pd.Series(dict(mean=d.sx.mean(), t=d.sx.mean() * len(d) / (pd_.std(ddof=1) * np.sqrt(len(pd_))), n=len(d), days=len(pd_)))
    return out
