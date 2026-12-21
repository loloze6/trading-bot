def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = b[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]].astype(float)
            r5o = oc / oc.shift(5) - 1
            ndown = (r5o < 0).sum(axis=1)
            nup = (r5o > 0).sum(axis=1)
            nav = r5o.notna().sum(axis=1)
            sdown = (ndown / nav.replace(0, np.nan)).values
            sup = (nup / nav.replace(0, np.nan)).values
            r5 = pd.Series(c).pct_change(5).values
            n = len(b)
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for h in (1, 3, 5, 10, 20):
                for t in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, t=t, ts=str(b["timestamp"].iloc[t]),
                                     yr=yr[t], r5=r5[t], sdown=sdown[t], sup=sup[t], nav=nav.iloc[t],
                                     agit=b["regime_agitation"].iloc[t], trend=b["regime_trend"].iloc[t],
                                     fwd=c[t + h] / c[t] - 1))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["r5", "sdown"])
    d = d[d["nav"] >= 3]

    def cls(r):
        if r.r5 < 0:
            return "fall_broad" if r.sdown > 0.5 else "fall_lone"
        if r.r5 > 0:
            return "rise_broad" if r.sup > 0.5 else "rise_lone"
        return "flat"
    d["cls"] = d.apply(cls, axis=1)

    def summ(g):
        dd = g.groupby("ts")["ex"].sum()
        m = g["ex"].mean()
        se = dd.std(ddof=1) * np.sqrt(len(dd)) / len(g) if len(dd) > 1 else np.nan
        return pd.Series({"n": len(g), "days": len(dd), "mean_ex_%": 100 * m, "t": m / se if se else np.nan})

    out["by_class_horizon_all"] = d.groupby(["h", "cls"]).apply(summ).round(3)
    cal = d[d["agit"] == "calm"]
    out["calm_by_class_horizon"] = cal.groupby(["h", "cls"]).apply(summ).round(3)
    ag = d[d["agit"] == "agitated"]
    out["agitated_by_class_horizon"] = ag.groupby(["h", "cls"]).apply(summ).round(3)
    # grading by share bucket, falls, calm, h in 5 and 10
    f = cal[cal["r5"] < 0].copy()
    f["sbin"] = pd.cut(f["sdown"], [-0.01, 0.25, 0.5, 0.75, 0.9, 1.0])
    out["calm_falls_by_sharebin_h5_h10"] = f[f["h"].isin([5, 10])].groupby(["h", "sbin"]).apply(summ).round(3)
    r = cal[cal["r5"] > 0].copy()
    r["sbin"] = pd.cut(r["sup"], [-0.01, 0.25, 0.5, 0.75, 0.9, 1.0])
    out["calm_rises_by_sharebin_h5_h10"] = r[r["h"].isin([5, 10])].groupby(["h", "sbin"]).apply(summ).round(3)
    fb = cal[(cal["cls"] == "fall_broad") & (cal["h"] == 10)]
    out["calm_fallbroad_h10_by_coin"] = fb.groupby("coin").apply(summ).round(3)
    out["calm_fallbroad_h10_by_year"] = fb.groupby("yr").apply(summ).round(3)
    out["calm_fallbroad_h10_by_trend"] = fb.groupby("trend").apply(summ).round(3)
    # size of coin's own fall within broad falls, calm h10
    fb2 = fb.copy()
    fb2["mbin"] = pd.qcut(fb2["r5"], 4, duplicates="drop")
    out["calm_fallbroad_h10_by_ownfall_quartile"] = fb2.groupby("mbin").apply(summ).round(3)
    return out
