def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]; v = b["volume"]
            r = c.pct_change()
            sma = c.rolling(20).mean(); sd = r.rolling(20).std()
            f = pd.DataFrame({
                "stretch": (c / sma - 1) / sd,
                "ret5": c / c.shift(5) - 1,
                "ret20": c / c.shift(20) - 1,
                "ret1z": r / sd,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "rangez": ((hi - lo) / c) / sd,
                "volz": np.log(v / v.rolling(20).mean()),
                "low20dist": (c / lo.rolling(20).min() - 1) / sd,
                "high20dist": (c / hi.rolling(20).max() - 1) / sd,
                "sdratio": sd / r.rolling(60).std(),
                "downdays10": (r < 0).rolling(10).sum(),
            })
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            # age in regime
            age = fc.groupby((~fc).cumsum()).cumsum()
            f["age"] = age
            f["weekday"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["fwd"] = c.shift(-H) / c - 1 - drift[coin]
            f["fc"] = fc; f["coin"] = coin; f["win"] = w
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = f.iloc[list(range(0, len(f), H))]
            rows.append(g)
    d = pd.concat(rows)
    d = d[d["fc"] & d["fwd"].notna()].copy()
    d["short"] = -d["fwd"]
    out = {"n cases": len(d), "mean short excess": d["short"].mean()}
    feats = ["stretch","ret5","ret20","ret1z","clv","rangez","volz","low20dist","high20dist","sdratio","downdays10","age"]
    res = []
    for ft in feats:
        x = d[[ft, "short"]].dropna()
        if len(x) < 30: continue
        sl = stats.linregress(x[ft], x["short"])
        q = pd.qcut(x[ft].rank(method="first"), 5, labels=False)
        qm = x.groupby(q)["short"].mean()
        res.append({"feat": ft, "n": len(x), "slope_t": sl.slope / sl.stderr, "rho": stats.spearmanr(x[ft], x["short"])[0],
                    "q1": qm.iloc[0], "q2": qm.iloc[1], "q3": qm.iloc[2], "q4": qm.iloc[3], "q5": qm.iloc[4]})
    out["features vs short excess 5d"] = pd.DataFrame(res).round(4)
    out["by weekday"] = d.groupby("weekday")["short"].agg(["count","mean"]).round(4)
    out["by coin"] = d.groupby("coin")["short"].agg(["count","mean"]).round(4)
    out["by window"] = d.groupby("win")["short"].agg(["count","mean"]).round(4)
    return out
