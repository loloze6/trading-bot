def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            width = (h - l) / c / vol20
            clv = (c - l) / (h - l).replace(0, np.nan)
            ret1 = r1
            ret5 = c / c.shift(5) - 1
            ret20 = c / c.shift(20) - 1
            hi20 = h.rolling(20).max(); lo20 = l.rolling(20).min()
            pos20 = (c - lo20) / (hi20 - lo20)
            volr = b["volume"] / b["volume"].rolling(20).mean()
            for H in (3, 5):
                fwd = c.shift(-H) / c - 1
                idx = np.arange(0, len(b), H)
                d = pd.DataFrame({
                    "coin": coin, "win": w, "H": H,
                    "fwd": fwd.iloc[idx].values,
                    "width": width.iloc[idx].values, "clv": clv.iloc[idx].values,
                    "ret1z": (ret1 / vol20).iloc[idx].values,
                    "ret5z": (ret5 / vol20).iloc[idx].values,
                    "ret20": ret20.iloc[idx].values, "pos20": pos20.iloc[idx].values,
                    "volr": volr.iloc[idx].values, "vol20": vol20.iloc[idx].values,
                    "wd": pd.to_datetime(b["timestamp"]).dt.weekday.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values,
                    "pos": b["postRebalance_current_allocation"].iloc[idx].values,
                })
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd"])
    out = {}
    # coin's normal drift per H over all windows
    df["drift"] = df.groupby(["coin", "H"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    cc = df[(df.trend == "choppy") & (df.agit == "calm")]
    out["counts choppy calm by H"] = cc.groupby("H").size()
    res = []
    for H in (3, 5):
        s = cc[cc.H == H]
        for v in ["width", "clv", "ret1z", "ret5z", "ret20", "pos20", "volr", "vol20"]:
            t = s[[v, "ex"]].dropna()
            if len(t) > 20:
                lr = stats.linregress(t[v], t["ex"])
                res.append({"H": H, "var": v, "n": len(t), "slope_t": lr.slope / lr.stderr, "corr": lr.rvalue})
    out["slopes choppy calm"] = pd.DataFrame(res)
    # quintiles of key vars, H=3 and 5
    for v in ["width", "ret5z", "pos20", "ret20", "volr"]:
        for H in (3, 5):
            s = cc[cc.H == H].dropna(subset=[v]).copy()
            s["q"] = pd.qcut(s[v], 5, labels=False, duplicates="drop")
            g = s.groupby("q")["ex"].agg(["count", "mean", "std"])
            g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
            out[f"q {v} H{H}"] = g
    s = cc[cc.H == 3]
    g = s.groupby("wd")["ex"].agg(["count", "mean", "std"]); g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
    out["weekday H3"] = g
    g = s.groupby("coin")["ex"].agg(["count", "mean"])
    out["coin H3"] = g
    # all regimes, for comparison of width
    res = []
    for (tr, ag), s in df[df.H == 3].groupby(["trend", "agit"]):
        t = s[["width", "ex"]].dropna()
        if len(t) > 30:
            lr = stats.linregress(t["width"], t["ex"])
            res.append({"trend": tr, "agit": ag, "n": len(t), "width_t": lr.slope / lr.stderr, "mean_ex": t["ex"].mean()})
    out["width by regime H3"] = pd.DataFrame(res)
    return out
