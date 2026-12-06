def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rawc = "debug_info.components.pullback_volume_fade.last_history_value"
    out = {}
    def slope_t(x, y):
        x = np.asarray(x, float); y = np.asarray(y, float)
        m = np.isfinite(x) & np.isfinite(y)
        x, y = x[m], y[m]
        if len(x) < 5 or np.std(x) == 0: return (np.nan, np.nan, len(x))
        r = stats.linregress(x, y)
        return (r.slope, r.slope / r.stderr if r.stderr > 0 else np.nan, len(x))
    rows_h = []
    allcases = {}
    for h in [1, 2, 3, 5, 7, 10, 15]:
        cases = []
        for coin, ws in bars.items():
            grid_rets = []
            tmp = []
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                hh = b["high"].rolling(10, min_periods=10).max().values
                for i in range(0, len(b) - h, h):
                    ret = c[i + h] / c[i] - 1
                    grid_rets.append(ret)
                    rc = b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "calm"
                    tmp.append(dict(coin=coin, w=w, year=b.loc[i, "timestamp"].year if hasattr(b.loc[i, "timestamp"], "year") else pd.Timestamp(b.loc[i, "timestamp"]).year,
                                    rc=rc, f=b.loc[i, "forecast"], raw=b[rawc].iloc[i] if rawc in b else np.nan,
                                    depth=c[i] / hh[i] - 1 if np.isfinite(hh[i]) else np.nan, ret=ret))
            mu = np.mean(grid_rets)
            for d in tmp:
                d["ex"] = d["ret"] - mu
                cases.append(d)
        df = pd.DataFrame(cases)
        allcases[h] = df
        rcdf = df[df.rc]
        pos = rcdf[rcdf.f > 0]
        s, t, n = slope_t(pos.f, pos.ex)
        nz = rcdf[(rcdf.raw.notna()) & (rcdf.raw != 0)]
        s2, t2, n2 = slope_t(nz.raw, nz.ex)
        rows_h.append(dict(h=h, n_pos=n, slope_f=s, t_f=t, mean_ex_pos=pos.ex.mean(),
                           mean_ex_flat_rc=rcdf[rcdf.f <= 0].ex.mean(), n_flat=(rcdf.f <= 0).sum(),
                           n_rawnz=n2, slope_raw=s2, t_raw=t2))
    out["by_horizon"] = pd.DataFrame(rows_h)
    df = allcases[5]; rcdf = df[df.rc]; pos = rcdf[rcdf.f > 0].copy()
    g = []
    for coin, d in pos.groupby("coin"):
        s, t, n = slope_t(d.f, d.ex); g.append(dict(coin=coin, n=n, slope=s, t=t, mean_ex=d.ex.mean()))
    out["h5_by_coin"] = pd.DataFrame(g)
    g = []
    for y, d in pos.groupby("year"):
        s, t, n = slope_t(d.f, d.ex); g.append(dict(year=y, n=n, slope=s, t=t, mean_ex=d.ex.mean()))
    out["h5_by_year"] = pd.DataFrame(g)
    nz = rcdf[(rcdf.raw.notna()) & (rcdf.raw != 0)].copy()
    nz["q"] = pd.qcut(nz.raw, 5, labels=False, duplicates="drop")
    out["h5_raw_quintiles"] = nz.groupby("q").agg(n=("ex", "size"), raw_mean=("raw", "mean"), ex_mean=("ex", "mean"),
                                                  ex_sd=("ex", "std"), depth=("depth", "mean"))
    nz["dq"] = pd.qcut(nz.depth, 3, labels=False, duplicates="drop")
    g = []
    for q, d in nz.groupby("dq"):
        s, t, n = slope_t(d.raw, d.ex); g.append(dict(depth_tercile=q, depth_mean=d.depth.mean(), n=n, slope=s, t=t, mean_ex=d.ex.mean()))
    out["h5_by_depth_tercile"] = pd.DataFrame(g)
    # light vs heavy at same depth: regression ex ~ raw + depth
    d = nz.dropna(subset=["raw", "depth", "ex"])
    X = np.column_stack([np.ones(len(d)), d.raw, d.depth])
    beta, *_ = np.linalg.lstsq(X, d.ex.values, rcond=None)
    res = d.ex.values - X @ beta
    s2 = res @ res / (len(d) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["h5_ex_on_raw_and_depth"] = pd.DataFrame(dict(coef=beta, t=beta / se), index=["const", "raw", "depth"])
    df10 = allcases[10]; rc10 = df10[df10.rc]
    nz10 = rc10[(rc10.raw.notna()) & (rc10.raw != 0)].copy()
    nz10["q"] = pd.qcut(nz10.raw, 5, labels=False, duplicates="drop")
    out["h10_raw_quintiles"] = nz10.groupby("q").agg(n=("ex", "size"), raw_mean=("raw", "mean"), ex_mean=("ex", "mean"))
    return out
