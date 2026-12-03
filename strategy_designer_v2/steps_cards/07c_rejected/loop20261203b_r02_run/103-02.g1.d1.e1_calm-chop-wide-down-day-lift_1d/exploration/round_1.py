def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            ratio = (b["high"] - b["low"]) / (b["high"] - b["low"]).rolling(20).mean() - 1
            body = b["close"] / b["open"] - 1
            year = pd.to_datetime(b["timestamp"]).dt.year
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            for h in (1, 3, 5, 10):
                fwd = b["close"].shift(-h) / b["close"] - 1
                grid = (np.arange(len(b)) % h) == 0
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "ratio": ratio, "body": body,
                                  "rng": rng, "fwd": fwd, "cc": cc, "grid": grid, "year": year})
                rows.append(d[grid & d["fwd"].notna()])
    df = pd.concat(rows, ignore_index=True)
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["unu"] = df["fwd"] - df["drift"]
    c = df[df["cc"] & df["ratio"].notna()].copy()
    c["wq"] = pd.qcut(c["ratio"], 4, labels=["q1narrow", "q2", "q3", "q4wide"])
    c["dir"] = np.where(c["body"] < 0, "down", "up")
    def agg(g):
        x = g["unu"]
        n = len(x)
        return pd.Series({"n": n, "mean_unu_%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan,
                          "mean_tot_%": 100 * g["fwd"].mean()})
    out = {}
    out["cc_all_by_h"] = c.groupby("h").apply(agg)
    for h in (1, 5, 10):
        out[f"h{h}_width_x_dir"] = c[c.h == h].groupby(["wq", "dir"]).apply(agg)
    c5 = c[c.h == 5]
    out["h5_width_q"] = c5.groupby("wq").apply(agg)
    out["h5_dir"] = c5.groupby("dir").apply(agg)
    out["h5_coin"] = c5.groupby("coin").apply(agg)
    out["h5_year"] = c5.groupby("year").apply(agg)
    out["h5_window"] = c5.groupby("w").apply(agg)
    sl = {}
    for h in (1, 3, 5, 10):
        g = c[c.h == h]
        for v in ("ratio", "body", "rng"):
            r = stats.linregress(g[v], g["unu"])
            sl[f"h{h}_{v}"] = (r.slope, r.slope / r.stderr, len(g))
    out["slopes(slope,t,n)"] = pd.DataFrame(sl, index=["slope", "t", "n"]).T
    # past returns as situation: 5-day and 20-day return within window, graded
    return out
