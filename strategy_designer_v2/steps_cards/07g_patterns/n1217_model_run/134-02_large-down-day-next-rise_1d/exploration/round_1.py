def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            nr = c.shift(-1) / c - 1
            r3 = c.shift(-3) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "day": ts.dt.floor("D"), "wd": ts.dt.weekday,
                               "year": ts.dt.year, "r": r, "z": z, "nr": nr, "r3": r3,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "rng": (b["high"] - b["low"]) / c,
                               "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                               "vol": b["volume"].astype(float),
                               "volz": np.log(b["volume"].astype(float) + 1) - np.log(b["volume"].astype(float) + 1).rolling(20).mean()})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["nr"].mean()
    d["ex"] = d["nr"] - d["coin"].map(drift)
    drift3 = d[d.pos % 3 == 0].groupby("coin")["r3"].mean()
    d["ex3"] = d["r3"] - d["coin"].map(drift3)
    d = d.dropna(subset=["z", "ex"])

    def ct(sub, col="ex"):
        s = sub.dropna(subset=[col])
        if len(s) < 10:
            return pd.Series({"n": len(s), "mean_bp": np.nan, "t": np.nan})
        m = s[col].mean()
        g = (s[col] - m).groupby(s["day"]).sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return pd.Series({"n": len(s), "days": D, "mean_bp": m * 1e4, "t": m / se if se > 0 else np.nan})

    out = {}
    d["zb"] = pd.cut(d["z"], [-np.inf, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 2.5, np.inf])
    out["next day excess by z bin"] = d.groupby("zb", observed=True).apply(ct)
    d3 = d[d.pos % 3 == 0]
    out["next 3d excess by z bin (grid)"] = d3.groupby("zb", observed=True).apply(lambda s: ct(s, "ex3"))
    d["reg"] = d["trend"].astype(str) + "_" + d["agit"].astype(str)
    d["side"] = np.where(d["z"] <= -1.5, "bigdown", np.where(d["z"] >= 1.5, "bigup", "mid"))
    out["by regime x side"] = d.groupby(["reg", "side"]).apply(ct).unstack("side")
    out["by trend x side"] = d.groupby(["trend", "side"]).apply(ct).unstack("side")
    out["by weekday (next day excess)"] = d.groupby("wd").apply(ct)
    out["by weekday x side"] = d[d.side != "mid"].groupby(["side", "wd"]).apply(ct)
    # close location on big days
    bd = d[d.side != "mid"].copy()
    bd["clvb"] = pd.cut(bd["clv"], [-0.01, 0.33, 0.67, 1.01])
    out["big days by side x close location"] = bd.groupby(["side", "clvb"], observed=True).apply(ct)
    bd["vb"] = pd.qcut(bd["volz"], 3, labels=["lowvol", "midvol", "hivol"])
    out["big days by side x volume tercile"] = bd.groupby(["side", "vb"], observed=True).apply(ct)
    out["by year x side"] = d[d.side != "mid"].groupby(["side", "year"]).apply(ct)
    # book: daily returns
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd)
    br = dd.groupby(["win", "day"])["book_return"].mean().dropna()
    out["book daily mean bp by window"] = br.groupby(level=0).agg(["count", "mean", "std"]).mul([1, 1e4, 1e4])
    return out
