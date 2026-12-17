def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; lo = b["low"].values; hi = b["high"].values
            n = len(b)
            low20 = pd.Series(lo).rolling(20, min_periods=20).min().values
            high20 = pd.Series(hi).rolling(20, min_periods=20).max().values
            r1 = pd.Series(c).pct_change().values
            vol20 = pd.Series(r1).rolling(20, min_periods=15).std().values
            ret5 = pd.Series(c).pct_change(5).values
            ret20 = pd.Series(c).pct_change(20).values
            # swing-low cluster count (recomputed)
            cnt = np.full(n, np.nan)
            sl = np.zeros(n, bool)
            for i in range(2, n-2):
                if lo[i] == lo[i-2:i+3].min(): sl[i] = True
            for t in range(92, n):
                idx = [i for i in range(t-90, t-1) if sl[i]]
                levs = lo[idx]
                above = levs[levs >= c[t]]
                if len(above) == 0: cnt[t] = 0; continue
                ref = above.min()
                cnt[t] = np.sum(np.abs(levs/ref - 1) <= 0.02)
            for t in range(0, n-H, H):
                rows.append(dict(coin=coin, w=w, fwd=c[t+H]/c[t]-1, fc=b["forecast"].iloc[t],
                    pos=b["postRebalance_current_allocation"].iloc[t],
                    trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                    height=c[t]/low20[t]-1 if low20[t]==low20[t] else np.nan,
                    depth=1-c[t]/high20[t] if high20[t]==high20[t] else np.nan,
                    vol=vol20[t], r5=ret5[t], r20=ret20[t], cnt=cnt[t],
                    wd=pd.Timestamp(b["timestamp"].iloc[t]).dayofweek, t=t))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    def summ(g):
        x = g["ex"].dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    out = {}
    out["all excess by case"] = df.groupby(df.fc<0).apply(summ)
    out["by regime"] = df.groupby(["trend","agit"]).apply(summ)
    out["cases by regime"] = df[df.fc<0].groupby(["trend","agit"]).apply(summ)
    df["cntb"] = pd.cut(df.cnt, [-1,0,1,2,3,4,100])
    out["by cluster count"] = df.groupby("cntb").apply(summ)
    for v in ["height","depth","vol","r5","r20"]:
        d = df.dropna(subset=[v]).copy()
        d["q"] = d.groupby("coin")[v].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
        out["quintile "+v] = d.groupby("q").apply(summ)
        out["quintile "+v+" in cases"] = d[d.fc<0].groupby("q").apply(summ)
    out["weekday"] = df.groupby("wd").apply(summ)
    # book daily
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dl.append(d.assign(coin=coin, w=w))
    D = pd.concat(dl)
    out["book by window"] = D.groupby("w").agg(br=("book_return","mean"), cr=("coin_return","mean"), n=("book_return","count"))
    return out
