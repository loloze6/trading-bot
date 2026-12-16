def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "ts": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for H in (3, 7, 14):
                f[f"fwd{H}"] = c.shift(-H) / c - 1
            for L in (10, 20, 40):
                f[f"dhi{L}"] = c / b["high"].rolling(L).max() - 1
            sd = c.pct_change().rolling(60).std()
            f["dhi20_sw"] = f["dhi20"] / (sd * np.sqrt(20))
            f["r1"] = c.pct_change()
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).astype(int)
            f["year"] = f["ts"].dt.year
            f["alloc"] = b["postRebalance_current_allocation"].astype(float)
            f["gain"] = f["alloc"] * (c.shift(-1) / c - 1)
            frames.append(f)
    A = pd.concat(frames, ignore_index=True)
    out = {}
    # drift per coin per horizon on grid offset 0
    drift = {}
    for H in (3, 7, 14):
        g = A[(A["pos"] % H == 0) & A[f"fwd{H}"].notna()]
        drift[H] = g.groupby("coin")[f"fwd{H}"].mean()
    def test(H, feat, offset=0):
        g = A[((A["pos"] - offset) % H == 0) & (A["pos"] >= offset) & A[f"fwd{H}"].notna() & (A["rc"] == 1)].copy()
        g["ex"] = g[f"fwd{H}"] - g["coin"].map(drift[H])
        d = g[[feat, "ex", "ts", "coin", "win", "year"]].dropna()
        lr = stats.linregress(d[feat], d["ex"])
        q = pd.qcut(d[feat].rank(method="first"), 3, labels=False)
        m = d.groupby(q)["ex"].mean() * 100
        return d, {"H": H, "feat": feat, "off": offset, "n": len(d), "t": round(lr.slope / lr.stderr, 2),
                   "sp": round(stats.spearmanr(d[feat], d["ex"]).correlation, 3),
                   "lowT%": round(m[0], 2), "midT%": round(m[1], 2), "highT%": round(m[2], 2)}
    rows = []
    for feat in ("dhi10", "dhi20", "dhi40", "dhi20_sw"):
        for H in (3, 7, 14):
            rows.append(test(H, feat)[1])
    out["lookback x horizon, offset 0"] = pd.DataFrame(rows)
    rows = [test(7, "dhi20", o)[1] for o in range(7)]
    out["dhi20 7d, each grid offset"] = pd.DataFrame(rows)
    d, _ = test(7, "dhi20")
    rows = []
    for key in ("coin", "year"):
        for k, s in d.groupby(key):
            if len(s) >= 8:
                rows.append({"by": key, "k": str(k), "n": len(s),
                             "sp": round(stats.spearmanr(s["dhi20"], s["ex"]).correlation, 2),
                             "ex_below_median_dhi%": round(s.loc[s["dhi20"] < d["dhi20"].median(), "ex"].mean() * 100, 2)})
    out["dhi20 7d by coin and year"] = pd.DataFrame(rows)
    # per-day clustered t: pool day sums of residual-like signed contributions
    d["z"] = (d["dhi20"] - d["dhi20"].mean())
    day = d.groupby("ts").apply(lambda s: (s["z"] * s["ex"]).sum())
    out["day-clustered t of cov(dhi20, ex)"] = f"{day.mean()/day.std(ddof=1)*np.sqrt(len(day)):.2f} over {len(day)} days"
    # book in RC: does it lose by depth from high
    R = A[(A["rc"] == 1) & A["gain"].notna()]
    q = pd.qcut(R["dhi20"].rank(method="first"), 3, labels=["deep", "mid", "near"])
    out["book bar gain bps by dhi20 tercile (RC)"] = R.groupby(q)["gain"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    return out
