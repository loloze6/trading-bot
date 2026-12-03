def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float); v = df["volume"].astype(float)
            ratio = (v.rolling(30).mean() / v.shift(30).rolling(30).mean()).values
            vr5 = (v.rolling(5).mean() / v.shift(5).rolling(30).mean()).values
            ret3 = c.pct_change(3).values; ret5 = c.pct_change(5).values; ret10 = c.pct_change(10).values
            cv = c.values; n = len(df)
            for h in (3, 5, 10):
                for t in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ret=cv[t+h]/cv[t]-1, ratio=ratio[t], vr5=vr5[t],
                        ret3=ret3[t], ret5=ret5[t], ret10=ret10[t],
                        tr=df["regime_trend"].iloc[t], ag=df["regime_agitation"].iloc[t],
                        day=pd.Timestamp(df["timestamp"].iloc[t]).floor("D"),
                        year=pd.Timestamp(df["timestamp"].iloc[t]).year))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin","h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    ra = d[(d.tr=="rising") & (d.ag=="agitated")].copy()
    out = {}
    def clt(g, x, y="ex"):
        g = g.dropna(subset=[x, y])
        if len(g) < 10: return pd.Series(dict(n=len(g), days=np.nan, slope=np.nan, t=np.nan))
        X = g[x].values; Y = g[y].values
        xm = X - X.mean(); b = (xm*(Y - Y.mean())).sum() / (xm**2).sum()
        e = Y - Y.mean() - b*xm
        s = pd.Series(xm*e).groupby(g["day"].values).sum()
        se = np.sqrt((s**2).sum()) / (xm**2).sum()
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), slope=b, t=b/se))
    res = []
    for h in (3, 5, 10):
        g = ra[ra.h==h]
        for x in ("ret3", "ret5", "ret10", "ratio", "vr5"):
            r = clt(g, x); r["h"] = h; r["x"] = x; res.append(r)
    out["slopes_rising_agitated"] = pd.DataFrame(res)
    res = []
    rc = d[(d.tr=="rising") & (d.ag=="calm")]
    for h in (3, 5, 10):
        r = clt(rc[rc.h==h], "ret5"); r["h"] = h; res.append(r)
    out["slopes_ret5_rising_calm"] = pd.DataFrame(res)
    g = ra[ra.h==5].dropna(subset=["ret5"])
    out["h5_ret5_by_coin"] = g.groupby("coin").apply(lambda x: clt(x, "ret5"))
    out["h5_ret5_by_year"] = g.groupby("year").apply(lambda x: clt(x, "ret5"))
    g2 = g[g.ret5 < 0]
    out["h5_falls_only_slope"] = clt(g2, "ret5").to_frame().T
    g3 = g.dropna(subset=["vr5"]).copy()
    g3["vol"] = np.where(g3.vr5 > g3.vr5.median(), "loud", "quiet")
    g3["px"] = np.where(g3.ret5 < 0, "fell5", "rose5")
    out["h5_ret5_x_vr5"] = g3.groupby(["px","vol"]).agg(n=("ex","size"), ex=("ex","mean"), sd=("ex","std"))
    g3["fallxvol"] = np.minimum(g3.ret5, 0) * g3.vr5
    out["h5_fall_times_vol_slope"] = clt(g3, "fallxvol").to_frame().T
    return out
