def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    drift = {}
    rows = []
    for coin, ws in bars.items():
        allr = {h: [] for h in (5,10)}
        for w, df in ws.items():
            c = df["close"].values; n = len(c)
            for h in allr:
                for i in range(0, n-h, h):
                    allr[h].append(c[i+h]/c[i]-1)
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, df in ws.items():
            c = df["close"].values; n = len(c)
            f = df["forecast"].values
            ts = pd.to_datetime(df["timestamp"])
            for i in range(0, n, 5):
                if i < 59: continue
                lo = c[i-29:i+1].min()
                dist = (c[i]/lo-1)*100
                r30 = c[i]/c[i-29]-1
                r60 = c[i]/c[i-59]-1
                dr = np.diff(c[i-29:i+1])/c[i-29:i]
                rec = dict(coin=coin, w=w, wn=int(w[1:]), day=ts.iloc[i].normalize(),
                           dist=dist, r30=r30, r60=r60, fc=f[i], vol30=np.std(dr))
                for h in (5,10):
                    rec[f"x{h}"] = (c[i+h]/c[i]-1 - drift[coin][h]) if i+h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    def cl_slope(s, xcol, ycol):
        s = s.dropna(subset=[xcol, ycol])
        x = s[xcol].values; y = s[ycol].values
        X = np.column_stack([np.ones(len(x)), x])
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(s["day"].values).sum().values
        G = len(g)
        V = XtXi @ (g.T @ g) @ XtXi * G/(G-1)
        return pd.Series(dict(n=len(x), days=G, slope=b[1], t=b[1]/np.sqrt(V[1,1]),
                              mean_y=y.mean(), t_mean=y.mean()/(y.std(ddof=1)/np.sqrt(len(y)))))
    sit = d[(d.dist <= 5) & (d.r30 < 0)].copy()
    sit["fall"] = -sit.r30
    sit["fall_vol"] = -sit.r30 / (sit.vol30*np.sqrt(30))
    out = {}
    res = {}
    for xc in ("fall", "fall_vol", "fc"):
        for h in (5, 10):
            res[f"{xc}_x{h}"] = cl_slope(sit, xc, f"x{h}")
    out["clustered_slopes_downmonth_nearlow"] = pd.DataFrame(res).T
    sit["trend"] = pd.cut(sit.r60, [-10, -0.1, 0.1, 100], labels=["falling","choppy","rising"])
    res = {}
    for tr, g in sit.groupby("trend"):
        for h in (5,10):
            res[f"{tr}_x{h}"] = cl_slope(g, "fall", f"x{h}")
    out["by_trend_fall_slope"] = pd.DataFrame(res).T
    res = {}
    sit["half"] = np.where(sit.wn <= 14, "w<=14", "w>14")
    for hf, g in sit.groupby("half"):
        res[f"{hf}_x10"] = cl_slope(g, "fall", "x10")
        res[f"{hf}_x5"] = cl_slope(g, "fall", "x5")
    out["by_half_fall_slope"] = pd.DataFrame(res).T
    sit["fbin"] = pd.qcut(sit.fall, 4)
    out["fall_quartile_x10"] = sit.groupby("fbin")["x10"].agg(["count","mean"])
    out["fall_quartile_x5"] = sit.groupby("fbin")["x5"].agg(["count","mean"])
    # without near-low condition: all down months
    dm = d[d.r30 < 0].copy(); dm["fall"] = -dm.r30
    out["all_downmonth_fall_slope_x10"] = cl_slope(dm, "fall", "x10")
    out["corr_fc_fall"] = float(sit[["fc","fall"]].corr().iloc[0,1])
    return out
