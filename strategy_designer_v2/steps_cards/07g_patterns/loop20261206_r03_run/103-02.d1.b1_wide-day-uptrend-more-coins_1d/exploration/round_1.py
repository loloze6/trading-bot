def explore(data):
    import numpy as np, pandas as pd
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            b["ret1"] = r
            b["std20"] = r.rolling(20).std()
            b["width"] = (b["high"] - b["low"]) / c / b["std20"]
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"])
            b["r20"] = c / c.shift(20) - 1
            b["r5"] = c / c.shift(5) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r1z"] = r / b["std20"]
            b["dd20"] = c / c.rolling(20).max() - 1
            b["vol_ratio"] = b["volume"] / b["volume"].rolling(20).mean()
            b["volchg"] = b["std20"] / r.rolling(60).std()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fwd"] = c.shift(-H) / c - 1 - drift[coin]
            b["pos"] = b["postRebalance_current_allocation"]
            b["ts"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = b.iloc[np.arange(0, len(b), H)]
            g = g[(g["regime_trend"] == "rising") & (g["regime_agitation"] == "agitated")]
            g = g.assign(coin=coin, win=w)
            rows.append(g)
    d = pd.concat(rows).dropna(subset=["fwd"])
    out = {"cases_rising_agitated": len(d), "mean_fwd_all": d["fwd"].mean(),
           "t_all": d["fwd"].mean() / d["fwd"].std() * np.sqrt(len(d))}
    def qtab(f):
        x = d.dropna(subset=[f])
        q = pd.qcut(x[f], 5, labels=False, duplicates="drop")
        t = x.groupby(q)["fwd"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / t["std"] * np.sqrt(t["count"])
        t["fmean"] = x.groupby(q)[f].mean()
        # day-clustered slope t of fwd on rank
        rk = x[f].rank(pct=True) - 0.5
        y = x["fwd"] - x["fwd"].mean()
        beta = (rk * y).sum() / (rk ** 2).sum()
        e = y - beta * rk
        sc = (rk * e).groupby(x["ts"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (rk ** 2).sum()
        t.loc["slope_t", "mean"] = beta / se
        return t.round(4)
    for f in ["width", "clv", "ret1", "r1z", "r5", "r10", "r20", "dd20", "vol_ratio", "volchg"]:
        out["q_" + f] = qtab(f)
    wt = d.groupby("wd")["fwd"].agg(["count", "mean", "std"]); wt["t"] = wt["mean"] / wt["std"] * np.sqrt(wt["count"])
    out["weekday"] = wt.round(4)
    yt = d.groupby("yr")["fwd"].agg(["count", "mean"]); out["year"] = yt.round(4)
    out["by_coin"] = d.groupby("coin")["fwd"].agg(["count", "mean"]).round(4)
    return out
