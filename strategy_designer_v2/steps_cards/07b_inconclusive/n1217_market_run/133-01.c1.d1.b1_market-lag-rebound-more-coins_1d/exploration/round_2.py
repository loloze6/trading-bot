def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            m = b["market_return"].astype(float)
            gap = np.log1p(r) - np.log1p(m)
            scale = gap.abs().shift(1).rolling(60, min_periods=20).mean()
            mscale = np.log1p(m).abs().shift(1).rolling(60, min_periods=20).mean()
            df = pd.DataFrame({"coin": coin, "win": w, "z": gap / scale, "gap": gap,
                               "lm": np.log1p(m), "mz": np.log1p(m) / mscale,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in [1, 2, 3]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["pos"] = np.arange(len(df))
            ts = pd.to_datetime(b["timestamp"])
            df["tsday"] = ts.dt.floor("D")
            df["year"] = ts.dt.year
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for h in [1, 2, 3]:
        A[f"x{h}"] = A[f"f{h}"] - A.groupby("coin")[f"f{h}"].transform("mean")
    def tday(s, val="x1"):
        s = s.dropna(subset=[val])
        if len(s) < 3:
            return pd.Series({"n": len(s), "days": np.nan, "mean": np.nan, "t": np.nan})
        mean = s[val].mean()
        dev = (s[val] - mean).groupby(s["tsday"]).sum()
        se = np.sqrt((dev**2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s.tsday.nunique(), "mean": mean, "t": mean / se if se > 0 else np.nan})
    out = {}
    A = A.dropna(subset=["z"])
    A["lagz"] = -A["z"]
    A["md"] = np.where(A.lm < 0, "mkt_down", "mkt_up")
    R = A[A.trend == "rising"]
    lag = R[R.z < 0].copy()
    out["rising_lag_mktday_by_bucket"] = lag.groupby(["md", pd.cut(lag.lagz, [0, 0.75, 1.5, 100])], observed=True).apply(tday)
    out["rising_lag_mktday_by_year"] = lag.groupby(["md", "year"]).apply(tday)
    ld = lag[lag.md == "mkt_down"]
    out["rising_lag_mktdown_by_coin"] = ld.groupby("coin").apply(tday)
    out["rising_lag_mktdown_by_agit"] = ld.groupby("agit").apply(tday)
    out["rising_lag_mktdown_by_mkt_size"] = ld.groupby(pd.cut(-ld.mz, [0, 0.5, 1, 2, 100]), observed=True).apply(tday)
    hz = {}
    for h in [1, 2, 3]:
        hz[h] = tday(ld[ld.pos % h == 0], f"x{h}")
    out["rising_lag_mktdown_horizons"] = pd.DataFrame(hz).T
    out["lag_mktdown_by_trend"] = A[(A.z < 0) & (A.md == "mkt_down")].groupby("trend").apply(tday)
    # regression on market-down rising days: gap vs shared part
    rd = R[R.md == "mkt_down"].dropna(subset=["x1"])
    X = np.column_stack([np.ones(len(rd)), rd.gap, rd.lm])
    beta, *_ = np.linalg.lstsq(X, rd.x1.values, rcond=None)
    out["reg_rising_mktdown"] = pd.Series(beta, index=["const", "gap", "mkt"])
    ru = R[R.md == "mkt_up"].dropna(subset=["x1"])
    X = np.column_stack([np.ones(len(ru)), ru.gap, ru.lm])
    beta, *_ = np.linalg.lstsq(X, ru.x1.values, rcond=None)
    out["reg_rising_mktup"] = pd.Series(beta, index=["const", "gap", "mkt"])
    return out
