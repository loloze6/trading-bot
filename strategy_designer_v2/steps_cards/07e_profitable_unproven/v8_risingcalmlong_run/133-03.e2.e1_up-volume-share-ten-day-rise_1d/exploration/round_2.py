def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for c, ws in bars.items():
        mu = pd.concat([b["close"].pct_change().dropna() for b in ws.values()]).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values; vol = b["volume"].values
            ret = np.r_[np.nan, cl[1:] / cl[:-1] - 1]
            up = np.r_[False, cl[1:] > cl[:-1]]
            s = pd.Series(cl)
            d = pd.DataFrame({"coin": c, "win": w, "i": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                              "fc": b["forecast"].values,
                              "rc": ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values})
            for h in [3, 5, 10, 20]:
                d[f"f{h}"] = (s.shift(-h) / s - 1).values
            for p in [10, 20]:
                tv = pd.Series(vol).rolling(p).sum()
                d[f"uvs{p}"] = (pd.Series(vol * up).rolling(p).sum() / tv).values
                # signed volume-weighted return: sum(ret*vol)/sum(vol) minus plain mean return
                rv = pd.Series(np.nan_to_num(ret) * vol).rolling(p).sum() / tv
                d[f"vwr{p}"] = (rv - pd.Series(ret).rolling(p).mean()).values
                d[f"past{p}"] = (s / s.shift(p) - 1).values
            d["mu"] = mu
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)

    def ct(x, y, day):
        X = np.c_[np.ones(len(x)), x]; b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(day.values).sum().values
        G = len(S); V = XtXi @ (S.T @ S) @ XtXi * G / (G - 1)
        return b[1] / np.sqrt(V[1, 1]), G

    res = []; qres = []
    for h in [3, 5, 10, 20]:
        G = D[(D.i % h == 0) & D.rc & D[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G.mu * h
        for var in ["fc", "uvs10", "uvs20", "vwr10", "vwr20", "past20"]:
            x = G[[var, "ex", "day"]].dropna()
            t, g = ct(x[var].values, x.ex.values, x.day)
            res.append({"h": h, "var": var, "n": len(x), "days": g, "t_day": t})
        x = G.dropna(subset=["uvs20"]).copy()
        x["q"] = pd.qcut(x.uvs20, 4, labels=False)
        for q, gq in x.groupby("q"):
            qres.append({"h": h, "q_uvs20": q, "n": len(gq), "lo": gq.uvs20.min(), "ex_mean": gq.ex.mean(),
                         "t": gq.ex.mean() / gq.ex.std() * np.sqrt(len(gq)), "share_up": (gq.ex > 0).mean()})
        if h == 5:
            x["top"] = x.q == 3
            out["h5 top uvs20 quartile vs rest, by coin"] = x.groupby(["coin", "top"]).ex.agg(["size", "mean"]).unstack()
            x["yr"] = pd.to_datetime(x.day).dt.year
            out["h5 top uvs20 quartile vs rest, by year"] = x.groupby(["yr", "top"]).ex.agg(["size", "mean"]).unstack()
            # partial uvs20 vs past20
            z = x[["uvs20", "past20", "ex"]].dropna()
            X = np.c_[np.ones(len(z)), z.uvs20, z.past20]; b = np.linalg.lstsq(X, z.ex, rcond=None)[0]; e = z.ex - X @ b
            cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(z) - 3)
            out["h5 multivar uvs20 + past20"] = pd.Series({"t_uvs20": b[1] / np.sqrt(cov[1, 1]), "t_past20": b[2] / np.sqrt(cov[2, 2]), "n": len(z), "corr_uvs_past": z.uvs20.corr(z.past20)})
    out["day-clustered slopes, rising calm grid"] = pd.DataFrame(res)
    out["uvs20 quartiles by horizon"] = pd.DataFrame(qres)
    return out
