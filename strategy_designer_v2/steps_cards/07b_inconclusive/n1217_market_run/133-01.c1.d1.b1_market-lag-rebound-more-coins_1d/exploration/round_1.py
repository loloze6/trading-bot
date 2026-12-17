def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            m = b["market_return"].astype(float)
            gap = np.log1p(r) - np.log1p(m)
            scale = gap.abs().shift(1).rolling(60, min_periods=20).mean()
            z = gap / scale
            df = pd.DataFrame({"coin": coin, "win": w, "z": z, "gap": gap, "mret": m,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float)})
            for h in [1, 2, 3, 5]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["pos"] = np.arange(len(df))
            df["tsday"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            df["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for h in [1, 2, 3, 5]:
        A[f"d{h}"] = A.groupby("coin")[f"f{h}"].transform("mean")
        A[f"x{h}"] = A[f"f{h}"] - A[f"d{h}"]
    R = A[A.trend == "rising"].dropna(subset=["z"])
    lag = R[R.z < 0].copy()
    lag["lagz"] = -lag["z"]
    def tday(s, val):
        g = s.groupby("tsday")[val].sum()
        n = s.groupby("tsday")[val].count().sum()
        mean = s[val].mean()
        dev = (s[val] - mean).groupby(s["tsday"]).sum()
        se = np.sqrt((dev**2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s.tsday.nunique(), "mean": mean, "t": mean / se if se > 0 else np.nan})
    out = {}
    # horizons, non-overlapping grid
    hz = {}
    for h in [1, 2, 3, 5]:
        s = lag[lag.pos % h == 0].dropna(subset=[f"x{h}"])
        hz[h] = tday(s, f"x{h}")
    out["lag_by_horizon_excess"] = pd.DataFrame(hz).T
    # buckets of lag
    l1 = lag.dropna(subset=["x1"]).copy()
    l1["bucket"] = pd.cut(l1.lagz, [0, 0.5, 1, 1.5, 2, 3, 100])
    out["lag_bucket_1d"] = l1.groupby("bucket", observed=True).apply(lambda s: tday(s, "x1"))
    out["lag_by_agit"] = l1.groupby("agit").apply(lambda s: tday(s, "x1"))
    out["lag_by_coin"] = l1.groupby("coin").apply(lambda s: tday(s, "x1"))
    out["lag_by_year"] = l1.groupby("year").apply(lambda s: tday(s, "x1"))
    # market direction on the day
    l1["mkt_up"] = np.where(l1.mret > 0, "mkt_up", "mkt_down")
    out["lag_by_mktday"] = l1.groupby("mkt_up").apply(lambda s: tday(s, "x1"))
    # leads (coin beat market) in rising, for symmetry
    lead = R[R.z > 0].dropna(subset=["x1"])
    out["lead_rising_1d"] = tday(lead, "x1")
    # all regimes lag
    allr = A.dropna(subset=["z", "x1"])
    allr = allr[allr.z < 0]
    out["lag_by_trend_all"] = allr.groupby("trend").apply(lambda s: tday(s, "x1"))
    # regression of next-day excess on gap and market part, rising
    rr = R.dropna(subset=["x1"])
    X = np.column_stack([np.ones(len(rr)), rr.gap, np.log1p(rr.mret)])
    beta, *_ = np.linalg.lstsq(X, rr.x1.values, rcond=None)
    out["reg_rising_const_gap_mkt"] = pd.Series(beta, index=["const", "gap", "mkt"])
    return out
