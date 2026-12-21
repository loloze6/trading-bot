def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    allmean = {}
    for coin, ws in bars.items():
        rr = []
        for w, b in ws.items():
            c = b["close"].values.astype(float)
            dr = pd.Series(c).pct_change()
            sd20 = dr.rolling(20, min_periods=15).std().shift(1)
            r = dr.shift(-1).values
            rr.append(r[~np.isnan(r)])
            for i in range(len(b)):
                f = {h: (c[i+h]/c[i]-1 if i+h < len(b) else np.nan) for h in (1, 2, 3)}
                rows.append(dict(coin=coin, w=w, i=i, ts=pd.Timestamp(b["timestamp"].iat[i]).normalize(),
                    tr=b["regime_trend"].iat[i], ag=b["regime_agitation"].iat[i],
                    fc=b["forecast"].iat[i], pos=b["postRebalance_current_allocation"].iat[i],
                    dret=dr.iat[i], sc=dr.iat[i]/sd20.iat[i] if sd20.iat[i] > 0 else np.nan,
                    sd=sd20.iat[i], r1=f[1], r2=f[2], r3=f[3]))
        allmean[coin] = np.concatenate(rr).mean()
    d = pd.DataFrame(rows)
    d["mu"] = d["coin"].map(allmean)
    for h in (1, 2, 3):
        d[f"x{h}"] = d[f"r{h}"] - ((1+d.mu)**h-1)
    d["gain"] = d.pos*d.r1
    out = {}
    reg = d[(d.tr == "choppy") & (d.ag == "agitated")]

    def clus_slope(sub, xcol, ycol):
        s = sub.dropna(subset=[xcol, ycol])
        if len(s) < 10: return [np.nan]*4
        x = s[xcol].values; y = s[ycol].values
        X = np.c_[np.ones(len(x)), x]
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X@b
        XtXi = np.linalg.inv(X.T@X)
        sc = pd.DataFrame(X*e[:, None]).groupby(s.ts.values).sum().values
        G = len(sc)
        V = XtXi@(sc.T@sc)@XtXi*G/(G-1)
        return [b[1], b[1]/np.sqrt(V[1, 1]), len(s), G]

    def clus_mean(sub, ycol):
        s = sub.dropna(subset=[ycol])
        g = s.groupby("ts")[ycol].sum()
        n = len(s)
        m = s[ycol].mean()
        dev = (s[ycol]-m).groupby(s.ts).sum()
        se = np.sqrt((dev**2).sum())/n
        return [m, m/se, n, len(g)]

    res = {}
    for h in (1, 2, 3):
        grid = reg[reg.i % h == 0]
        dn = grid[grid.dret < 0]
        res[f"h{h} mean excess, down days"] = clus_mean(dn, f"x{h}")
        res[f"h{h} slope on -scaled fall, down"] = clus_slope(dn.assign(f=-dn.sc), "f", f"x{h}")
        res[f"h{h} slope on -raw fall, down"] = clus_slope(dn.assign(f=-dn.dret), "f", f"x{h}")
        res[f"h{h} slope on -dret, all days"] = clus_slope(grid.assign(f=-grid.dret), "f", f"x{h}")
    out["choppy agitated: [value,t,n,days]"] = pd.DataFrame(res, index=["value", "t", "n", "days"]).T
    g2 = reg[(reg.i % 2 == 0) & (reg.dret < 0)].copy()
    g2["q"] = pd.cut(-g2.sc, [0, 0.5, 1, 1.5, 2.5, 50])
    out["down days by scaled fall (sd units), 2d excess"] = g2.groupby("q", observed=True).x2.agg(["mean", "size"])
    # leave one window out: mean 2d excess on down days
    lo = {}
    for w in g2.w.unique():
        lo[w] = [g2[g2.w != w].x2.mean(), g2[g2.w == w].x2.mean(), (g2.w == w).sum()]
    out["down 2d excess: without window / in window / n"] = pd.DataFrame(lo, index=["without", "within", "n"]).T
    # top gain days: what situation
    rg = reg.dropna(subset=["gain"])
    top = rg.sort_values("gain", ascending=False).head(20)
    out["top 20 gain coin-days: profile"] = pd.Series({"mean prior day ret": top.dret.mean(),
        "share prior day down": (top.dret < 0).mean(), "mean scaled": top.sc.mean(),
        "mean next-day coin ret": top.r1.mean(), "windows": ",".join(sorted(top.w.unique())),
        "coins": ",".join(sorted(top.coin.unique()))})
    out["gain by window share"] = (rg.groupby("w").gain.sum()/rg.gain.sum()).round(3)
    # same graded test in choppy calm and falling agitated, 2d
    oth = {}
    for (t, a), sub in d.groupby(["tr", "ag"]):
        g = sub[(sub.i % 2 == 0) & (sub.dret < 0)]
        oth[f"{t} {a}"] = clus_slope(g.assign(f=-g.sc), "f", "x2") + [g.x2.mean()]
    out["other regimes slope on scaled fall 2d [b,t,n,days,mean]"] = pd.DataFrame(oth, index=["b", "t", "n", "days", "mean"]).T
    return out
