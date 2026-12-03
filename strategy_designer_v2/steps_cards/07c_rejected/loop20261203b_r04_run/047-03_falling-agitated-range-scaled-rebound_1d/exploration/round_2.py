def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    h = 3
    drift = {}
    for coin, wins in bars.items():
        rs = []
        for w, df in wins.items():
            c = df["close"].values
            idx = np.arange(0, len(c) - h, h)
            rs.extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            rng = (df["high"] - df["low"]).rolling(30, min_periods=30).mean().values
            mv = np.r_[np.nan, np.diff(c)] / rng
            ts = pd.to_datetime(df["timestamp"])
            inreg = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            fc = df["forecast"].values
            wn = int(str(w).lstrip("w"))
            for off in (0, 1, 2):
                for i in range(off, len(c) - h, h):
                    rows.append(dict(coin=coin, w=wn, off=off, day=str(ts.iloc[i].date()), year=ts.iloc[i].year,
                                     reg=inreg[i], mv=mv[i], fc=fc[i],
                                     fwd=c[i + h] / c[i] - 1 - drift[coin]))
    d = pd.DataFrame(rows).dropna(subset=["mv"])

    def cslope(g, x):
        # day-clustered slope t
        X = np.c_[np.ones(len(g)), g[x].values]
        y = g["fwd"].values
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in g.reset_index(drop=True).groupby("day").groups.items():
            s = (X[idx] * e[idx, None]).sum(0)
            S += np.outer(s, s)
        G = g["day"].nunique()
        V = XtXi @ S @ XtXi * G / max(G - 1, 1)
        return pd.Series(dict(n=len(g), days=G, slope=b[1], t=b[1] / np.sqrt(V[1, 1]),
                              mean_pct=100 * y.mean()))

    out = {}
    dn = d[d.mv < 0].copy()
    dn["size"] = -dn["mv"]
    r = dn[dn.reg]
    out["inreg_down_slope_by_offset"] = r.groupby("off").apply(lambda g: cslope(g, "size")).round(4)
    out["outreg_down_slope_by_offset"] = dn[~dn.reg].groupby("off").apply(lambda g: cslope(g, "size")).round(4)
    r0 = r[r.off == 0]
    out["inreg_down_slope_on_forecast_off0"] = cslope(r0[r0.fc > 0], "fc").round(4)
    out["inreg_down_slope_by_coin_off0"] = r0.groupby("coin").apply(lambda g: cslope(g, "size") if len(g) > 3 else None).round(4)
    out["inreg_down_slope_early_late_off0"] = r0.assign(half=np.where(r0.w <= 14, "w<=14", "w>14")).groupby("half").apply(lambda g: cslope(g, "size")).round(4)
    r["q"] = pd.qcut(r["size"], 4, labels=["q1", "q2", "q3", "q4"])
    out["inreg_down_quartiles_all_offsets"] = r.groupby("q", observed=True).agg(n=("fwd", "size"), mean_pct=("fwd", lambda x: 100 * x.mean()), size_mean=("size", "mean")).round(3)
    return out
