def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            pos = np.arange(len(b))
            d = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]), "z": r / s20,
                "cl": (b["close"] - b["low"]) / rng,
                "f2": c.shift(-2) / c - 1, "f5": c.shift(-5) / c - 1,
                "z5": (c / c.shift(5) - 1) / (s20 * np.sqrt(5)),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "g2": pos % 2 == 0, "g5": pos % 5 == 0,
                "day": ts.dt.normalize(), "year": ts.dt.year})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)

    def prep(h):
        G = D[D["g%d" % h] & D["f%d" % h].notna() & D["z"].notna() & D["z5"].notna()].copy()
        G["ex"] = G["f%d" % h] - G["coin"].map(G.groupby("coin")["f%d" % h].mean())
        return G

    def clus_t(g):
        s = g.groupby("day")["ex"].sum(); n = len(g)
        m = g["ex"].mean()
        se = np.sqrt(((s - s.mean() * 0) ** 2).sum()) / n if n > 0 else np.nan
        se = np.sqrt((g.groupby("day")["ex"].apply(lambda x: (x - m).sum()) ** 2).sum()) / n
        return pd.Series({"n": n, "days": s.size, "mean_ex_pct": 100 * m, "t_day": m / se if se > 0 else np.nan})

    out = {}
    G2 = prep(2); G5 = prep(5)
    for h, G in [(2, G2), (5, G5)]:
        Fa = G[G.trend == "falling"].copy()
        Fa["z5b"] = pd.cut(Fa["z5"], [-np.inf, -2, -1, 0, 1, np.inf])
        out["falling: agit x z5 bucket, h%d" % h] = Fa.groupby(["agit", "z5b"], observed=True).apply(clus_t).round(3)
        sl = {}
        for a, g in Fa.groupby("agit"):
            x = g["z5"].clip(-4, 4)
            res = stats.linregress(x, g["ex"])
            sl[a] = {"n": len(g), "slope_bps": 1e4 * res.slope, "t": res.slope / res.stderr}
        out["falling: slope ex on z5 by agit, h%d" % h] = pd.DataFrame(sl).T.round(3)
    Fs = G5[(G5.trend == "falling") & (G5.z5 < -1)]
    out["falling z5<-1 h5: by window half"] = Fs.assign(half=np.where(Fs.wn <= 9, "w1-9", "w10-18")).groupby(["half", "agit"]).apply(clus_t).round(3)
    out["falling z5<-1 h5: by coin"] = Fs.groupby("coin").apply(clus_t).round(3)
    C = G2[(G2.trend == "choppy") & (G2.z < -1)].copy()
    C["clb"] = pd.cut(C["cl"], [-0.01, 0.33, 1.01])
    out["choppy fall z<-1 h2: agit x close"] = C.groupby(["agit", "clb"], observed=True).apply(clus_t).round(3)
    out["choppy fall z<-1 h2: by half"] = C.assign(half=np.where(C.wn <= 9, "w1-9", "w10-18")).groupby(["half", "agit"]).apply(clus_t).round(3)
    out["choppy fall z<-1 h2: by coin"] = C.groupby("coin").apply(clus_t).round(3)
    R = G5[G5.trend == "rising"].copy()
    R["z5b"] = pd.cut(R["z5"], [-np.inf, 0, 1, 2, np.inf])
    out["rising h5: agit x z5"] = R.groupby(["agit", "z5b"], observed=True).apply(clus_t).round(3)
    return out
