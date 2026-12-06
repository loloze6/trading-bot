def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r1 = c.pct_change()
            hh = b["high"].rolling(20, min_periods=20).max()
            ll = b["low"].rolling(20, min_periods=20).min()
            sd = r1.rolling(20, min_periods=15).std()
            depth = (c - hh) / hh / sd
            raw = (c - hh) / hh
            pos_rng = (c - ll) / (hh - ll)
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            fc = b["forecast"]
            for h in (1, 2):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(len(b)) % h == 0)
                df = pd.DataFrame({"coin": coin, "h": h, "depth": depth, "raw": raw, "pos": pos_rng,
                                   "r5": r5, "r20": r20, "upz": r1 / sd, "fc": fc,
                                   "up": r1 > 0, "fwd": fwd,
                                   "tr": b["regime_trend"], "ag": b["regime_agitation"],
                                   "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
                rows.append(df[grid])
            rs.append(r1.dropna())
        allret[coin] = pd.concat(rs).mean()
    d = pd.concat(rows, ignore_index=True).dropna(subset=["depth", "fwd"])
    d["ex"] = d["fwd"] - d["coin"].map(allret) * d["h"]
    cc = d[(d.tr == "choppy") & (d.ag == "calm")].copy()
    def tclust(x):
        g = x.groupby("day")["ex"].sum(); n = len(g)
        return round(x["ex"].mean()*100, 3), (round(g.mean()/(g.std(ddof=1)/np.sqrt(n)), 2) if n > 2 else np.nan), n
    out = {}
    pl = []
    for h in (1, 2):
        for s in (True, False):
            m, t, n = tclust(cc[(cc.h == h) & (cc.up == s)])
            pl.append({"h": h, "up": s, "mean_ex_%": m, "t": t, "days": n})
    out["cc pooled up vs down"] = pd.DataFrame(pl)
    up = cc[(cc.h == 1) & cc.up].copy()
    res = []
    for var in ("depth", "raw", "pos", "r5", "r20", "upz", "fc"):
        z = up.dropna(subset=[var]).copy()
        if z[var].nunique() < 5: continue
        z["q"] = pd.qcut(z[var].rank(method="first"), 3, labels=["low", "mid", "high"])
        for q, zz in z.groupby("q", observed=True):
            m, t, n = tclust(zz)
            res.append({"var": var, "tercile": q, "mean_var": round(zz[var].mean(), 3), "mean_ex_%": m, "t": t, "days": n})
        res.append({"var": var, "tercile": "spearman", "mean_var": round(stats.spearmanr(z[var], z["ex"])[0], 3), "mean_ex_%": np.nan, "t": np.nan, "days": len(z)})
    out["cc h1 up days: terciles of candidate grades"] = pd.DataFrame(res)
    up2 = cc[(cc.h == 2) & cc.up].copy()
    res2 = []
    for var in ("pos", "r5", "r20"):
        z = up2.dropna(subset=[var]).copy()
        z["q"] = pd.qcut(z[var].rank(method="first"), 3, labels=["low", "mid", "high"])
        for q, zz in z.groupby("q", observed=True):
            m, t, n = tclust(zz); res2.append({"var": var, "tercile": q, "mean_ex_%": m, "t": t, "days": n})
    out["cc h2 up days terciles"] = pd.DataFrame(res2)
    return out
