def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd5"] = c.shift(-5) / c - 1
            b["fwd20"] = c.shift(-20) / c - 1
            for L in (10, 20, 40):
                hi = c.rolling(L, min_periods=L).max(); lo = c.rolling(L, min_periods=L).min()
                b[f"rp{L}"] = (c - lo) / (hi - lo)
            hi = c.rolling(20, min_periods=20).max()
            b["slip"] = (c - hi) / hi / sd
            b["ret20"] = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["alloc"] = b["postRebalance_current_allocation"].astype(float)
            b["gain"] = b["alloc"] * (c.shift(-1) / c - 1)
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g0 = df[(df["pos"] % H == 0) & df["fwd"].notna()]
    m = g0.groupby("coin")["fwd"].mean()
    df["fwdx"] = df["fwd"] - df["coin"].map(m)
    out = {}
    # robustness over grid offsets
    res = []
    for off in range(H):
        d = df[df["rc"] & (df["pos"] % H == off)][["rp20", "slip", "ret20", "fwdx"]].dropna()
        res.append([off, len(d), stats.pearsonr(d["rp20"], d["fwdx"])[0], stats.pearsonr(d["slip"], d["fwdx"])[0], stats.pearsonr(d["ret20"], d["fwdx"])[0]])
    out["corr_by_offset"] = pd.DataFrame(res, columns=["off", "n", "rp20", "slip", "ret20"])
    rc = df[df["rc"] & (df["pos"] % H == 0)].dropna(subset=["rp20", "fwd", "slip"])
    q = pd.qcut(rc["rp20"].rank(method="first"), 4, labels=False)
    out["rp20_quart_raw"] = rc.groupby(q).agg(n=("fwd", "size"), fwd=("fwd", "mean"), fwdx=("fwdx", "mean"), slip=("slip", "mean"))
    # lookbacks and horizons, day-clustered t on low tercile fwdx
    res = []
    for L in (10, 20, 40):
        for hcol in ("fwd5", "fwd", "fwd20"):
            hh = {"fwd5": 5, "fwd": 10, "fwd20": 20}[hcol]
            d = df[df["rc"] & (df["pos"] % hh == 0)][[f"rp{L}", hcol, "coin"]].dropna()
            mm = df[(df["pos"] % hh == 0)].groupby("coin")[hcol].mean()
            y = d[hcol] - d["coin"].map(mm)
            r, p = stats.pearsonr(d[f"rp{L}"], y)
            res.append([L, hh, len(d), r, r * np.sqrt(len(d) - 2) / np.sqrt(1 - r * r)])
    out["rp_lookback_horizon"] = pd.DataFrame(res, columns=["L", "h", "n", "corr", "t"])
    # partial: rp20 controlling slip
    X = np.column_stack([np.ones(len(rc)), rc["rp20"], rc["slip"]])
    beta, *_ = np.linalg.lstsq(X, rc["fwdx"].values, rcond=None)
    resid = rc["fwdx"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=3)
    out["multi_rp20_slip_t"] = pd.Series({"b_rp20": beta[1], "t_rp20": beta[1] / np.sqrt(cov[1, 1]), "b_slip": beta[2], "t_slip": beta[2] / np.sqrt(cov[2, 2])})
    rc2 = rc.copy(); rc2["low"] = rc2["rp20"] < rc2["rp20"].median()
    out["low_half_by_coin"] = rc2.groupby(["coin", "low"])["fwdx"].agg(["mean", "count"]).unstack()
    out["low_half_by_year"] = rc2.groupby(["yr", "low"])["fwdx"].agg(["mean", "count"]).unstack()
    # book: gain by slip tercile in rc
    bk = df[df["rc"]].dropna(subset=["gain", "slip"])
    qb = pd.qcut(bk["slip"].rank(method="first"), 3, labels=False)
    out["book_gain_by_slip_tercile"] = bk.groupby(qb).agg(gain=("gain", "mean"), alloc=("alloc", "mean"), n=("gain", "size"))
    return out
