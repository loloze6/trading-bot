def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r = c.pct_change()
            s30 = r.rolling(30, min_periods=20).std()
            d = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"])})
            d["z1"] = r / s30
            d["wick"] = ((c - l) / c.shift(1)) / s30
            d["clv"] = ((c - l) / (h - l)).where(h > l)
            d["n1"] = c.shift(-1) / c - 1
            d["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d["reg"] = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            d["alloc"] = b["postRebalance_current_allocation"].astype(float)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    D["x1"] = D["n1"] - D.groupby("coin")["n1"].transform("mean")
    D["wd"] = D.ts.dt.weekday
    D["yr"] = D.ts.dt.year
    def dt(G, col="x1"):
        g = G[[col, "day"]].dropna().groupby("day")[col].sum()
        n = len(g)
        return pd.Series({"mean_pct": G[col].mean()*100, "t_day": g.mean()/(g.std()/np.sqrt(n)) if n > 2 else np.nan, "days": n})
    out = {}
    # weekday by regime, day-clustered
    rr = []
    for reg, G in D.groupby("reg"):
        for wd in [4, 5]:
            s = dt(G[G.wd == wd]); s["reg"] = reg; s["wd"] = wd; rr.append(s)
    out["fri_sat_by_regime"] = pd.DataFrame(rr).round(3)
    F = D[D.fa]
    out["fa_fri_sat_by_year"] = pd.DataFrame([dict(dt(F[(F.wd == wd) & (F.yr == y)]), wd=wd, yr=y)
                                              for wd in [4, 5] for y in sorted(F.yr.unique())]).round(3)
    # down days in fa: fall size x where it closed in range
    Dn = F[F.z1 < 0].dropna(subset=["z1", "clv", "x1"]).copy()
    Dn["fallq"] = pd.qcut(-Dn.z1, 3, labels=["small", "mid", "large"])
    Dn["clvq"] = pd.qcut(Dn.clv, 3, labels=["nearlow", "mid", "nearhigh"])
    out["fa_down_fall_x_clv_mean_pct"] = (Dn.pivot_table(index="fallq", columns="clvq", values="x1", aggfunc="mean")*100).round(3)
    out["fa_down_fall_x_clv_n"] = Dn.pivot_table(index="fallq", columns="clvq", values="x1", aggfunc="count")
    # graded: lower wick (recovery from low, scaled) on down days
    G = Dn.dropna(subset=["wick"])
    sl = stats.linregress(G.wick, G.x1)
    out["fa_down_wick_slope"] = pd.Series({"slope_t": sl.slope/sl.stderr, "n": len(G),
                                           "q_low_pct": G[G.wick <= G.wick.quantile(1/3)].x1.mean()*100,
                                           "q_high_pct": G[G.wick >= G.wick.quantile(2/3)].x1.mean()*100})
    # down days, z1 slope by regime
    rs = []
    for reg, G in D[D.z1 < 0].dropna(subset=["z1", "x1"]).groupby("reg"):
        if len(G) < 50: continue
        sl = stats.linregress(-G.z1, G.x1)
        rs.append({"reg": reg, "n": len(G), "slope_t": sl.slope/sl.stderr,
                   "big_fall_x1_pct": G[G.z1 < G.z1.quantile(0.2)].x1.mean()*100})
    out["down_slope_by_regime"] = pd.DataFrame(rs).round(3)
    return out
