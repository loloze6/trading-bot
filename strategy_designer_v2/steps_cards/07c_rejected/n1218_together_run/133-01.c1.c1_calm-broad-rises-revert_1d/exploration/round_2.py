def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            up = (o3 > 0).sum(axis=1); dn = (o3 < 0).sum(axis=1)
            share_dn = dn / valid.replace(0, np.nan)
            share_up = up / valid.replace(0, np.nan)
            r3 = c / c.shift(3) - 1
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "r3": r3,
                               "share_dn": share_dn, "share_up": share_up, "nvalid": valid,
                               "agit": b["regime_agitation"], "trend": b["regime_trend"],
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in (3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    for h in (3, 5, 10):
        g = D[D.pos % h == 0]
        dr = g.groupby("coin")[f"f{h}"].mean()
        D[f"d{h}"] = D["coin"].map(dr)
        D[f"u{h}"] = D[f"f{h}"] - D[f"d{h}"]

    def tcl(x, day):
        x = pd.DataFrame({"x": x, "d": day}).dropna()
        n = len(x)
        if n < 5: return np.nan, 0
        m = x["x"].mean()
        s = x.groupby("d")["x"].apply(lambda v: (v - m).sum())
        G = len(s)
        se = np.sqrt((s**2).sum() * G / (G - 1)) / n
        return m / se, G

    out = {}
    res = []
    for h in (3, 5, 10):
        g = D[(D.pos % h == 0) & D.r3.notna() & D[f"u{h}"].notna() & (D.agit == "calm") & (D.nvalid >= 3)].copy()
        dn = g[g.r3 < 0].copy()
        # short direction of a fall continuing: -u
        dn["cont"] = -dn[f"u{h}"]; dn["tot"] = -dn[f"f{h}"]
        dn["bq"] = pd.cut(dn.share_dn, [-0.01, 0.5, 0.75, 0.9, 1.0])
        for bq, s in dn.groupby("bq", observed=True):
            t, G = tcl(s["cont"], s["day"])
            res.append({"h": h, "bin": str(bq), "n": len(s), "days": G,
                        "cont%": 100 * s["cont"].mean(), "total%": 100 * s["tot"].mean(), "t": t})
        b = dn[dn.share_dn > 0.5]
        out[f"calm_broadfall_h{h}_by_year"] = b.groupby("year")["cont"].agg(["count", lambda x: 100 * x.mean()])
        if h == 5:
            out["calm_broadfall_h5_by_coin"] = b.groupby("coin")["cont"].agg(["count", lambda x: 100 * x.mean()])
            out["calm_broadfall_h5_by_trend"] = b.groupby("trend")["cont"].agg(["count", lambda x: 100 * x.mean()])
            out["calm_broadfall_h5_by_window"] = b.groupby("w")["cont"].agg(["count", lambda x: 100 * x.mean()])
            # magnitude of coin's own fall
            b2 = b.copy(); b2["mq"] = pd.qcut(b2.r3, 3, labels=["big", "mid", "small"])
            out["calm_broadfall_h5_by_ownfall"] = b2.groupby("mq", observed=True)["cont"].agg(["count", lambda x: 100 * x.mean()])
        # broad rises in calm at h, giveback
        up = g[(g.r3 > 0) & (g.share_up > 0.5)].copy()
        t, G = tcl(-up[f"u{h}"], up["day"])
        res.append({"h": h, "bin": "UP broad (short dir)", "n": len(up), "days": G,
                    "cont%": -100 * up[f"u{h}"].mean(), "total%": -100 * up[f"f{h}"].mean(), "t": t})
    out["calm_falls_by_breadth"] = pd.DataFrame(res)
    # usual move
    g5 = D[(D.pos % 5 == 0)]
    out["usual_5d_sd%"] = float(100 * g5.groupby("coin")["f5"].std().mean())
    out["usual_10d_sd%"] = float(100 * D[D.pos % 10 == 0].groupby("coin")["f10"].std().mean())
    return out
