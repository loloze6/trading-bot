def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=15).std()
            z = r1 / sd
            z2 = (c / c.shift(2) - 1) / (sd * np.sqrt(2))
            z3 = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            col = "debug_info.components.scaled_fall.post_pipeline_value"
            fc = b[col].astype(float) if col in b.columns else pd.Series(np.nan, index=b.index)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "z": z, "z2": z2, "z3": z3,
                               "fc": fc.values, "sd": sd,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64").values})
            for h in [1, 2, 3, 5]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = {h: d[d["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in [1, 2, 3, 5]}
    usual = {h: d[d["pos"] % h == 0].groupby("coin")[f"f{h}"].std() for h in [1, 2, 3, 5]}

    def cl_slope(x, y, g):
        X = np.column_stack([np.ones(len(x)), x]); beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta; XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for k in np.unique(g):
            m = g == k; s = X[m].T @ e[m]; S += np.outer(s, s)
        G = len(np.unique(g)); n = len(x)
        V = XtXi @ S @ XtXi * G / (G - 1) * (n - 1) / (n - 2)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), G

    out = {}
    res = []
    for reg in [("falling", "agitated"), ("falling", "calm"), ("choppy", "agitated"), ("rising", "agitated")]:
        fa = d[(d.trend == reg[0]) & (d.agit == reg[1])]
        for h in [1, 2, 3, 5]:
            for var in ["z", "z2", "z3"]:
                g = fa[fa["pos"] % h == 0].copy()
                g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
                g = g.dropna(subset=[var, "ex"]); g = g[g[var] < 0]
                if len(g) < 25: continue
                g["fall"] = -g[var]
                b1, t, G = cl_slope(g["fall"].values, g["ex"].values, g["day"].values)
                dm = g.groupby("day")["ex"].sum()
                tm = g["ex"].sum() / (dm.std() * np.sqrt(len(dm)))
                res.append({"regime": reg[0] + " " + reg[1], "h": h, "var": var, "n": len(g), "days": G,
                            "slope%perunit": 100 * b1, "slope_t_cl": t, "mean_ex%": 100 * g.ex.mean(), "t_mean_cl": tm,
                            "mean_tot%": 100 * g[f"f{h}"].mean()})
    out["fall size vs excess, down cases, day-clustered"] = pd.DataFrame(res)
    # all offsets average for falling agitated h2,h3: robustness of grid
    fa = d[(d.trend == "falling") & (d.agit == "agitated")]
    rr = []
    for h in [2, 3]:
        for off in range(h):
            g = fa[fa["pos"] % h == off].copy()
            g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h]); g = g.dropna(subset=["z", "ex"]); g = g[g.z < 0]
            b1, t, G = cl_slope(-g["z"].values, g["ex"].values, g["day"].values)
            rr.append({"h": h, "offset": off, "n": len(g), "slope_t_cl": t, "mean_ex%": 100 * g.ex.mean()})
    out["falling agitated z grid offsets"] = pd.DataFrame(rr)
    # plan forecast vs raw z, h1
    g = fa.copy(); g["ex"] = g["f1"] - g["coin"].map(drift[1]); g = g.dropna(subset=["z", "ex"]); g = g[g.z < 0]
    out["fc vs z corr, h1 down"] = pd.Series({"n": len(g), "fc_nonnull": g.fc.notna().sum(),
                                               "corr_fc_negz": g.fc.corr(-g.z), "share_fc_zero": (g.fc == 0).mean()})
    # strength on deepest third, h2, h3
    st = []
    for h in [1, 2, 3]:
        g = fa[fa["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h]); g = g.dropna(subset=["z", "ex"]); g = g[g.z < 0]
        g["t3"] = pd.qcut(-g.z, 3, labels=["small", "mid", "large"])
        g["str"] = g["ex"] / g["coin"].map(usual[h])
        for k, x in g.groupby("t3"):
            dm = x.groupby("day")["ex"].sum()
            st.append({"h": h, "fall": k, "n": len(x), "mean_ex%": 100 * x.ex.mean(), "t_cl": x.ex.sum() / (dm.std() * np.sqrt(len(dm))),
                       "strength": x["str"].mean(), "tot%": 100 * x[f"f{h}"].mean()})
    out["falling agitated fall terciles"] = pd.DataFrame(st)
    # by coin h2 z slope
    g = fa[fa["pos"] % 2 == 0].copy(); g["ex"] = g["f2"] - g["coin"].map(drift[2]); g = g.dropna(subset=["z", "ex"]); g = g[g.z < 0]
    out["by coin h2"] = g.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "corr_fall": (-x.z).corr(x.ex), "mean_ex%": 100 * x.ex.mean()}))
    out["by year h2"] = g.groupby("year").apply(lambda x: pd.Series({"n": len(x), "corr_fall": (-x.z).corr(x.ex), "mean_ex%": 100 * x.ex.mean()}))
    return out
