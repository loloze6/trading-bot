def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            if n < 60: continue
            s = pd.Series(np.diff(np.log(c), prepend=np.nan))
            nxt = np.full(n, np.nan); nxt[:n-1] = c[1:]/c[:n-1]-1
            f7 = np.full(n, np.nan); f7[:n-7] = c[7:]/c[:n-7]-1
            net14 = pd.Series(np.log(c)).diff(14)
            er14 = net14 / s.abs().rolling(14).sum()
            vol60 = s.rolling(60, min_periods=20).std()
            bv = b["postRebalance_total_value"].astype(float).values
            br = np.full(n, np.nan); br[1:] = bv[1:]/bv[:-1]-1
            rows.append(pd.DataFrame({"coin": coin, "w": w, "day": b["timestamp"].astype(str).str[:10],
                "pos": np.arange(n), "nxt": nxt, "f7": f7, "er14": er14, "r14": np.exp(net14)-1,
                "z1": s/vol60, "br": br,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "trend": b["regime_trend"].astype(str).values, "agit": b["regime_agitation"].astype(str).values,
                "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek.values}))
    D = pd.concat(rows, ignore_index=True)
    D["mu1"] = D.groupby("coin").nxt.transform("mean")
    D["ex1"] = D.nxt - D.mu1
    def ct(df, col):
        df = df[df[col].notna()]
        if len(df) < 5: return (len(df), np.nan, np.nan)
        dev = df[col] - df[col].mean()
        sums = dev.groupby(df.day).sum(); G = len(sums)
        se = np.sqrt((sums**2).sum()*G/(G-1))/len(df)
        return (len(df), round(df[col].mean()*100, 3), round(df[col].mean()/se, 2))
    res = {}
    # weekday excess, clustered by day; by window half and by trend
    out = []
    for k, s in D.groupby("wd"):
        n, m, t = ct(s, "ex1")
        a = ct(s[s.w.isin([f"w{i}" for i in range(1,10)])], "ex1")
        b2 = ct(s[~s.w.isin([f"w{i}" for i in range(1,10)])], "ex1")
        r = ct(s[s.trend=="rising"], "ex1"); f = ct(s[s.trend=="falling"], "ex1"); ch = ct(s[s.trend=="choppy"], "ex1")
        out.append({"wd": k, "n": n, "ex%": m, "t": t, "w1-9 t": a[2], "w10-18 t": b2[2],
                    "rising%": r[1], "rising t": r[2], "falling%": f[1], "falling t": f[2], "choppy%": ch[1], "choppy t": ch[2]})
    res["weekday excess next day (clustered)"] = pd.DataFrame(out)
    # 14d efficiency continuation, 7d horizon grid 7
    G = D[(D.pos % 7 == 0) & D.f7.notna() & D.er14.notna()].copy()
    G["mu7"] = G.groupby("coin").f7.transform("mean"); G["ex7"] = G.f7 - G.mu7
    G["q"] = pd.qcut(G.er14.rank(method="first"), 5, labels=False)
    out = []
    for k, s in G.groupby("q"):
        n, m, t = ct(s, "ex7"); out.append({"q": k, "lo": round(s.er14.min(),3), "hi": round(s.er14.max(),3), "n": n, "ex7%": m, "t": t})
    res["ER14 quintiles -> ex7"] = pd.DataFrame(out)
    # big down day by regime -> ex next day and f7 grid
    out = []
    for reg, s in D[D.z1 < -1.5].assign(reg=lambda x: x.trend+" "+x.agit).groupby("reg"):
        n, m, t = ct(s, "ex1"); out.append({"reg": reg, "n": n, "ex1%": m, "t": t})
    res["z1<-1.5 next-day excess by regime"] = pd.DataFrame(out)
    # book: position side split & largest book days
    bk = D[D.br.notna()]
    bk = bk.assign(inpos=bk.groupby(["coin","w"]).alloc.shift(1).fillna(0) > 0)
    res["book ret: in pos vs flat"] = bk.groupby("inpos").br.agg(["count","mean","std"])
    top = bk[bk.inpos].copy(); top["q"] = pd.qcut(top.br.rank(method="first"), 10, labels=False)
    res["book in-pos deciles: wd mean, share falling"] = top.groupby("q").agg(mean=("br","mean"), wd=("wd","mean"),
        falling=("trend", lambda x: (x=="falling").mean()), agit=("agit", lambda x: (x=="agitated").mean()))
    return res
