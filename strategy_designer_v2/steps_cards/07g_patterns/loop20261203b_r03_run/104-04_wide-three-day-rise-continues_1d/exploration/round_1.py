def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            b["r1"] = c.pct_change()
            b["r3"] = c / c.shift(3) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            rng = (h - l) / c
            b["rng1"] = rng
            avg20 = (h - l).rolling(20).mean()
            b["mult3"] = (h.rolling(3).max() - l.rolling(3).min()) / avg20
            b["mult1"] = (h - l) / avg20
            b["clpos3"] = (c - l.rolling(3).min()) / (h.rolling(3).max() - l.rolling(3).min())
            b["vol20"] = b["r1"].rolling(20).std()
            b["dist_hi20"] = c / h.rolling(20).max() - 1
            b["fwd5"] = c.shift(-5) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    # coin drift over all windows, grid 5
    g = d[d["pos"] % 5 == 0].dropna(subset=["fwd5"])
    drift = g.groupby("coin")["fwd5"].mean()
    d["ex5"] = d["fwd5"] - d["coin"].map(drift)
    gr = d[(d["pos"] % 5 == 0) & d["inreg"]].dropna(subset=["ex5"])
    out = {}
    out["n_grid_inreg"] = len(gr)
    out["drift5"] = drift
    def qtab(col, df=gr, q=4):
        x = df.dropna(subset=[col])
        cut = pd.qcut(x[col], q, duplicates="drop")
        t = x.groupby(cut, observed=True)["ex5"].agg(["mean", "count", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        return t
    for col in ["r3", "r10", "r20", "mult3", "mult1", "clpos3", "vol20", "dist_hi20", "rng1", "r1"]:
        out["q_" + col] = qtab(col)
    up = gr[gr["r3"] > 0]; dn = gr[gr["r3"] <= 0]
    out["up3_mult3"] = qtab("mult3", up)
    out["dn3_mult3"] = qtab("mult3", dn)
    out["wd"] = gr.groupby("wd")["ex5"].agg(["mean", "count"])
    out["by_coin"] = gr.groupby("coin")["ex5"].agg(["mean", "count"])
    # correlations
    cr = {}
    for col in ["r3", "r10", "r20", "mult3", "mult1", "clpos3", "vol20", "dist_hi20", "r1"]:
        x = gr.dropna(subset=[col])
        r, p = stats.spearmanr(x[col], x["ex5"])
        cr[col] = (round(r, 3), round(p, 4), len(x))
    out["spearman"] = pd.DataFrame(cr, index=["rho", "p", "n"]).T
    return out
