def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 60: continue
            h, l, c, o, v = b.high, b.low, b.close, b.open, b.volume
            H6 = h.shift(1).rolling(6).max(); L6 = l.shift(1).rolling(6).min()
            rng = (h - l).shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b.timestamp).dt.floor("D"),
                "hour": pd.to_datetime(b.timestamp).dt.hour,
                "trend": b.regime_trend, "agit": b.regime_agitation,
                "up_pierce": (h - H6) / rng, "up_close": (c - H6) / rng,
                "dn_pierce": (L6 - l) / rng, "dn_close": (L6 - c) / rng,
                "vr": vr, "ret1": (c / c.shift(1) - 1) / (rng / c),
                "f3": c.shift(-3) / c - 1, "f6": c.shift(-6) / c - 1,
            })
            d["grid3"] = (np.arange(len(b)) % 3 == 0)
            d["grid6"] = (np.arange(len(b)) % 6 == 0)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin, grid over all windows
    dr3 = D[D.grid3].groupby("coin").f3.mean(); dr6 = D[D.grid6].groupby("coin").f6.mean()
    D["u3"] = D.f3 - D.coin.map(dr3); D["u6"] = D.f6 - D.coin.map(dr6)

    def stat(sub, col, sign, grid):
        s = sub[sub[grid]].dropna(subset=[col])
        if len(s) < 20: return pd.Series({"n": len(s), "mean%": np.nan, "t": np.nan, "days": 0})
        x = sign * s[col]
        g = x.groupby(s.day).sum(); nd = len(g)
        m = x.mean()
        se = np.sqrt(((x - m).groupby(s.day).sum() ** 2).sum()) / len(x)
        return pd.Series({"n": len(s), "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": nd})

    out = {}
    sw_up = (D.up_pierce > 0) & (D.up_close < 0)   # swept high, closed back in -> short
    sw_dn = (D.dn_pierce > 0) & (D.dn_close < 0)   # swept low, closed back in -> long
    br_up = D.up_close > 0; br_dn = D.dn_close > 0
    res = {}
    for name, m, sg in [("sweep high fade(short)", sw_up, -1), ("sweep low (long)", sw_dn, 1),
                        ("close above high (long)", br_up, 1), ("close below low (long)", br_dn, 1)]:
        for col, grid in [("u3", "grid3"), ("u6", "grid6")]:
            res[(name, col)] = stat(D[m], col, sg, grid)
    out["situations"] = pd.DataFrame(res).T

    # by regime
    res = {}
    for name, m, sg in [("sweep high short", sw_up, -1), ("sweep low long", sw_dn, 1),
                        ("break up long", br_up, 1), ("break dn long", br_dn, 1)]:
        for (t, a), g in D[m].groupby(["trend", "agit"]):
            res[(name, t, a)] = stat(g, "u6", sg, "grid6")
    out["by_regime_u6"] = pd.DataFrame(res).T

    # break down: depth tertiles, volume tertiles
    res = {}
    for name, m, sg, depth in [("sweep low long", sw_dn, 1, "dn_pierce"), ("sweep high short", sw_up, -1, "up_pierce"),
                               ("break dn long", br_dn, 1, "dn_close"), ("break up long", br_up, 1, "up_close")]:
        s = D[m].copy()
        s["q"] = pd.qcut(s[depth], 3, labels=["lo", "mid", "hi"])
        s["vq"] = pd.qcut(s.vr, 3, labels=["lo", "mid", "hi"])
        for q, g in s.groupby("q", observed=True): res[(name, "depth", q)] = stat(g, "u6", sg, "grid6")
        for q, g in s.groupby("vq", observed=True): res[(name, "vol", q)] = stat(g, "u6", sg, "grid6")
    out["grades_u6"] = pd.DataFrame(res).T

    # large bar moves in general
    s = D.copy(); s["rq"] = pd.qcut(s.ret1, 10, labels=False, duplicates="drop")
    out["after_bar_return_decile_u6"] = pd.DataFrame({q: stat(g, "u6", 1, "grid6") for q, g in s.groupby("rq")}).T
    out["by_hour_u6"] = pd.DataFrame({q: stat(g, "u6", 1, "grid6") for q, g in D.groupby("hour")}).T
    return out
