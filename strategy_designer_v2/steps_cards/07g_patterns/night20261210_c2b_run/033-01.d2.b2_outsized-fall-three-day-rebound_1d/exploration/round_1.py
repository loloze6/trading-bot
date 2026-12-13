def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin drift on 3-bar and 1-bar grids, all windows
        g3, g1 = [], []
        for w, b in wins.items():
            c = b["close"].values
            g3 += list(c[3::3][:len(c[0::3])] / c[0::3][:len(c[3::3])] - 1)
            g1 += list(c[1:] / c[:-1] - 1)
        d3, d1 = np.mean(g3), np.mean(g1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c, h, l, o, v = b["close"], b["high"], b["low"], b["open"], b["volume"]
            r = c.pct_change()
            sd = r.rolling(30).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fall": (-r).clip(lower=0) / sd,
                "r1z": r / sd,
                "r5z": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                "r20z": (c / c.shift(20) - 1) / (sd * np.sqrt(20)),
                "clv": (c - l) / (h - l),
                "rng": (h - l) / c / sd,
                "dd20": c / h.rolling(20).max() - 1,
                "vol": v / v.rolling(30).mean(),
                "sdr": sd / r.rolling(90).std(),
                "f1": c.shift(-1) / c - 1 - d1,
                "f3": c.shift(-3) / c - 1 - d3,
                "alloc": b["postRebalance_current_allocation"],
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    F = A[A["fa"]].copy()
    G = F[F["pos"] % 3 == 0].dropna(subset=["f3"])
    out = {"n_fa_bars": len(F), "n_grid": len(G)}
    def tab(df, col, y, q=5):
        d = df.dropna(subset=[col, y])
        try:
            d = d.assign(qb=pd.qcut(d[col], q, duplicates="drop"))
        except Exception:
            return "na"
        t = d.groupby("qb", observed=True)[y].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["xmean"] = d.groupby("qb", observed=True)[col].mean()
        return t.round(4)
    def slope(df, col, y):
        d = df.dropna(subset=[col, y])
        s = stats.linregress(d[col], d[y])
        return f"n {len(d)} slope {s.slope:.5f} t {s.slope/s.stderr:.2f}"
    for col in ["r1z", "r5z", "r20z", "clv", "rng", "dd20", "vol", "sdr"]:
        out[f"3d by {col}"] = tab(G, col, "f3")
        out[f"slope3 {col}"] = slope(G, col, "f3")
        out[f"slope1 {col}"] = slope(F, col, "f1")
    out["3d by weekday"] = G.groupby("wd")["f3"].agg(["count", "mean"]).round(4)
    out["1d by weekday"] = F.groupby("wd")["f1"].agg(["count", "mean"]).round(4)
    out["3d by window"] = G.groupby("win")["f3"].agg(["count", "mean"]).round(4)
    out["3d by coin"] = G.groupby("coin")["f3"].agg(["count", "mean"]).round(4)
    D = G[G["r1z"] < 0]
    out["down days 3d by clv"] = tab(D, "clv", "f3", 3)
    out["down days 3d by r20z"] = tab(D, "r20z", "f3", 3)
    return out
