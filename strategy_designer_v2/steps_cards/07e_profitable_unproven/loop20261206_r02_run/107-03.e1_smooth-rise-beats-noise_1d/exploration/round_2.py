def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]
    def grid(h):
        recs = []
        for c in bars:
            for w, b in bars[c].items():
                cl = pd.Series(b["close"].values)
                r1 = cl.pct_change()
                ret20 = cl.pct_change(20)
                vol20 = r1.rolling(20).std() * np.sqrt(20)
                ret10 = cl.pct_change(10)
                vol10 = r1.rolling(10).std() * np.sqrt(10)
                ret40 = cl.pct_change(40)
                vol40 = r1.rolling(40).std() * np.sqrt(40)
                rc = ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
                fc = b["forecast"].values
                ts = pd.to_datetime(b["timestamp"]).dt.floor("D").values
                for i in range(0, len(cl)-h, h):
                    fcprev = fc[i-h] if i-h >= 0 else np.nan
                    recs.append((c, w, ts[i], cl[i+h]/cl[i]-1, rc[i], fc[i], fc[i]-fcprev,
                                 ret20[i]/vol20[i] if vol20[i]>0 else np.nan,
                                 ret10[i]/vol10[i] if vol10[i]>0 else np.nan,
                                 ret40[i]/vol40[i] if vol40[i]>0 else np.nan, ret20[i]))
        G = pd.DataFrame(recs, columns=["coin","win","day","fr","rc","fc","dfc","ratio","ratio10","ratio40","r20"])
        G["ab"] = G["fr"] - G.groupby("coin")["fr"].transform("mean")
        G["year"] = pd.to_datetime(G["day"]).dt.year
        return G
    def clt(df, x, y="ab"):
        df = df.dropna(subset=[x, y])
        if len(df) < 15: return (np.nan, np.nan, len(df))
        X = df[x].values - df[x].mean(); Y = df[y].values - df[y].mean()
        b = (X*Y).sum()/(X*X).sum()
        e = Y - b*X
        s = pd.Series(X*e).groupby(df["day"].values).sum()
        G_ = len(s)
        se = np.sqrt((s**2).sum()*G_/(G_-1))/(X*X).sum()
        return (b, b/se, len(df))
    rows = []
    for h in [3, 5, 10]:
        G = grid(h); Gr = G[G.rc]
        for x in ["fc","dfc","ratio","ratio10","ratio40","r20"]:
            b, t, n = clt(Gr, x)
            rows.append({"h": h, "x": x, "slope": b, "t_clustered": t, "n": n})
        if h == 5:
            r5 = []
            for c, sub in Gr.groupby("coin"):
                b, t, n = clt(sub, "ratio"); r5.append({"grp": c, "slope": b, "t": t, "n": n, "mean_ab%": sub["ab"].mean()*100})
            b, t, n = clt(Gr[~Gr.coin.isin(["BTCUSD","ETHUSD"])], "ratio")
            r5.append({"grp": "not BTC/ETH", "slope": b, "t": t, "n": n})
            for y, sub in Gr.groupby("year"):
                b, t, n = clt(sub, "ratio"); r5.append({"grp": str(y), "slope": b, "t": t, "n": n, "mean_ab%": sub["ab"].mean()*100})
            out["h5 ratio slope by coin / year (clustered)"] = pd.DataFrame(r5)
            # terciles of ratio among positive-ratio cases
            pos = Gr[Gr.ratio > 0].copy()
            pos["q"] = pd.qcut(pos["ratio"].rank(method="first"), 4, labels=False)
            out["h5 positive ratio quartiles"] = pos.groupby("q").agg(n=("ab","size"), ratio_mean=("ratio","mean"), ab_mean_pct=("ab", lambda s: s.mean()*100), fr_mean_pct=("fr", lambda s: s.mean()*100), share_up=("fr", lambda s: (s>0).mean()))
            neg = Gr[Gr.ratio <= 0]
            out["h5 ratio<=0 cases"] = pd.Series({"n": len(neg), "ab_mean%": neg["ab"].mean()*100, "fr_mean%": neg["fr"].mean()*100})
        if h == 10:
            pos = Gr[Gr.ratio > 0].copy()
            pos["q"] = pd.qcut(pos["ratio"].rank(method="first"), 3, labels=False)
            out["h10 positive ratio terciles"] = pos.groupby("q").agg(n=("ab","size"), ratio_mean=("ratio","mean"), ab_mean_pct=("ab", lambda s: s.mean()*100), fr_mean_pct=("fr", lambda s: s.mean()*100))
    out["clustered slopes in rising calm"] = pd.DataFrame(rows)
    return out
