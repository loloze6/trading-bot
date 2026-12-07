def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            up = (r > 0).astype(float).where(r.notna())
            feat = pd.DataFrame({
                "coin": coin, "win": w,
                "trend": df["regime_trend"], "agit": df["regime_agitation"],
                "fc": df["forecast"].astype(float),
                "up20": up.rolling(20).mean(),
                "ret20": c / c.shift(20) - 1,
                "vol20": r.rolling(20).std(),
                "vol365": r.shift(20).rolling(365, min_periods=200).std(),
                "raw": pd.to_numeric(df.get("debug_info.components.quiet_swing.last_history_value"), errors="coerce"),
                "alloc": df["postRebalance_current_allocation"].astype(float),
            })
            feat["avgup20"] = r.where(r > 0).rolling(20, min_periods=1).mean()
            feat["maxup20"] = r.rolling(20).max()
            feat["year"] = pd.to_datetime(df["timestamp"]).dt.year
            for h in (5, 10, 20):
                feat[f"f{h}"] = c.shift(-h) / c - 1
            feat["pos"] = np.arange(len(df))
            rows.append(feat)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    for h in (5, 10, 20):
        g = A[A["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        A[f"d{h}"] = A[f"f{h}"] - A["coin"].map(mu)
    R = A[(A.trend == "rising") & (A.agit == "calm")].copy()
    def tslope(s, x, y):
        s = s.dropna(subset=[x, y])
        if len(s) < 8: return (np.nan, len(s))
        sl = stats.linregress(s[x], s[y]); return (round(sl.slope / sl.stderr, 2), len(s))
    # grid offset robustness, 10-day
    off = {}
    for o in range(10):
        G = R[(R["pos"] % 10) == o]
        off[o] = {v: tslope(G, v, "d10")[0] for v in ["vol20", "raw", "fc", "up20", "ret20", "avgup20", "maxup20"]}
        off[o]["n"] = G["d10"].notna().sum()
    out["10d slope t by grid offset"] = pd.DataFrame(off).T
    # per coin, all offsets pooled (overlapping, descriptive): corr
    out["per coin corr d10 (all regime bars)"] = R.groupby("coin").apply(lambda x: pd.Series({
        "n": x.d10.notna().sum(), "corr_vol20": x.d10.corr(x.vol20), "corr_raw": x.d10.corr(x.raw),
        "corr_up20": x.d10.corr(x.up20), "corr_avgup": x.d10.corr(x.avgup20), "mean_d10": x.d10.mean()})).round(3)
    # brief's own claim: up20 vs avgup20 at same ret20: residual regression on grid offset 0
    G = R[R.pos % 10 == 0].dropna(subset=["d10", "up20", "ret20", "avgup20", "vol20"])
    X = np.column_stack([np.ones(len(G)), G.up20, G.ret20, G.avgup20])
    b, *_ = np.linalg.lstsq(X, G.d10.values, rcond=None)
    e = G.d10.values - X @ b
    cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(G) - 4)
    out["d10 ~ up20+ret20+avgup20 t (n=%d)" % len(G)] = pd.Series(b / np.sqrt(np.diag(cov)), index=["c","up20","ret20","avgup20"]).round(2)
    # vol20 halves: mean d10, f10, t, by year halves
    G = R[R.pos % 10 == 0].dropna(subset=["d10", "vol20"]).copy()
    G["vq"] = pd.qcut(G.vol20.rank(method="first"), 3, labels=["low", "mid", "high"])
    out["vol20 terciles: d10 mean, t, n, f10 mean"] = G.groupby("vq").apply(lambda x: pd.Series({
        "d10": x.d10.mean(), "t": x.d10.mean() / (x.d10.std() / np.sqrt(len(x))), "n": len(x), "f10": x.f10.mean()})).round(3)
    G["rq"] = pd.qcut(G.raw.rank(method="first"), 3, labels=["low", "mid", "high"]) if G.raw.notna().all() else np.nan
    Gr = G.dropna(subset=["raw"]).copy()
    Gr["rq"] = pd.qcut(Gr.raw.rank(method="first"), 3, labels=["low", "mid", "high"])
    out["raw ratio terciles: d10 mean, t, n"] = Gr.groupby("rq").apply(lambda x: pd.Series({
        "d10": x.d10.mean(), "t": x.d10.mean() / (x.d10.std() / np.sqrt(len(x))), "n": len(x)})).round(3)
    # vol20 split by year
    out["by year: corr d10 with vol20, n"] = G.groupby("year").apply(lambda x: pd.Series({"corr": x.d10.corr(x.vol20), "n": len(x)})).round(3)
    # book: in-regime days, gain split by vol20 tercile of the day
    D = R.dropna(subset=["f5"]).copy()
    D["next1"] = np.nan
    return out
