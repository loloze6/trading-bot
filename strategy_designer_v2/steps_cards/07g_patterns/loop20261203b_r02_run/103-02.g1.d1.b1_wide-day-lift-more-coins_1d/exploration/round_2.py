def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = coin; b["win"] = w
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["vr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["lvr"] = np.log(b["vr"]); b["lrr"] = np.log(b["rr"])
            b["dn_tail"] = (np.minimum(b["open"], b["close"]) - b["low"]) / b["low"].rolling(20).apply(lambda z: 1, raw=True)
            b["lowwick"] = (np.minimum(b["open"], b["close"]) - b["low"]) / (rng.rolling(20).mean())
            b["upwick"] = (b["high"] - np.maximum(b["open"], b["close"])) / (rng.rolling(20).mean())
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            ts = pd.to_datetime(b["timestamp"])
            b["yr"] = ts.dt.year; b["day"] = ts.dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3, 5):
        g = B[B["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        B[f"x{h}"] = B[f"f{h}"] - B["coin"].map(mu)
    C = B[(B["regime_trend"] == "choppy") & (B["regime_agitation"] == "calm")]
    def tday(v, d):
        df = pd.DataFrame({"v": np.asarray(v), "d": np.asarray(d)}).dropna()
        if len(df) < 5: return np.nan
        m = df["v"].mean(); dev = (df["v"] - m).groupby(df["d"]).sum()
        se = np.sqrt((dev**2).sum()) / len(df)
        return m / se
    def ols_t(G, ycol, xcols):
        G = G.dropna(subset=[ycol] + xcols)
        X = np.column_stack([np.ones(len(G))] + [G[c].values for c in xcols])
        y = G[ycol].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(G["day"].values).sum().values
        V = XtXi @ (S.T @ S) @ XtXi * len(S) / (len(S) - 1)
        return pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(V))}, index=["const"] + xcols).assign(n=len(G))
    for h in (1, 2, 3, 5):
        G = C[C["pos"] % h == 0]
        out[f"joint_h{h}"] = ols_t(G, f"x{h}", ["lrr", "lvr", "clv"])
    G = C[C["pos"] % 2 == 0].dropna(subset=["x2", "rr", "vr", "clv"])
    G = G.assign(rhi=G["rr"] > G["rr"].median(), vhi=G["vr"] > G["vr"].median(), lo_close=G["clv"] < 0.5)
    out["rr_vr_2x2"] = G.groupby(["rhi", "vhi"]).apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x2"].mean()*100, "t": tday(z["x2"], z["day"])}))
    out["rr_clv_2x2"] = G.groupby(["rhi", "lo_close"]).apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x2"].mean()*100, "t": tday(z["x2"], z["day"])}))
    W = G[G["rhi"]]
    out["lowwick_wide_x2"] = W.assign(b=pd.qcut(W["lowwick"], 3, labels=False)).groupby("b").apply(lambda z: pd.Series({"lo": z["lowwick"].min(), "n": len(z), "mean_x": z["x2"].mean()*100, "t": tday(z["x2"], z["day"])}))
    out["wide_lowclose_by_year"] = W[W["lo_close"]].groupby("yr").apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x2"].mean()*100}))
    out["lowvol_by_year"] = G[~G["vhi"]].groupby("yr").apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x2"].mean()*100}))
    out["lowvol_by_coin"] = G[~G["vhi"]].groupby("coin").apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x2"].mean()*100}))
    out["corr_lrr_lvr"] = float(G[["lrr", "lvr"]].corr().iloc[0, 1])
    return out
