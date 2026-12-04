def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # coin's normal drift: non-overlapping 5-bar returns across all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift = np.mean(allr) if allr else np.nan
        usual = np.std(allr, ddof=1) if len(allr) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]; lo = b["low"]; hi = b["high"]; o = b["open"]
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "fwd": c.shift(-H) / c - 1,
                "r1": c / c.shift(1) - 1,
                "r5": c / c.shift(5) - 1,
                "r20": c / c.shift(20) - 1,
                "dlow30": c / lo.shift(1).rolling(30).min() - 1,
                "dhigh30": c / hi.shift(1).rolling(30).max() - 1,
                "vrat": v / v.shift(1).rolling(20).mean(),
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "rng": (hi - lo) / c.shift(1),
                "rngrat": ((hi - lo) / c.shift(1)) / ((hi - lo) / c.shift(1)).shift(1).rolling(20).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                "alloc": b["postRebalance_current_allocation"],
            })
            f["ex"] = f["fwd"] - drift
            f["str"] = f["ex"] / usual
            rows.append(f)
    d = pd.concat(rows)
    d = d[d["pos"] % H == 0]
    ca = d[d["ca"]].dropna(subset=["ex"])
    out = {}
    out["n_grid_ca"] = len(ca)
    out["ca_mean_ex"] = ca["ex"].mean()
    out["ca_by_coin"] = ca.groupby("coin")["ex"].agg(["count", "mean"])
    def q(col, k=5):
        x = ca.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col], k, labels=False, duplicates="drop")
        g = x.groupby("q").agg(n=("ex", "size"), lo=(col, "min"), hi=(col, "max"),
                               mean_ex=("ex", "mean"), sd=("ex", "std"))
        g["t"] = g["mean_ex"] / (g["sd"] / np.sqrt(g["n"]))
        rho = stats.spearmanr(x[col], x["ex"])
        g.loc["rho"] = [len(x), rho.correlation, rho.pvalue, np.nan, np.nan, np.nan]
        return g
    for col in ["r1", "r5", "r20", "dlow30", "dhigh30", "vrat", "clv", "rng", "rngrat"]:
        out["q_" + col] = q(col)
    g = ca.groupby("wd")["ex"].agg(["count", "mean", "std"])
    g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
    out["weekday"] = g
    g = ca.groupby("win")["ex"].agg(["count", "mean"])
    out["by_window"] = g
    return out
