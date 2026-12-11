def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            c = b["close"].astype(float).reset_index(drop=True); v = b["volume"].astype(float).reset_index(drop=True)
            o = b["open"].astype(float).reset_index(drop=True)
            r = c.pct_change()
            vr = v / v.shift(1).rolling(30).mean()
            dist = (c / c.rolling(20).mean() - 1) / r.rolling(20).std()
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").reset_index(drop=True)
            t = b["regime_trend"].reset_index(drop=True); a = b["regime_agitation"].reset_index(drop=True)
            pos = b["postRebalance_current_allocation"].reset_index(drop=True)
            n = len(c)
            for h in (3, 5, 10):
                for i in range(0, n - h, h):
                    recs.append((coin, w, h, day[i], c[i+h]/c[i]-1, vr[i], dist[i], r[i], t[i], a[i], pos[i]))
    G = pd.DataFrame(recs, columns=["coin","w","h","day","ret","vr","dist","r1","trend","agit","pos"])
    G = G.join(G.groupby(["coin","h"])["ret"].mean().rename("mh"), on=["coin","h"]); G["ex"] = G["ret"] - G["mh"]
    R = G[G.trend == "rising"].dropna(subset=["vr","dist","r1"]).copy()
    def ct(x):
        s = x.groupby(R.loc[x.index, "day"]).sum(); n = len(s)
        if n < 3: return pd.Series({"n": len(x), "days": n, "mean_%": x.mean()*100, "t_day": np.nan})
        se = np.sqrt((s**2).sum()*n/(n-1)) / len(x)
        return pd.Series({"n": len(x), "days": n, "mean_%": x.mean()*100, "t_day": x.mean()/se})
    R["burst"] = R.vr > 1
    R["upday"] = R.r1 > 0
    R["stretched"] = R.dist > R.groupby("h")["dist"].transform("median")
    out["burst_up_stretch"] = R.groupby(["h","burst","upday"])["ex"].apply(ct).unstack()
    out["burst_by_stretch_half"] = R[R.burst].groupby(["h","stretched"])["ex"].apply(ct).unstack()
    # graded: dist * vr product, within bursts
    B = R[R.burst & (R.h == 5)].copy()
    B["score"] = B.dist.clip(lower=0) * np.log(B.vr)
    B["sq"] = pd.qcut(B.score.rank(method="first"), 4, labels=False)
    out["h5_burst_score_q"] = B.groupby("sq")["ex"].apply(ct).unstack()
    out["h5_burst_spearman"] = pd.Series({"dist": stats.spearmanr(B.dist, B.ex)[0], "score": stats.spearmanr(B.score, B.ex)[0], "n": len(B)})
    # stretched bursts by coin and window halves
    S = R[R.burst & R.stretched & (R.h == 5)]
    out["h5_stretched_burst_by_coin"] = S.groupby("coin")["ex"].agg(["size","mean"])
    S2 = S.assign(half=np.where(S.w.str[1:].astype(int) <= 12, "w1-12", "w13-18"))
    out["h5_stretched_burst_by_half"] = S2.groupby("half")["ex"].agg(["size","mean"])
    out["h5_stretched_burst_by_agit"] = S.groupby("agit")["ex"].apply(ct).unstack()
    # all regimes: does it hold outside rising?
    A = G.dropna(subset=["vr","dist"]); A = A[(A.h == 5) & (A.vr > 1)].copy()
    A["stretched"] = A.dist > A.dist.median()
    out["h5_burst_stretch_by_trend"] = A.groupby(["trend","stretched"])["ex"].agg(["size","mean"])
    # book: position held when stretched vs near mean (h5 cells in pos)
    P = R[(R.h == 5) & (R.pos > 0)]
    out["h5_inpos_by_stretch"] = P.groupby("stretched")["ex"].apply(ct).unstack()
    return out
