def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            r3 = c / c.shift(3) - 1
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            share = (o3 > 0).sum(axis=1) / valid.replace(0, np.nan)
            omean = o3.mean(axis=1)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "r3": r3, "share": share, "omean": omean,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drifts per coin and horizon on non-overlapping grids
    drift = {}
    for h in H:
        g = D[(D["pos"] % h) == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in H:
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift[h])
    D["up"] = np.sign(D["r3"])
    D["sb"] = pd.cut(D["share"], [-0.01, 0.25, 0.5, 0.75, 1.0], labels=["<=.25", ".25-.5", ".5-.75", ">.75"])

    def tclust(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 5: return (np.nan, np.nan, len(s), 0)
        m = s[col].mean()
        dd = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dd ** 2).sum()) / len(s)
        return (m, m / se if se > 0 else np.nan, len(s), s["day"].nunique())

    out = {}
    # 1) grid 5, by coin direction x share bucket, choppy and all; continuation = x5 signed by coin's 3d move
    for reg in ["choppy", "all"]:
        res = []
        base = D if reg == "all" else D[D["trend"] == "choppy"]
        for h in [1, 3, 5, 10]:
            g = base[(base["pos"] % 5) == 0].copy()
            g["cont"] = g[f"x{h}"] * g["up"]
            for side in [1, -1]:
                for sb in g["sb"].cat.categories:
                    s = g[(g["up"] == side) & (g["sb"] == sb)]
                    m, t, n, nd = tclust(s, "cont")
                    res.append({"h": h, "coinmove": "up" if side > 0 else "down", "share_up": sb,
                                "cont_mean%": round(100 * m, 3) if m == m else m, "t": round(t, 2) if t == t else t, "n": n, "days": nd})
        out[f"continuation_{reg}"] = pd.DataFrame(res)
    # 2) the tested case by trend regime: coin up, share>0.5, short-signed 5d excess
    g = D[(D["pos"] % 5) == 0]
    s = g[(g["r3"] > 0) & (g["share"] > 0.5)].copy()
    s["short"] = -s["x5"]
    res = []
    for tr in ["rising", "falling", "choppy", "unknown"]:
        for ag in ["calm", "agitated"]:
            m, t, n, nd = tclust(s[(s["trend"] == tr) & (s["agit"] == ag)], "short")
            res.append({"trend": tr, "agit": ag, "short_mean%": round(100*m,3) if m==m else m, "t": round(t,2) if t==t else t, "n": n})
    out["broadrise_short_by_regime"] = pd.DataFrame(res)
    # 3) choppy broad rise by coin and by year
    sc = s[s["trend"] == "choppy"]
    out["choppy_broadrise_by_coin"] = sc.groupby("coin")["short"].agg(["mean", "count"])
    out["choppy_broadrise_by_year"] = sc.groupby("year")["short"].agg(["mean", "count"])
    # 4) relative move: coin r3 minus others mean, and subsequent 5d excess (all regimes, choppy)
    for reg in ["all", "choppy"]:
        base = g if reg == "all" else g[g["trend"] == "choppy"]
        b2 = base.dropna(subset=["r3", "omean", "x5", "share"])
        rel = b2["r3"] - b2["omean"]
        out[f"corr_{reg}"] = pd.Series({
            "corr r3,x5": b2["r3"].corr(b2["x5"]),
            "corr rel,x5": rel.corr(b2["x5"]),
            "corr omean,x5": b2["omean"].corr(b2["x5"]),
            "corr share,x5": b2["share"].corr(b2["x5"]),
            "n": len(b2)})
    return out
