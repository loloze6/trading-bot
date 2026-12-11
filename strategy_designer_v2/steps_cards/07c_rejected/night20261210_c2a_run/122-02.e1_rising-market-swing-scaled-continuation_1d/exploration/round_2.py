def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    H = (1, 2, 3, 5, 10)
    for coin, wins in data["bars"].items():
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            r5 = c / c.shift(5) - 1
            sc = r5 / (sd * np.sqrt(5))
            r1s = r1 / sd
            vr = np.log(v.rolling(5).mean() / v.shift(5).rolling(60, min_periods=30).mean())
            vr1 = np.log(v / v.shift(1).rolling(60, min_periods=30).mean())
            wn = int(str(w).lstrip("w"))
            df = pd.DataFrame({"coin": coin, "win": wn, "i": np.arange(len(b)),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "sc": sc, "r1s": r1s, "vr": vr, "vr1": vr1,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in H:
                df[f"f{h}"] = c.shift(-h) / c - 1 - drift[(coin, h)]
                df[f"g{h}"] = (df["i"] % h == 0)
            rows.append(df)
    d = pd.concat(rows)
    rise = d[d.trend == "rising"]

    def clus(x, y, day):
        X = np.column_stack([np.ones(len(x)), x])
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(day.values).sum().values
        V = XtXi @ (g.T @ g) @ XtXi
        return b[1], b[1] / np.sqrt(V[1, 1]), len(np.unique(day.values))

    out = {}
    res = []
    for h in H:
        s = rise[rise[f"g{h}"] & rise.sc.notna() & rise[f"f{h}"].notna() & (rise.sc > 0)]
        for name, ss in (("all", s), ("calm", s[s.agit == "calm"]), ("agitated", s[s.agit == "agitated"]),
                         ("noDOGE", s[s.coin != "DOGEUSD"]), ("w<=12", s[s.win <= 12]), ("w>12", s[s.win > 12])):
            if len(ss) < 20:
                continue
            sl, t, nd = clus(ss.sc.values, ss[f"f{h}"].values, ss.day)
            rho = stats.spearmanr(ss.sc, ss[f"f{h}"]).correlation
            res.append({"h": h, "set": name, "n": len(ss), "days": nd, "slope": sl, "t_clus": t, "spearman": rho,
                        "mean_ex": ss[f"f{h}"].mean()})
    out["sc_slope_clustered"] = pd.DataFrame(res)

    # volume among rises: clustered slope of fwd excess on vr, controlling nothing, per horizon
    res = []
    for h in H:
        s = rise[rise[f"g{h}"] & rise.sc.notna() & rise.vr.notna() & rise[f"f{h}"].notna() & (rise.sc > 0)]
        for name, ss in (("all", s), ("noDOGE", s[s.coin != "DOGEUSD"]), ("calm", s[s.agit == "calm"]), ("agitated", s[s.agit == "agitated"])):
            if len(ss) < 20:
                continue
            sl, t, nd = clus(ss.vr.values, ss[f"f{h}"].values, ss.day)
            res.append({"h": h, "set": name, "n": len(ss), "slope_vr": sl, "t_clus": t,
                        "spearman": stats.spearmanr(ss.vr, ss[f"f{h}"]).correlation})
    out["vol_slope_rises"] = pd.DataFrame(res)

    # one-day rise scaled, next 1 and 3 days, and its volume
    res = []
    for h in (1, 3):
        s = rise[rise[f"g{h}"] & rise.r1s.notna() & rise[f"f{h}"].notna() & (rise.r1s > 0)]
        sl, t, nd = clus(s.r1s.values, s[f"f{h}"].values, s.day)
        res.append({"h": h, "x": "r1s", "n": len(s), "slope": sl, "t": t})
        s2 = s[s.vr1.notna()]
        sl, t, nd = clus(s2.vr1.values, s2[f"f{h}"].values, s2.day)
        res.append({"h": h, "x": "vr1 on up days", "n": len(s2), "slope": sl, "t": t})
    out["one_day_rise"] = pd.DataFrame(res)

    # h1 sc quintiles on rises, rising
    s1 = rise[rise.sc.notna() & rise.f1.notna() & (rise.sc > 0)].copy()
    s1["q"] = pd.qcut(s1.sc, 5, labels=False)
    out["h1_sc_quint"] = s1.groupby("q").agg(n=("f1", "size"), sc=("sc", "mean"), ex=("f1", "mean"))
    s3 = rise[rise.g3 & rise.sc.notna() & rise.f3.notna() & (rise.sc > 0)].copy()
    s3["q"] = pd.qcut(s3.sc, 5, labels=False)
    out["h3_sc_quint"] = s3.groupby("q").agg(n=("f3", "size"), ex=("f3", "mean"), med=("f3", "median"))
    # volume quintile of rises at h3 and h1 (all bars for h1)
    s1v = s1[s1.vr.notna()].copy()
    s1v["vq"] = pd.qcut(s1v.vr, 5, labels=False)
    out["h1_vol_quint_rises"] = s1v.groupby("vq").agg(n=("f1", "size"), vr=("vr", "mean"), ex=("f1", "mean"), med=("f1", "median"))
    return out
