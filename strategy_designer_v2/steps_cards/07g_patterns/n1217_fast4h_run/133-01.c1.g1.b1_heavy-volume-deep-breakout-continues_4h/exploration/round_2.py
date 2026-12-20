def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 50: continue
            h, l, c, o, v = b["high"], b["low"], b["close"], b["open"], b["volume"]
            ph = h.shift(1).rolling(6).max(); pl = l.shift(1).rolling(6).min()
            rng = (h - l); mr = rng.shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            fwd3 = c.shift(-3) / c - 1
            fwd6 = c.shift(-6) / c - 1
            fwd1 = c.shift(-1) / c - 1
            r5d = c / c.shift(30) - 1
            vol30 = (c.pct_change()).rolling(30).std()
            ts = pd.to_datetime(b["timestamp"], utc=True, errors="coerce")
            idx = np.arange(0, len(b), 3)
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "fwd": fwd3.values[idx], "fwd6": fwd6.values[idx], "fwd1": fwd1.values[idx],
                "bo": ((c - ph) / mr).values[idx],
                "bd": ((pl - c) / mr).values[idx],
                "barret": ((c - o) / mr).values[idx],
                "clpos": ((c - l) / (h - l)).values[idx],
                "vr": vr.values[idx],
                "r5d": (r5d / (vol30 * np.sqrt(30))).values[idx],
                "day": ts.dt.floor("D").values[idx],
                "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx],
                "barbig": (rng / mr).values[idx],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["fwd", "bo", "vr", "r5d"])
    for col in ["fwd", "fwd6", "fwd1"]:
        D["ex_" + col] = D[col] - D.groupby("coin")[col].transform("mean")
    D["ex"] = D["ex_fwd"]
    def st(g, col="ex"):
        g = g.dropna(subset=[col]); x = g[col]; n = len(x)
        if n < 5: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan, "days": 0})
        dev = x - x.mean()
        ds = dev.groupby(g["day"]).sum()
        se = np.sqrt((ds**2).sum()) / n
        return pd.Series({"n": n, "mean%": 100*x.mean(), "t": x.mean()/se if se > 0 else np.nan, "days": g["day"].nunique()})
    out = {}
    up = D[D["bo"] > 0].copy()
    edges = [0, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 100]
    up["b"] = pd.cut(up["bo"], edges)
    out["close above: distance bins (ranges)"] = up.groupby("b").apply(st)
    out["close above: distance bins, 6-bar"] = up.groupby("b").apply(lambda g: st(g, "ex_fwd6"))
    out["close above: distance bins, 1-bar"] = up.groupby("b").apply(lambda g: st(g, "ex_fwd1"))
    up["deep"] = up["bo"] > 0.75
    up["heavy"] = up["vr"] >= 1.5
    out["close above: deep x heavy"] = up.groupby(["deep", "heavy"]).apply(st)
    out["deep close above by coin"] = up[up.deep].groupby("coin").apply(st)
    wn = up["w"].str[1:].astype(int)
    up["wg"] = pd.cut(wn, [0, 6, 12, 15, 18])
    out["deep close above by window group"] = up[up.deep].groupby("wg").apply(st)
    out["deep close above by trend"] = up[up.deep].groupby("trend").apply(st)
    out["deep close above by agitation"] = up[up.deep].groupby("agit").apply(st)
    out["deep close above by 5d return tercile"] = up[up.deep].groupby(pd.qcut(up[up.deep]["r5d"], 3, labels=False)).apply(st)
    out["deep close above by bar size tercile"] = up[up.deep].groupby(pd.qcut(up[up.deep]["barbig"], 3, labels=False)).apply(st)
    dn = D[D["bd"] > 0].copy()
    dn["b"] = pd.cut(dn["bd"], edges)
    out["close below: distance bins"] = dn.groupby("b").apply(st)
    # bars by own body size (no level), mirror check
    D["body_q"] = pd.qcut(D["barret"], 10, labels=False)
    out["bar body (close-open)/range decile"] = D.groupby("body_q").apply(st)
    # falling calm: graded by 5d return
    fc = D[(D.trend == "falling") & (D.agit == "calm")]
    out["falling calm by 5d return quintile"] = fc.groupby(pd.qcut(fc["r5d"], 5, labels=False)).apply(st)
    rc = D[(D.trend == "rising") & (D.agit == "calm")]
    out["rising calm by 5d return quintile"] = rc.groupby(pd.qcut(rc["r5d"], 5, labels=False)).apply(st)
    return out
