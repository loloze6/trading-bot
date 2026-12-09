def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").copy()
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float)
            r0 = c / c.shift(1) - 1
            sd20 = r0.rolling(20).std()
            z = r0 / sd20
            dom = ts.dt.day; dim = ts.dt.days_in_month
            tom = (dom == dim) | (dom <= 3)
            df = pd.DataFrame({"coin": coin, "win": w, "r0": r0.values, "z": z.values, "tom": tom.values,
                               "day": ts.dt.floor("D").values, "year": ts.dt.year.values,
                               "reg": (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).values,
                               "fc": b["forecast"].astype(float).values,
                               "alloc": b["postRebalance_current_allocation"].astype(float).values,
                               "i": np.arange(len(b))})
            for h in (1, 2, 3, 5):
                df[f"r{h}"] = (c.shift(-h) / c - 1).values
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["r0"].mean()
    for h in (1, 2, 3, 5):
        d[f"x{h}"] = d[f"r{h}"] - d["coin"].map(drift) * h
    out = {}
    def clt(g, col, wcol=None):
        g = g.dropna(subset=[col])
        if len(g) < 3: return pd.Series({"n": len(g)})
        wts = g[wcol] if wcol else pd.Series(1.0, index=g.index)
        m = (g[col] * wts).sum() / wts.sum()
        dev = ((g[col] - m) * wts).groupby(g["day"]).sum()
        K = len(dev)
        se = np.sqrt((dev ** 2).sum() * K / (K - 1)) / wts.sum()
        return pd.Series({"n": len(g), "days": K, "mean%": m * 100, "t": m / se})
    cs = d[(d["fc"] > 0) & (d["reg"] == "rising agitated")]
    out["explore cases: weighted / unweighted, by horizon"] = pd.DataFrame(
        {f"h{h}": pd.concat([clt(cs, f"x{h}", "fc").add_prefix("w_"), clt(cs, f"x{h}").add_prefix("u_")]) for h in (1, 2, 3, 5)})
    med = cs["fc"].median()
    out["cases by forecast half (h1)"] = cs.groupby(cs["fc"] >= med).apply(lambda g: clt(g, "x1"))
    out["cases by window group (h1)"] = cs.groupby("year").apply(lambda g: clt(g, "x1"))
    ra = d[(d["reg"] == "rising agitated") & d["tom"] & (d["z"] < 0)]
    out["RA TOM down days, all (not only fc>0), by horizon"] = pd.DataFrame({f"h{h}": clt(ra, f"x{h}") for h in (1, 2, 3, 5)})
    out["RA TOM down days by year h1"] = ra.groupby("year").apply(lambda g: clt(g, "x1"))
    out["share of RA TOM down days with fc>0"] = float((ra["fc"] > 0).mean())
    out["share of cases with alloc>0"] = float((cs["alloc"] > 0).mean())
    allra = d[(d["reg"] == "rising agitated") & d["tom"]]
    out["RA TOM: next-day excess by z bin (clustered)"] = allra.groupby(pd.cut(allra["z"], [-np.inf, -1, -0.3, 0, 0.3, 1, np.inf])).apply(lambda g: clt(g, "x1"))
    tomall = d[d["tom"]]
    out["all regimes TOM: corr z vs x1 by year"] = tomall.groupby("year").apply(lambda g: g[["z", "x1"]].dropna().corr().iloc[0, 1])
    return out
