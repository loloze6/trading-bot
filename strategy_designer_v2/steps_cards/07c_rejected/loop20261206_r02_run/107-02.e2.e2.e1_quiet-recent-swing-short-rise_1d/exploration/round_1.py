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
                "up10": up.rolling(10).mean(),
                "ret20": c / c.shift(20) - 1,
                "vol20": r.rolling(20).std(),
                "vol60": r.rolling(60).std(),
                "raw": pd.to_numeric(df.get("debug_info.components.quiet_swing.last_history_value"), errors="coerce"),
            })
            feat["avgup20"] = r.where(r > 0).rolling(20, min_periods=1).mean()
            feat["year"] = pd.to_datetime(df["timestamp"]).dt.year
            for h in (3, 5, 10, 20):
                feat[f"f{h}"] = c.shift(-h) / c - 1
            feat["pos"] = np.arange(len(df))
            rows.append(feat)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    for h in (3, 5, 10, 20):
        g = A[A["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        A[f"d{h}"] = A[f"f{h}"] - A["coin"].map(mu)
    R = A[(A.trend == "rising") & (A.agit == "calm")]
    out["n regime bars"] = len(R)
    # quintiles on the 10-day grid
    G = R[R["pos"] % 10 == 0].dropna(subset=["f10"])
    res = {}
    for var in ["up20", "up10", "ret20", "raw", "vol20", "fc"]:
        s = G.dropna(subset=[var])
        q = pd.qcut(s[var].rank(method="first"), 5, labels=False)
        t = s.groupby(q)["d10"].agg(["mean", "count"])
        res[var] = t["mean"].round(4).tolist() + [int(t["count"].sum())]
        sl = stats.linregress(s[var], s["d10"])
        res[var].append(round(sl.slope / sl.stderr, 2))
    out["d10 by quintile Q1..Q5, n, slope t"] = pd.DataFrame(res, index=["Q1","Q2","Q3","Q4","Q5","n","t"]).T
    # horizons, t of slope for each feature
    ht = {}
    for h in (3, 5, 10, 20):
        Gh = R[R["pos"] % h == 0].dropna(subset=[f"f{h}"])
        ht[h] = {}
        for var in ["up20", "ret20", "raw", "fc"]:
            s = Gh.dropna(subset=[var])
            sl = stats.linregress(s[var], s[f"d{h}"])
            ht[h][var] = round(sl.slope / sl.stderr, 2)
        ht[h]["n"] = len(Gh)
        ht[h]["mean d"] = round(Gh[f"d{h}"].mean(), 4)
        ht[h]["mean f"] = round(Gh[f"f{h}"].mean(), 4)
    out["slope t by horizon"] = pd.DataFrame(ht)
    # up20 controlling ret20 (multiple regression)
    s = G.dropna(subset=["up20", "ret20", "vol20"])
    X = np.column_stack([np.ones(len(s)), s.up20, s.ret20, s.vol20])
    b, *_ = np.linalg.lstsq(X, s.d10.values, rcond=None)
    e = s.d10.values - X @ b
    cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(s) - 4)
    out["d10 ~ up20+ret20+vol20 t"] = pd.Series(b / np.sqrt(np.diag(cov)), index=["c","up20","ret20","vol20"]).round(2)
    out["by coin: mean d10, n, corr up20"] = G.groupby("coin").apply(lambda x: pd.Series({"d10": x.d10.mean(), "n": len(x), "corr_up20": x.d10.corr(x.up20), "corr_raw": x.d10.corr(x.raw)})).round(3)
    out["by year: mean d10, n, corr up20, corr raw"] = G.groupby("year").apply(lambda x: pd.Series({"d10": x.d10.mean(), "n": len(x), "corr_up20": x.d10.corr(x.up20), "corr_raw": x.d10.corr(x.raw)})).round(3)
    return out
