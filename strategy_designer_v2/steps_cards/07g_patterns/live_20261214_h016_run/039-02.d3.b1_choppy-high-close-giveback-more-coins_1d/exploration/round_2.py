def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            if len(b) < 30:
                continue
            ts = pd.to_datetime(b["timestamp"])
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = 2 * (b["close"] - b["low"]) / rng - 1
            r0 = b["close"].pct_change()
            vol = r0.rolling(30, min_periods=15).std()
            r5 = b["close"] / b["close"].shift(5) - 1
            hi20 = b["high"].rolling(20, min_periods=10).max()
            lo20 = b["low"].rolling(20, min_periods=10).min()
            pos20 = 2 * (b["close"] - lo20) / (hi20 - lo20) - 1
            body = (b["close"] - b["open"]) / rng
            nxt = b["close"].shift(-1) / b["close"] - 1
            n2 = b["close"].shift(-2) / b["close"] - 1
            g2 = (np.arange(len(b)) % 2 == 0)
            df = pd.DataFrame({
                "coin": coin, "day": ts.dt.floor("D"), "cl": cl, "r0": r0,
                "z0": r0 / vol, "r5z": r5 / (vol * np.sqrt(5)), "pos20": pos20,
                "body": body, "rngz": (rng / b["close"]) / vol,
                "nxt": nxt, "n2": n2, "g2": g2,
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["nxt"].mean()
    mu2 = d[d.g2].groupby("coin")["n2"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(mu)
    d["ex2"] = d["n2"] - d["coin"].map(mu2)

    def tstat(x, days):
        s = pd.DataFrame({"x": x, "d": days}).dropna()
        if len(s) < 5:
            return {"mean%": np.nan, "t": np.nan, "n": len(s), "days": 0}
        m = s.x.mean()
        dev = (s.x - m).groupby(s.d).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / len(s)
        return {"mean%": m * 100, "t": m / se if se > 0 else np.nan, "n": len(s), "days": G}

    def tab(sub, col, target="ex", q=5):
        s = sub.dropna(subset=[col, target]).copy()
        s["bin"] = pd.qcut(s[col], q, labels=False, duplicates="drop")
        out = {}
        for k, g in s.groupby("bin"):
            r = tstat(g[target], g["day"]); r["lo"] = g[col].min(); r["hi"] = g[col].max()
            out[k] = r
        return pd.DataFrame(out).T

    def slope(sub, x, y="ex"):
        s = sub.dropna(subset=[x, y])
        X = s[x] - s[x].mean()
        b = (X * s[y]).sum() / (X ** 2).sum()
        e = s[y] - s[y].mean() - b * X
        sc = (X * e).groupby(s["day"]).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return {"slope_bps": b * 1e4, "t": b / se, "n": len(s), "days": G}

    R = d[d.reg]
    res = {}
    # extreme-weighted close location: cl^3 and cl positive-only
    R = R.assign(cl3=R.cl ** 3, clpos=R.cl.clip(lower=0), clneg=R.cl.clip(upper=0),
                 combo=R.cl.clip(lower=0) * R.r5z.clip(lower=0),
                 combo20=R.cl.clip(lower=0) * R.pos20.clip(lower=0))
    sl = {}
    for x in ["cl", "cl3", "clpos", "clneg", "r5z", "pos20", "body", "combo", "combo20"]:
        sl[x] = slope(R, x)
    res["slopes_regime_ex1"] = pd.DataFrame(sl).T
    sl2 = {}
    R2 = R[R.g2]
    for x in ["cl", "clpos", "r5z", "pos20", "combo", "combo20"]:
        sl2[x] = slope(R2, x, "ex2")
    res["slopes_regime_ex2_grid"] = pd.DataFrame(sl2).T
    res["pos20_quint_ex1"] = tab(R, "pos20")
    res["body_quint_ex1"] = tab(R, "body")
    # high close split by 20-day position
    hc = R[R.cl > 0.5]
    o = {}
    for k, g in hc.groupby(pd.qcut(hc.pos20, 3, labels=False)):
        o[k] = tstat(g.ex, g.day)
    res["highclose_by_pos20_tercile"] = pd.DataFrame(o).T
    # same slopes in other regimes for comparison
    o = {}
    for (tr, ag), g in d.groupby(["trend", "agit"]):
        if tr == "unknown" or ag == "unknown":
            continue
        r = slope(g, "cl"); r2 = slope(g.assign(cp=g.cl.clip(lower=0)), "cp")
        o[f"{tr}_{ag}"] = {"cl_slope_bps": r["slope_bps"], "cl_t": r["t"], "clpos_slope_bps": r2["slope_bps"], "clpos_t": r2["t"], "n": r["n"]}
    res["cl_slope_by_regime"] = pd.DataFrame(o).T
    return res
