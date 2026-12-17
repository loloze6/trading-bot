def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            if n < 20: continue
            lo = b["low"].values; hi = b["high"].values; c = b["close"].values
            # swing lows/highs (2 each side), confirmed at i+2
            sl = np.full(n, np.nan); sh = np.full(n, np.nan)
            for i in range(2, n-2):
                if lo[i] == lo[i-2:i+3].min(): sl[i] = lo[i]
                if hi[i] == hi[i-2:i+3].max(): sh[i] = hi[i]
            for t in range(0, n):
                a = max(0, t-90)
                idx = np.arange(a, max(a, t-2))  # confirmed before t: i+2 <= t-1
                L = sl[idx]; L = L[~np.isnan(L)]
                H = sh[idx]; H = H[~np.isnan(H)]
                cl = c[t]
                nl = 0; dl = 0.0
                above = L[L >= cl]
                if len(above):
                    lev = above.min()
                    nl = int((np.abs(L - lev)/lev <= 0.02).sum()); dl = (lev-cl)/lev
                nh = 0; dh = 0.0
                below = H[H <= cl]
                if len(below):
                    lev = below.max()
                    nh = int((np.abs(H - lev)/lev <= 0.02).sum()); dh = (cl-lev)/lev
                fwd = c[t+5]/cl - 1 if t+5 < n else np.nan
                r1 = c[t]/c[t-1]-1 if t >= 1 else np.nan
                vol20 = np.std(np.diff(np.log(c[max(0,t-20):t+1]))) if t >= 10 else np.nan
                rows.append(dict(coin=coin, w=w, pos=t, grid=(t % 5 == 0), ts=b["timestamp"].iloc[t],
                                 trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                                 fc=b["forecast"].iloc[t], alloc=b["postRebalance_current_allocation"].iloc[t],
                                 nl=nl, dl=dl, nh=nh, dh=dh, fwd=fwd, r1=r1, vol20=vol20))
    df = pd.DataFrame(rows)
    g = df[df.grid & df.fwd.notna()].copy()
    drift = g.groupby("coin").fwd.mean()
    g["ex"] = g.fwd - g.coin.map(drift)
    g["day"] = pd.to_datetime(g.ts).dt.floor("D")
    def st(x, sign=1):
        x = x.dropna()
        v = sign*x["ex"]
        if len(v) < 5: return pd.Series(dict(n=len(v), mean=np.nan, t=np.nan))
        m = v.mean(); d = (v - m).groupby(x["day"]).sum()
        se = np.sqrt((d**2).sum())/len(v)
        return pd.Series(dict(n=len(v), days=d.size, mean=m, t=m/se if se>0 else np.nan))
    out = {}
    g["regime"] = g.trend + "_" + g.agit
    out["all grid by regime (long excess)"] = g.groupby("regime").apply(lambda x: st(x[["ex","day"]]))
    br = g[g.nl >= 3]
    out["broken tested low (nl>=3), short excess, by regime"] = br.groupby("regime").apply(lambda x: st(x[["ex","day"]], -1))
    br2 = g[g.nl >= 1].copy(); br2["nlb"] = br2.nl.clip(upper=5)
    out["below swing low, short excess by touch count"] = br2.groupby("nlb").apply(lambda x: st(x[["ex","day"]], -1))
    br3 = g[g.nl >= 3].copy(); br3["dq"] = pd.qcut(br3.dl, 3, labels=False, duplicates="drop")
    out["broken tested low short excess by depth tercile"] = br3.groupby(["agit","dq"]).apply(lambda x: st(x[["ex","day"]], -1))
    hh = g[g.nh >= 1].copy(); hh["nhb"] = hh.nh.clip(upper=5)
    out["above swing high, long excess by touch count"] = hh.groupby(["agit","nhb"]).apply(lambda x: st(x[["ex","day"]], 1))
    out["broken tested high (nh>=3) long excess by regime"] = g[g.nh>=3].groupby("regime").apply(lambda x: st(x[["ex","day"]], 1))
    g["r1q"] = pd.qcut(g.r1, 5, labels=False)
    out["long excess by prior 1d return quintile x agit"] = g.groupby(["agit","r1q"]).apply(lambda x: st(x[["ex","day"]], 1))
    g["vq"] = pd.qcut(g.vol20, 3, labels=False)
    out["long excess by vol20 tercile x trend"] = g.groupby(["trend","vq"]).apply(lambda x: st(x[["ex","day"]], 1))
    g["wd"] = pd.to_datetime(g.ts).dt.weekday
    out["long excess by weekday"] = g.groupby("wd").apply(lambda x: st(x[["ex","day"]], 1))
    act = g[g.fc < 0]
    out["forecast<0 cases short excess by trend"] = act.groupby("trend").apply(lambda x: st(x[["ex","day"]], -1))
    out["forecast<0 cases short excess by window"] = act.groupby("w").apply(lambda x: st(x[["ex","day"]], -1))
    return out
