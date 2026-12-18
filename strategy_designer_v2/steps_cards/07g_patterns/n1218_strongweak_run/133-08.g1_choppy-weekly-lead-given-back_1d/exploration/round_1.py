def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = np.log(b["close"].astype(float))
            oc = [np.log(b[f"other_close_{k}"].astype(float)) for k in range(1, 12) if f"other_close_{k}" in b]
            O = pd.concat(oc, axis=1) if oc else None
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for L in (1, 3, 7, 30):
                own = c - c.shift(L)
                oth = (O - O.shift(L)).mean(axis=1)
                gap = own - oth
                # standardise vs own past 60 values
                z = (gap - gap.rolling(60, min_periods=20).mean()) / gap.rolling(60, min_periods=20).std()
                for H in (1, 3, 7):
                    fo = c.shift(-H) - c
                    fot = (O.shift(-H) - O).mean(axis=1)
                    rel = fo - fot
                    idx = np.arange(0, n, H)
                    df = pd.DataFrame({
                        "coin": coin, "w": w, "L": L, "H": H,
                        "gap": gap.values[idx], "z": z.values[idx],
                        "rel": rel.values[idx], "own": fo.values[idx],
                        "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx],
                        "day": ts.dt.floor("D").values[idx], "wd": ts.dt.dayofweek.values[idx],
                        "year": ts.dt.year.values[idx],
                        "fc": b["forecast"].values[idx]})
                    rows.append(df)
    D = pd.concat(rows).dropna(subset=["gap", "rel"])
    D["sgn"] = -np.sign(D["gap"])
    D["fade"] = D["sgn"] * D["rel"]  # positive = lead given back

    def cl_t(df, col):
        g = df.groupby("day")[col].sum()
        m = df[col].mean(); n = len(df)
        dev = df.groupby("day")[col].apply(lambda s: (s - m).sum())
        G = len(dev)
        if G < 3: return np.nan
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / n
        return m / se

    out = {}
    # 1: fade by lookback x horizon x trend
    r = []
    for (L, H, tr), g in D.groupby(["L", "H", "trend"]):
        r.append({"L": L, "H": H, "trend": tr, "n": len(g), "days": g["day"].nunique(),
                  "fade_mean_%": 100*g["fade"].mean(), "t_cl": cl_t(g, "fade"),
                  "corr_gap_rel": g["gap"].corr(g["rel"])})
    out["fade by lookback/horizon/trend"] = pd.DataFrame(r).round(4)
    # 2: by agitation for L7 H7 and L1 H1
    r = []
    for (L, H, ag), g in D[D["L"].isin([1, 7, 30])].groupby(["L", "H", "agit"]):
        if H not in (1, 7): continue
        r.append({"L": L, "H": H, "agit": ag, "n": len(g), "fade_mean_%": 100*g["fade"].mean(), "t_cl": cl_t(g, "fade")})
    out["fade by agitation"] = pd.DataFrame(r).round(4)
    # 3: gap quintile, L7 H7, all regimes and choppy
    g = D[(D.L == 7) & (D.H == 7)].copy()
    g["q"] = pd.qcut(g["gap"], 5, labels=False)
    out["L7H7 gap quintile all"] = g.groupby("q").agg(n=("rel", "size"), gap=("gap", "mean"), rel=("rel", "mean"), own=("own", "mean")).round(4)
    g2 = g[g.trend == "choppy"]
    out["L7H7 gap quintile choppy"] = g2.groupby("q").agg(n=("rel", "size"), gap=("gap", "mean"), rel=("rel", "mean"), own=("own", "mean")).round(4)
    # 4: L1 H1 quintiles all
    g = D[(D.L == 1) & (D.H == 1)].copy()
    g["q"] = pd.qcut(g["gap"], 5, labels=False)
    out["L1H1 gap quintile all"] = g.groupby("q").agg(n=("rel", "size"), gap=("gap", "mean"), rel=("rel", "mean"), own=("own", "mean")).round(4)
    # 5: own return after large own 1d move, H1 and H3, by trend
    g = D[(D.L == 1) & (D.H.isin([1, 3]))].copy()
    r = []
    for (H, tr), gg in g.groupby(["H", "trend"]):
        gg = gg.copy(); gg["q"] = pd.qcut(gg["gap"], 5, labels=False, duplicates="drop")
        for q, x in gg.groupby("q"):
            r.append({"H": H, "trend": tr, "q": q, "n": len(x), "rel_%": 100*x["rel"].mean(), "own_%": 100*x["own"].mean()})
    out["L1 quintiles by trend"] = pd.DataFrame(r).round(3)
    # 6: weekday own and rel H1
    g = D[(D.L == 1) & (D.H == 1)]
    out["weekday H1"] = g.groupby("wd").agg(n=("own", "size"), own_bps=("own", lambda s: 1e4*s.mean()), rel_bps=("rel", lambda s: 1e4*s.mean()),
                                            t_own=("own", lambda s: s.mean()/s.std()*np.sqrt(len(s)))).round(2)
    # 7: L7H7 fade by year, choppy
    g = D[(D.L == 7) & (D.H == 7) & (D.trend == "choppy")]
    out["L7H7 choppy by year"] = g.groupby("year").agg(n=("fade", "size"), fade_pct=("fade", lambda s: 100*s.mean())).round(3)
    return out
