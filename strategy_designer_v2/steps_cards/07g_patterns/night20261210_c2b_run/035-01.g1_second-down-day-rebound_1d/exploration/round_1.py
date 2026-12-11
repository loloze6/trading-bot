def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float); v = b["volume"].astype(float)
            r = c.pct_change()
            s30 = r.rolling(30, min_periods=20).std()
            d = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"])})
            d["r1"] = r
            d["z1"] = r / s30
            d["rng"] = (h - l) / c.shift(1) / s30
            d["clv"] = ((c - l) / (h - l)).where(h > l)
            d["z3"] = (c / c.shift(3) - 1) / (s30 * np.sqrt(3))
            d["z10"] = (c / c.shift(10) - 1) / (s30 * np.sqrt(10))
            d["vol"] = v / v.rolling(30, min_periods=20).mean()
            dn = (r < 0).astype(int)
            st = dn.groupby((dn != dn.shift()).cumsum()).cumsum() * dn
            d["streak"] = st
            d["dist_low20"] = c / l.rolling(20, min_periods=10).min() - 1
            d["n1"] = c.shift(-1) / c - 1
            d["n3"] = c.shift(-3) / c - 1
            d["n5"] = c.shift(-5) / c - 1
            d["pos"] = np.arange(len(b))
            d["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d["alloc"] = b["postRebalance_current_allocation"].astype(float)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    mu = D.groupby("coin")["n1"].transform("mean")
    mu3 = D[D.pos % 3 == 0].groupby("coin")["n3"].mean()
    mu5 = D[D.pos % 5 == 0].groupby("coin")["n5"].mean()
    D["x1"] = D["n1"] - mu
    D["x3"] = D["n3"] - D["coin"].map(mu3)
    D["x5"] = D["n5"] - D["coin"].map(mu5)
    F = D[D.fa].copy()
    out = {}
    out["counts"] = pd.Series({"fa_bars": len(F), "fa_days": F.day.nunique(), "all_bars": len(D)})
    def dayt(s, days):
        g = pd.DataFrame({"s": s, "d": days}).dropna().groupby("d")["s"].sum()
        n = len(g)
        tot = pd.DataFrame({"s": s}).dropna()
        return s.mean(), g.mean() / (g.std() / np.sqrt(n)) if n > 2 else np.nan, n
    res = []
    for feat in ["z1", "rng", "clv", "z3", "z10", "vol", "streak", "dist_low20"]:
        for hz, col, step in [(1, "x1", 1), (3, "x3", 3), (5, "x5", 5)]:
            G = F[F.pos % step == 0][[feat, col, "day"]].dropna()
            if len(G) < 30: continue
            q = pd.qcut(G[feat].rank(method="first"), 5, labels=False)
            m = G.groupby(q)[col].mean()
            # slope t clustered by day (simple): corr t
            sl = stats.linregress(G[feat], G[col])
            res.append({"feat": feat, "h": hz, "n": len(G), "q1": m.iloc[0]*100, "q2": m.iloc[1]*100,
                        "q3": m.iloc[2]*100, "q4": m.iloc[3]*100, "q5": m.iloc[4]*100,
                        "slope_t": sl.slope / sl.stderr, "rho": stats.spearmanr(G[feat], G[col])[0]})
    out["fa_quintiles_pct"] = pd.DataFrame(res).round(3)
    # weekday / hour irrelevant (1d): weekday
    F["wd"] = F.ts.dt.weekday
    out["fa_weekday_x1"] = F.groupby("wd")["x1"].agg(["mean", "count", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))]).round(4)
    out["fa_year_x1"] = F.groupby(F.ts.dt.year)["x1"].agg(["mean", "count"]).round(4)
    out["fa_coin_x1"] = F.groupby("coin")["x1"].agg(["mean", "count"]).round(4)
    # compare to other regimes for z1 slope next day
    D["reg"] = D.groupby(level=0).ngroup() if False else 0
    return out
