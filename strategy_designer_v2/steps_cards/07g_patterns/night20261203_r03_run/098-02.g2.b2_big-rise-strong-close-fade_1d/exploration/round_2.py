def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            rng = (h - l).replace(0, np.nan)
            df = pd.DataFrame({
                "coin": coin, "w": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "z1": r1 / sd20.shift(1),
                "cl": (c - l) / rng,
                "uwick": (h - np.maximum(o, c)) / rng,
                "body": (c - o) / rng,
                "rngz": ((h - l) / c) / ((h - l) / c).rolling(20).mean(),
                "volr": b["volume"] / b["volume"].rolling(20).mean(),
                "f1": c.shift(-1) / c - 1,
                "f2": c.shift(-2) / c - 1,
                "f3": c.shift(-3) / c - 1,
                "i": np.arange(len(b)),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def clt(x):
        s = x.groupby("day")["ex"].sum()
        G = len(s); n = len(x)
        if G < 3: return pd.Series({"n": n, "days": G, "mean_bps": np.nan, "t_day": np.nan})
        m = x["ex"].mean()
        dev = x.assign(dv=x["ex"] - m).groupby("day")["dv"].sum()
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / n
        return pd.Series({"n": n, "days": G, "mean_bps": m * 1e4, "t_day": m / se})
    for H in [1, 2, 3]:
        g = d[d["i"] % H == 0].dropna(subset=["f%d" % H])
        dr = g.groupby("coin")["f%d" % H].mean()
        g = g.assign(ex=-(g["f%d" % H] - g["coin"].map(dr)))
        rc = g[g["rc"]].dropna(subset=["cl", "z1"])
        rc = rc.assign(clq=pd.qcut(rc["cl"], 3, labels=["lo", "mid", "hi"]),
                       zq=pd.qcut(rc["z1"], 3, labels=["dn", "flat", "up"]))
        out["H%d cl tercile" % H] = rc.groupby("clq", observed=True).apply(clt)
        if H == 2:
            out["H2 cl x z1"] = rc.groupby(["clq", "zq"], observed=True).apply(clt)
            out["H2 cl tercile by window hi-lo"] = rc.groupby(["w", "clq"], observed=True)["ex"].mean().unstack() * 1e4
            out["H2 cl tercile by coin"] = rc.groupby(["coin", "clq"], observed=True)["ex"].mean().unstack() * 1e4
            out["H2 corr ex~cl spearman"] = stats.spearmanr(rc["cl"], rc["ex"]).correlation
            out["H2 uwick tercile"] = rc.dropna(subset=["uwick"]).groupby(pd.qcut(rc["uwick"], 3), observed=True).apply(clt)
            out["H2 body tercile"] = rc.dropna(subset=["body"]).groupby(pd.qcut(rc["body"], 3), observed=True).apply(clt)
            out["H2 cl x rngz"] = rc.dropna(subset=["rngz"]).groupby(["clq", pd.qcut(rc["rngz"], 2, labels=["narrow", "wide"])], observed=True).apply(clt)
            out["H2 cl x volr"] = rc.dropna(subset=["volr"]).groupby(["clq", pd.qcut(rc["volr"], 2, labels=["lowv", "highv"])], observed=True).apply(clt)
            # graded: ex regressed on cl, day-clustered via OLS slope t (simple)
            sl = stats.linregress(rc["cl"], rc["ex"])
            out["H2 slope ex on cl (bps per unit cl), t"] = pd.Series({"slope_bps": sl.slope * 1e4, "t": sl.slope / sl.stderr, "n": len(rc)})
    return out
