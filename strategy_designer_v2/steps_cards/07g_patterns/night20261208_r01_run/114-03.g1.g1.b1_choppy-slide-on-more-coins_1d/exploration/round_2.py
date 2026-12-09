def explore(data):
    import pandas as pd, numpy as np
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            hi = b["high"].astype(float).values; lo = b["low"].astype(float).values
            n = len(b)
            tr = b["regime_trend"].astype(str).values
            ag = b["regime_agitation"].astype(str).values
            age = np.zeros(n); prev = np.array([""]*n, dtype=object)
            for i in range(n):
                if i > 0 and tr[i] == tr[i-1]:
                    age[i] = age[i-1] + 1; prev[i] = prev[i-1]
                else:
                    age[i] = 0; prev[i] = tr[i-1] if i > 0 else "start"
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            s = pd.Series(r1)
            vol20 = s.rolling(20).std().values
            vol60 = s.rolling(60, min_periods=40).std().values
            alloc = b["postRebalance_current_allocation"].astype(float).values
            for i in range(0, n - H, H):
                if i < 20:
                    continue
                j0 = max(0, i - 59)
                rng_hi = hi[j0:i+1].max(); rng_lo = lo[j0:i+1].min()
                rows.append(dict(coin=coin, w=w, ts=b["timestamp"].iloc[i],
                                 fwd=c[i+H]/c[i]-1, past20=c[i]/c[i-20]-1,
                                 past60=(c[i]/c[i-60]-1) if i >= 60 else np.nan,
                                 dd60=c[i]/rng_hi-1,
                                 pos60=(c[i]-rng_lo)/(rng_hi-rng_lo) if rng_hi > rng_lo else np.nan,
                                 volratio=vol20[i]/vol60[i] if vol60[i] > 0 else np.nan,
                                 tr=tr[i], ag=ag[i], age=age[i], prev=prev[i],
                                 bookfwd=np.nansum(alloc[i:i+H]*np.r_[c[i+1:i+H+1]/c[i:i+H]-1])))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    def summ(g):
        dd = g.groupby("day")["ex"].sum(); nd = len(dd)
        t = g["ex"].sum() / (dd.std(ddof=1) * np.sqrt(nd)) if nd > 2 else np.nan
        return pd.Series(dict(n=len(g), days=nd, mean_ex=g["ex"].mean(), t=t, mean_fwd=g["fwd"].mean()))
    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 20: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = g[x].values - g[x].mean(); y = g["ex"].values
        b_ = (X*y).sum()/(X*X).sum(); a = y.mean()
        e = y - a - b_*X
        sc = pd.Series(X*e).groupby(g["day"].values).sum()
        se = np.sqrt((sc**2).sum())/(X*X).sum()
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), slope=b_, t=b_/se))
    out = {}
    ch = df[df.tr == "choppy"]
    feats = ["past20", "past60", "dd60", "pos60", "volratio", "age"]
    out["choppy slopes"] = pd.DataFrame({f: slope(ch, f) for f in feats}).T
    cr = ch[ch.prev == "rising"]
    out["choppy-from-rising slopes"] = pd.DataFrame({f: slope(cr, f) for f in feats}).T
    cc = ch[ch.ag == "calm"]
    out["choppy calm slopes"] = pd.DataFrame({f: slope(cc, f) for f in feats}).T
    out["choppy-from-rising by year"] = cr.groupby("year").apply(summ)
    out["choppy-from-rising by coin"] = cr.groupby("coin").apply(summ)
    out["choppy-from-rising by agitation"] = cr.groupby("ag").apply(summ)
    cr2 = cr.copy(); cr2["dq"] = pd.qcut(cr2["dd60"], 3, labels=False)
    out["choppy-from-rising by dd60 tercile"] = cr2.groupby("dq").apply(summ)
    ch2 = ch.copy(); ch2["pq"] = pd.qcut(ch2["pos60"], 3, labels=False)
    out["choppy by pos60 tercile"] = ch2.groupby(["prev", "pq"]).apply(summ)
    fc = df[(df.tr == "falling") & (df.ag == "calm")]
    out["falling calm slopes"] = pd.DataFrame({f: slope(fc, f) for f in feats}).T
    out["book fwd by prev (choppy)"] = ch.groupby("prev")["bookfwd"].agg(["count", "mean"])
    return out
