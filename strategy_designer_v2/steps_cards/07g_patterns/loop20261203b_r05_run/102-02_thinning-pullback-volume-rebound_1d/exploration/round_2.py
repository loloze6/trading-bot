import pandas as pd, numpy as np

def _clt(d, ft):
    x = (d[ft].rank(pct=True) - 0.5).values
    X = np.column_stack([np.ones(len(d)), x]); y = d["ex"].values
    beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
    XtXi = np.linalg.inv(X.T @ X)
    g = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
    G = g.shape[0]
    V = XtXi @ (g.T @ g) @ XtXi * G / max(G - 1, 1)
    return beta[1] / np.sqrt(V[1, 1]), G

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            if len(c) <= H: continue
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        if len(allr) < 3: continue
        mu = np.mean(allr); sd = np.std(allr, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 30: continue
            c = b["close"].astype(float); v = b["volume"].astype(float).replace(0, np.nan)
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            lr = np.log(c).diff()
            ts = pd.to_datetime(b["timestamp"])
            f = pd.DataFrame({
                "fwd": c.shift(-H) / c - 1,
                "dd10": c / c.rolling(10).max() - 1,
                "dd20": c / c.rolling(20).max() - 1,
                "r1": c.pct_change(1),
                "r3": c.pct_change(3),
                "r5": c.pct_change(5),
                "r20": c.pct_change(20),
                "vol20": lr.rolling(20).std(),
                "vrel5": v.rolling(5).mean() / v.rolling(30).mean(),
                "vrel1": v / v.rolling(20).mean(),
                "range_rel": ((hi - lo) / c) / ((hi - lo) / c).rolling(20).mean(),
                "clv": ((c - lo) / (hi - lo)).where(hi > lo),
                "ma20dist": c / c.rolling(20).mean() - 1,
                "upshare10": (lr > 0).astype(float).rolling(10).mean(),
                "fade": b["debug_info.components.vol_fade.post_pipeline_value"] if "debug_info.components.vol_fade.post_pipeline_value" in b else np.nan,
                "wd": ts.dt.weekday,
                "day": ts.dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
            })
            cc = c.values; vv = v.values
            ratio = np.full(len(c), np.nan)
            for t in range(20, len(c)):
                k = t - 9 + int(np.argmax(cc[t-9:t+1]))
                if k == t: continue
                adv = np.nanmean(vv[max(0, k-9):k+1]); pbv = np.nanmean(vv[k+1:t+1])
                if adv > 0: ratio[t] = pbv / adv
            f["pbvol_ratio"] = ratio
            f["pbdepth_x_lowvol"] = f["dd10"] * (1 - ratio)
            f = f.iloc[np.arange(0, len(f), H)]
            f = f[f["rc"] & f["fwd"].notna()].copy()
            f["ex"] = f["fwd"] - mu
            f["coin"] = coin; f["win"] = w
            rows.append(f)
    df = pd.concat(rows)
    out = {"n_rc_grid": len(df), "n_days": int(df["day"].nunique()),
           "mean_ex_all": round(df["ex"].mean(), 5),
           "t_ex_all": round(df["ex"].mean() / (df["ex"].std() / np.sqrt(len(df))), 3)}
    feats = ["dd10","dd20","r1","r3","r5","r20","vol20","vrel5","vrel1","range_rel","clv","ma20dist","upshare10","pbvol_ratio","pbdepth_x_lowvol","fade"]
    res = []
    for sub, dsub in [("all", df), ("pullback", df[df["dd10"] < 0])]:
        for ft in feats:
            try:
                d = df.loc[dsub.index.intersection(df.index)] if False else dsub
                d = d[[ft, "ex", "day"]].dropna()
                if len(d) < 60 or d[ft].nunique() < 6: continue
                t, G = _clt(d, ft)
                q = pd.qcut(d[ft].rank(method="first"), 5, labels=False)
                m = d.groupby(q)["ex"].mean().reindex(range(5))
                res.append({"set": sub, "feat": ft, "n": len(d), "days": G, "slope_t": round(t, 2),
                            "q1": m[0], "q2": m[1], "q3": m[2], "q4": m[3], "q5": m[4]})
            except Exception as ex:
                res.append({"set": sub, "feat": ft, "n": -1})
    out["feature_quintiles"] = pd.DataFrame(res).round(4)
    out["by_weekday"] = df.groupby("wd")["ex"].agg(["count", "mean"]).round(4)
    out["by_coin"] = df.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["by_window"] = df.groupby("win")["ex"].agg(["count", "mean"]).round(4)
    out["pullback_vs_athigh"] = pd.DataFrame({
        "pb": df[df["dd10"] < 0]["ex"].agg(["count", "mean", "std"]),
        "athigh": df[df["dd10"] >= 0]["ex"].agg(["count", "mean", "std"])}).round(4)
    # book on regime days: largest gains/losses context
    bd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            g = b["postRebalance_current_allocation"].astype(float) * (c.shift(-1) / c - 1)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            x = pd.DataFrame({"g": g, "pos": b["postRebalance_current_allocation"].astype(float),
                              "r1": c.pct_change(), "dd10": c / c.rolling(10).max() - 1,
                              "vrel1": b["volume"] / b["volume"].rolling(20).mean(),
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday})[rc]
            bd.append(x.dropna(subset=["g"]))
    bd = pd.concat(bd)
    inpos = bd[bd["pos"] > 0]
    out["inpos_n_meangain"] = pd.Series({"n": len(inpos), "mean_g": inpos["g"].mean(), "t": inpos["g"].mean() / (inpos["g"].std() / np.sqrt(len(inpos)))}).round(5)
    lo_, hi_ = inpos["g"].quantile([0.05, 0.95])
    out["context_extremes"] = pd.DataFrame({
        "worst5%": inpos[inpos["g"] <= lo_][["r1", "dd10", "vrel1", "pos"]].mean(),
        "best5%": inpos[inpos["g"] >= hi_][["r1", "dd10", "vrel1", "pos"]].mean(),
        "all": inpos[["r1", "dd10", "vrel1", "pos"]].mean()}).round(4)
    return out
