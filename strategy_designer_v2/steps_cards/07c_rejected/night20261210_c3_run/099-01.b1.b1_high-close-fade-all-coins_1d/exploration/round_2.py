def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 4]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float); h = df["high"].values.astype(float)
            l = df["low"].values.astype(float); o = df["open"].values.astype(float)
            rng = h - l
            cl = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), np.nan)
            cls = pd.Series(cl)
            z = (cls - cls.rolling(60, min_periods=20).mean()) / cls.rolling(60, min_periods=20).std()
            r1 = pd.Series(c).pct_change().values
            sd20 = pd.Series(r1).rolling(20, min_periods=10).std().values
            n = len(df)
            ts = pd.to_datetime(df["timestamp"])
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            for i in range(n):
                r = {"coin": coin, "win": w, "i": i, "cl": cl[i], "z": z.iat[i], "rc": rc[i],
                     "ret1d": r1[i], "r1n": r1[i] / sd20[i] if sd20[i] and sd20[i] > 0 else np.nan,
                     "up": c[i] > o[i], "day": ts.iat[i].normalize(), "year": ts.iat[i].year}
                for hh in H:
                    r[f"f{hh}"] = c[i+hh] / c[i] - 1 if i + hh < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    for hh in H:
        g = d[(d["i"] % hh == 0)].dropna(subset=[f"f{hh}"])
        d[f"x{hh}"] = d[f"f{hh}"] - d["coin"].map(g.groupby("coin")[f"f{hh}"].mean())

    def clus(g, xcol, ycol):
        g = g.dropna(subset=[xcol, ycol])
        x = g[xcol].values; y = g[ycol].values
        X = np.column_stack([np.ones(len(x)), x])
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; S += np.outer(s, s)
        G = g["day"].nunique(); n = len(x)
        V = XtXi @ S @ XtXi * G / (G - 1) * (n - 1) / (n - 2)
        return b[1], b[1] / np.sqrt(V[1, 1]), n, G

    out = {}
    res = []
    rcd = d[d["rc"]]
    for hh in H:
        g = rcd[rcd["i"] % hh == 0]
        for xc in ["cl", "z", "r1n", "ret1d"]:
            s, t, n, G = clus(g, xc, f"x{hh}")
            res.append({"h": hh, "x": xc, "slope": s, "t_day": t, "n": n, "days": G})
    out["rc_clustered_slopes"] = pd.DataFrame(res).round(4)
    g = rcd[rcd["i"] % 2 == 0].dropna(subset=["x2", "cl", "z"]).copy()
    g["zq"] = pd.qcut(g["z"], 5, labels=False)
    out["rc_h2_by_z_quintile"] = g.groupby("zq")["x2"].agg(["mean", "size"]).round(4)
    g["cq"] = pd.qcut(g["cl"], 3, labels=False)
    g["mq"] = pd.qcut(g["r1n"], 3, labels=False)
    out["rc_h2_cl_tercile_x_r1n_tercile_mean%"] = (g.groupby(["mq", "cq"])["x2"].mean().unstack() * 100).round(2)
    out["rc_h2_cl_tercile_x_r1n_tercile_n"] = g.groupby(["mq", "cq"])["x2"].size().unstack()
    # per window: spearman of cl vs x2
    pw = []
    for w, gg in g.groupby("win"):
        if len(gg) >= 15:
            pw.append({"win": w, "n": len(gg), "sp": stats.spearmanr(gg["cl"], gg["x2"]).correlation,
                       "top-bot%": (gg[gg.cq == 2]["x2"].mean() - gg[gg.cq == 0]["x2"].mean()) * 100})
    pw = pd.DataFrame(pw)
    out["rc_h2_by_window"] = pw.round(3)
    out["share_windows_negative_sp"] = float((pw["sp"] < 0).mean())
    # short side total move by cl tercile (raw, not excess)
    out["rc_h2_raw_by_cl_tercile%"] = (g.groupby("cq")["f2"].agg(["mean", "size"])).assign(mean=lambda x: x["mean"]*100).round(3)
    # drift in rc vs all
    out["mean_f2_rc_vs_other%"] = (d[d["i"] % 2 == 0].dropna(subset=["f2"]).groupby("rc")["f2"].mean() * 100).round(3)
    return out
