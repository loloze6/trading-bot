def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            up = (o3 > 0).sum(axis=1)
            dn = (o3 < 0).sum(axis=1)
            share_up = up / valid.replace(0, np.nan)
            net = (up - dn) / valid.replace(0, np.nan)
            r3 = c / c.shift(3) - 1
            mkt3 = o3.mean(axis=1)
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "r3": r3, "share_up": share_up, "net": net, "mkt3": mkt3,
                               "agit": b["regime_agitation"], "trend": b["regime_trend"],
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in (1, 2, 3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon on grid
    out = {}
    for h in (1, 3, 5, 10):
        g = D[D.pos % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map(drift)

    def tstat(x, day):
        x = pd.DataFrame({"x": x, "d": day}).dropna()
        s = x.groupby("d")["x"].sum()
        G = len(s)
        if G < 3: return (np.nan, G)
        m = x["x"].mean(); n = len(x)
        se = np.sqrt((s - s.mean()*0).pow(2).sum() * 0 + ((x.groupby("d")["x"].apply(lambda v: (v - m).sum()))**2).sum() * G/(G-1)) / n
        return (m/se, G)

    res = []
    for h in (1, 3, 5, 10):
        g = D[(D.pos % h == 0) & D.r3.notna() & D[f"u{h}"].notna()].copy()
        g["mv"] = np.where(g.r3 > 0, "up", "down")
        g["breadth"] = np.where(g.mv == "up", g.share_up, 1 - g.share_up - (g.net.isna()*0))
        # breadth in coin's direction: share of others moving same way
        g["with"] = np.where(g.mv == "up", (1+g.net)/2, (1-g.net)/2)
        g["grp"] = np.where(g["with"] > 0.5, "broad", "lone")
        g["cont"] = np.where(g.mv == "up", g[f"u{h}"], -g[f"u{h}"])
        for ag in ["calm", "agitated", "all"]:
            gg = g if ag == "all" else g[g.agit == ag]
            for (mv, grp), s in gg.groupby(["mv", "grp"]):
                t, G = tstat(s["cont"], s["day"])
                res.append({"h": h, "agit": ag, "move": mv, "grp": grp, "n": len(s), "days": G,
                            "cont_mean%": 100*s["cont"].mean(), "t": t})
    out["continuation_by_group"] = pd.DataFrame(res)

    # calm, up, broad: graded by breadth quartile, by year, by trend, h=5
    g = D[(D.pos % 5 == 0) & D.r3.notna() & D.u5.notna()].copy()
    g["with_up"] = (1+g.net)/2
    cu = g[(g.agit == "calm") & (g.r3 > 0)].copy()
    cu["bq"] = pd.cut(cu.with_up, [-0.01, 0.25, 0.5, 0.75, 0.9, 1.0])
    out["calm_up_by_breadth_u5%"] = cu.groupby("bq")["u5"].agg(["count", lambda x: 100*x.mean()])
    cb = cu[cu.with_up > 0.5]
    out["calm_broadup_by_year_u5%"] = cb.groupby("year")["u5"].agg(["count", lambda x: 100*x.mean()])
    out["calm_broadup_by_trend_u5%"] = cb.groupby("trend")["u5"].agg(["count", lambda x: 100*x.mean()])
    out["calm_broadup_by_coin_u5%"] = cb.groupby("coin")["u5"].agg(["count", lambda x: 100*x.mean()])
    # relative: coin's excess vs market 3d, and forward excess vs market
    return out
