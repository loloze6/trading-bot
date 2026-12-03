def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rawc = "debug_info.components.pullback_volume_fade.last_history_value"
    out = {}
    def ols_cl(x, y, days):
        x = np.asarray(x, float); y = np.asarray(y, float); days = np.asarray(days)
        m = np.isfinite(x) & np.isfinite(y)
        x, y, days = x[m], y[m], days[m]
        n = len(x)
        if n < 6 or np.std(x) == 0: return (np.nan, np.nan, n, len(set(days)))
        X = np.column_stack([np.ones(n), x])
        XtXi = np.linalg.inv(X.T @ X)
        b = XtXi @ X.T @ y
        e = y - X @ b
        meat = np.zeros((2, 2))
        for dd in np.unique(days):
            k = days == dd
            s = X[k].T @ e[k]
            meat += np.outer(s, s)
        G = len(np.unique(days))
        V = XtXi @ meat @ XtXi * (G / max(G - 1, 1)) * ((n - 1) / max(n - 2, 1))
        return (b[1], b[1] / np.sqrt(V[1, 1]), n, G)
    res_h = []
    keep = {}
    for h in [5, 7, 8, 10, 12]:
        cases = []
        for coin, ws in bars.items():
            grid = []; tmp = []
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                for i in range(0, len(b) - h, h):
                    r = c[i + h] / c[i] - 1
                    grid.append(r)
                    ts = pd.Timestamp(b.loc[i, "timestamp"])
                    tmp.append(dict(coin=coin, w=w, year=ts.year, day=ts.floor("D"),
                                    rc=(b.loc[i, "regime_trend"] == "rising") and (b.loc[i, "regime_agitation"] == "calm"),
                                    f=b.loc[i, "forecast"], raw=b[rawc].iloc[i] if rawc in b else np.nan, ret=r))
            mu = np.mean(grid)
            for d in tmp:
                d["ex"] = d["ret"] - mu; cases.append(d)
        df = pd.DataFrame(cases)
        rc = df[df.rc]
        pos = rc[rc.f > 0]
        nz = rc[rc.raw.notna() & (rc.raw != 0)]
        s, t, n, G = ols_cl(pos.f, pos.ex, pos.day)
        s2, t2, n2, G2 = ols_cl(nz.raw, nz.ex, nz.day)
        res_h.append(dict(h=h, n_pos=n, days_pos=G, slope_f=s, tcl_f=t, wmean_ex=(pos.f * pos.ex).sum() / pos.f.sum(),
                          mean_ret_pos=pos.ret.mean(), n_raw=n2, slope_raw=s2, tcl_raw=t2))
        keep[h] = nz.copy()
    out["horizon_clustered"] = pd.DataFrame(res_h)
    nz = keep[10]
    g = []
    for coin, d in nz.groupby("coin"):
        s, t, n, G = ols_cl(d.raw, d.ex, d.day)
        g.append(dict(coin=coin, n=n, slope=s, t=t, ex_pos_raw=d[d.raw > 0].ex.mean(), ex_neg_raw=d[d.raw <= 0].ex.mean()))
    out["h10_raw_by_coin"] = pd.DataFrame(g)
    g = []
    for y, d in nz.groupby("year"):
        s, t, n, G = ols_cl(d.raw, d.ex, d.day)
        g.append(dict(year=y, n=n, slope=s, t=t, ex_pos_raw=d[d.raw > 0].ex.mean(), ex_neg_raw=d[d.raw <= 0].ex.mean()))
    out["h10_raw_by_year"] = pd.DataFrame(g)
    d = nz.copy()
    d["half"] = np.where(d.raw > d.raw.median(), "lighter", "heavier")
    out["h10_light_vs_heavy"] = d.groupby("half").agg(n=("ex", "size"), ex=("ex", "mean"), ret=("ret", "mean"), sd=("ex", "std"))
    a = d[d.half == "lighter"].ex; b2 = d[d.half == "heavier"].ex
    out["h10_light_minus_heavy_welch_t"] = float(stats.ttest_ind(a, b2, equal_var=False).statistic)
    out["h10_rank_corr"] = float(stats.spearmanr(nz.raw, nz.ex).correlation)
    return out
