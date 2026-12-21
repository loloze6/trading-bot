def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def coinstats(H):
        cs = {}
        for coin, wins in data["bars"].items():
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    rets.append(c[i + H] / c[i] - 1)
            cs[coin] = (np.mean(rets), np.std(rets, ddof=1))
        return cs
    def build(H):
        cs = coinstats(H)
        rows = []
        for coin, wins in data["bars"].items():
            mu, sd = cs[coin]
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"]
                r1 = c.pct_change()
                r20 = c / c.shift(20) - 1
                s20 = r1.rolling(20).std()
                dd = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(df)),
                                   "r1": r1, "r20": r20, "z": r1 / s20,
                                   "fwd": c.shift(-H) / c - 1, "fc": df["forecast"],
                                   "agit": df["regime_agitation"], "trend": df["regime_trend"],
                                   "year": pd.to_datetime(df["timestamp"]).dt.year,
                                   "day": pd.to_datetime(df["timestamp"]).dt.floor("D")})
                dd["ex"] = (dd["fwd"] - mu) / sd
                dd["exraw"] = dd["fwd"] - mu
                rows.append(dd)
        A = pd.concat(rows).dropna(subset=["fwd", "z", "r20"])
        return A[A["pos"] % H == 0]
    def clus_slope(df, x, y):
        d = df.dropna(subset=[x, y])
        if len(d) < 10: return (np.nan, np.nan, len(d))
        X = np.column_stack([np.ones(len(d)), d[x].values]); Y = d[y].values
        XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ Y; e = Y - X @ b
        meat = np.zeros((2, 2))
        for _, idx in d.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = d["day"].nunique(); n = len(d)
        V = XtXi @ meat @ XtXi * G / (G - 1) * (n - 1) / (n - 2)
        return (b[1], b[1] / np.sqrt(V[1, 1]), n)
    res = []
    for H in [2, 3, 5, 10]:
        G = build(H)
        sit = G[(G["agit"] == "agitated") & (G["r20"] > 0) & (G["r1"] > 0)].copy()
        sit["small"] = 1 / (1 + sit["z"].abs())
        b, t, n = clus_slope(sit, "small", "ex")
        bz, tz, _ = clus_slope(sit, "z", "ex")
        g = sit["exraw"]
        res.append({"H": H, "n": n, "days": sit["day"].nunique(), "slope_small": b, "t_small": t,
                    "slope_z": bz, "t_z": tz, "mean_ex_pct": g.mean() * 100,
                    "t_mean": g.mean() / (g.std() / np.sqrt(len(g)))})
        if H == 5:
            sit["zb"] = pd.qcut(sit["z"], 3, labels=["small", "mid", "large"])
            gg = sit.groupby(["year", "zb"])["exraw"].agg(["count", "mean"])
            gg["mean"] *= 100
            out["H5 situation: by year and z tercile (mean ex %)"] = gg
            out["H5 situation: by trend slope small"] = pd.DataFrame(
                {tr: clus_slope(sit[sit["trend"] == tr], "small", "ex") for tr in ["rising", "choppy", "falling"]},
                index=["slope", "t", "n"]).T
            fc = sit[sit["fc"] > 0]
            out["H5 situation: slope of ex on recorded forecast"] = str(clus_slope(fc, "fc", "ex"))
            out["H5 corr recorded forecast vs raw smallness"] = float(fc[["fc", "small"]].corr().iloc[0, 1])
            cal = G[(G["agit"] == "calm") & (G["r20"] > 0) & (G["r1"] > 0)].copy()
            cal["small"] = 1 / (1 + cal["z"].abs())
            out["H5 calm same situation slope small"] = str(clus_slope(cal, "small", "ex"))
            agall = G[(G["agit"] == "agitated") & (G["r1"] > 0)].copy()
            agall["small"] = 1 / (1 + agall["z"].abs())
            out["H5 agitated any r20, up day: slope small"] = str(clus_slope(agall, "small", "ex"))
    out["situation by horizon"] = pd.DataFrame(res)
    return out
