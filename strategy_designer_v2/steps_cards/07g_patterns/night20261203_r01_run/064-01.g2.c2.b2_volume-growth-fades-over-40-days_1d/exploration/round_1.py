def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for h in (5, 10, 20, 40):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["r1"] = c.pct_change()
            b["r5p"] = c / c.shift(5) - 1
            b["r20p"] = c / c.shift(20) - 1
            b["vg"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            b["vol20"] = b["r1"].rolling(20).std()
            hi = b["high"].astype(float).rolling(20).max()
            b["dist_hi"] = c / hi - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out["bars total / in rising agitated"] = f"{len(B)} / {int(B['ra'].sum())}"
    # coin drift per horizon, non-overlapping, all windows
    drift = {}
    for h in (5, 10, 20, 40):
        g = B[B["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    R = B[B["ra"]].copy()
    def tab(var, h, q=4):
        g = R[(R["pos"] % h == 0)].dropna(subset=[var, f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        g["q"] = pd.qcut(g[var], q, labels=False, duplicates="drop")
        t = g.groupby("q")["ex"].agg(["count", "mean"])
        t["t"] = g.groupby("q")["ex"].apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan)
        sl = stats.linregress(g[var], g["ex"])
        t["slope_t_all"] = sl.slope / sl.stderr
        return t
    for var in ("vg", "r5p", "r20p", "vol20", "dist_hi"):
        for h in (5, 20):
            out[f"{var} quartiles -> excess fwd {h}d (RA)"] = tab(var, h)
    # weekday, 1d excess
    g = R.dropna(subset=["r1"]).copy()
    g["n1"] = g.groupby(["coin", "win"])["r1"].shift(-1)
    g = g.dropna(subset=["n1"])
    wd = g.groupby("wd")["n1"].agg(["count", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["RA next-day return by weekday"] = wd
    # book on RA days by window and by coin
    D = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D, ignore_index=True)
    lastbar = B.assign(day=pd.to_datetime(B["timestamp"]).dt.floor("D"))
    lb = lastbar.groupby(["coin", "win", "day"])["ra"].last().reset_index()
    D["day"] = pd.to_datetime(D["day"]).dt.floor("D")
    D = D.merge(lb, on=["coin", "win", "day"], how="left")
    D["ra_prev"] = D.groupby(["coin", "win"])["ra"].shift(1)
    Dr = D[D["ra_prev"] == True]
    out["book on RA days by coin"] = Dr.groupby("coin")[["book_return", "coin_return"]].agg(["count", "mean"])
    out["book on RA days by window"] = Dr.groupby("win")[["book_return", "coin_return"]].mean()
    # short-only view: return of short positions
    P = R.copy()
    P["alloc"] = P["postRebalance_current_allocation"].astype(float)
    P["n1"] = P.groupby(["coin", "win"])["r1"].shift(-1)
    P = P.dropna(subset=["n1"])
    P["gain"] = P["alloc"] * P["n1"]
    out["position gain by side (bps/bar)"] = P.assign(side=np.sign(P["alloc"])).groupby("side")["gain"].agg(["count", "mean"]) * [1, 1e4]
    return out
