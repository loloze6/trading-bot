def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            if n < 30: continue
            lo = b["low"].values; hi = b["high"].values; c = b["close"].values
            sl = np.full(n, np.nan); sh = np.full(n, np.nan)
            for i in range(2, n-2):
                if lo[i] == lo[i-2:i+3].min(): sl[i] = lo[i]
                if hi[i] == hi[i-2:i+3].max(): sh[i] = hi[i]
            for t in range(20, n):
                a = max(0, t-90)
                idx = np.arange(a, max(a, t-2))
                L = sl[idx]; L = L[~np.isnan(L)]
                H = sh[idx]; H = H[~np.isnan(H)]
                cl = c[t]
                nl = 0; dl = 0.0; nh = 0; dh = 0.0
                ab = L[L >= cl]
                if len(ab):
                    lev = ab.min(); nl = int((np.abs(L-lev)/lev <= 0.02).sum()); dl = (lev-cl)/lev
                be = H[H <= cl]
                if len(be):
                    lev = be.max(); nh = int((np.abs(H-lev)/lev <= 0.02).sum()); dh = (cl-lev)/lev
                h20 = hi[t-19:t+1].max(); l20 = lo[t-19:t+1].min()
                rows.append(dict(coin=coin, w=w, grid=(t % 5 == 0), ts=b["timestamp"].iloc[t],
                    trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                    nl=nl, dl=dl, nh=nh, dh=dh,
                    r5=c[t]/c[t-5]-1, r20=c[t]/c[t-20]-1,
                    rng=(cl-l20)/(h20-l20) if h20 > l20 else np.nan,
                    fwd=c[t+5]/cl-1 if t+5 < n else np.nan))
    df = pd.DataFrame(rows)
    g = df[df.grid & df.fwd.notna()].copy()
    g["ex"] = g.fwd - g.coin.map(g.groupby("coin").fwd.mean())
    g["day"] = pd.to_datetime(g.ts).dt.floor("D")
    g["regime"] = g.trend + "_" + g.agit
    def st(x, sign=1):
        v = sign*x["ex"]
        if len(v) < 5: return pd.Series(dict(n=len(v), days=np.nan, mean=np.nan, t=np.nan))
        m = v.mean(); d = (v-m).groupby(x["day"]).sum()
        se = np.sqrt((d**2).sum())/len(v)
        return pd.Series(dict(n=len(v), days=d.size, mean=m, t=m/se if se > 0 else np.nan))
    def slope(x, col):
        x = x[[col, "ex", "day"]].dropna()
        if len(x) < 20: return pd.Series(dict(n=len(x), beta=np.nan, t=np.nan))
        z = (x[col]-x[col].mean())/x[col].std()
        beta = (z*x.ex).sum()/(z*z).sum()
        res = x.ex - x.ex.mean() - beta*z
        d = (z*res).groupby(x["day"]).sum()
        se = np.sqrt((d**2).sum())/(z*z).sum()
        return pd.Series(dict(n=len(x), beta=beta, t=beta/se))
    out = {}
    out["slope of excess on r5 by regime"] = g.groupby("regime").apply(lambda x: slope(x, "r5"))
    out["slope of excess on r20 by regime"] = g.groupby("regime").apply(lambda x: slope(x, "r20"))
    out["slope of excess on 20d range position by regime"] = g.groupby("regime").apply(lambda x: slope(x, "rng"))
    fc = g[(g.regime == "falling_calm") & (g.nh >= 1)].copy(); fc["nhb"] = fc.nh.clip(upper=4)
    out["falling calm above swing high, short excess by touches"] = fc.groupby("nhb").apply(lambda x: st(x, -1))
    out["falling calm above swing high, by window half"] = fc.assign(h=fc.w.str[1:].astype(int) > 9).groupby("h").apply(lambda x: st(x, -1))
    cl = g[(g.agit == "calm") & (g.nl >= 1)].copy(); cl["nlb"] = cl.nl.clip(upper=4)
    out["calm below swing low, short excess by touches"] = cl.groupby("nlb").apply(lambda x: st(x, -1))
    out["calm below swing low, slope on nl"] = slope(cl, "nl")
    out["calm below low nl>=3 by coin"] = cl[cl.nl >= 3].groupby("coin").apply(lambda x: st(x, -1))
    ca = g[g.regime == "choppy_agitated"].copy(); ca["q"] = pd.qcut(ca.r5, 3, labels=False)
    out["choppy agitated excess by r5 tercile"] = ca.groupby("q").apply(lambda x: st(x, 1))
    # book: daily returns by regime
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            pos = b.postRebalance_current_allocation.shift(1)
            r = b.close.pct_change()
            dd.append(pd.DataFrame(dict(pnl=pos*r, pos=pos, trend=b.regime_trend.shift(1))))
    dd = pd.concat(dd).dropna()
    dd = dd[dd.pos != 0]
    out["book on position days by trend"] = dd.groupby("trend").pnl.agg(["count", "mean", "std"]).assign(t=lambda x: x["mean"]/x["std"]*np.sqrt(x["count"]))
    return out
