def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    H_LIST = (3, 5, 10)
    # coin drift per horizon on non-overlapping grid, all windows
    drift = {}
    for c in bars:
        drift[c] = {}
        for h in H_LIST:
            v = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                v += list(cl[idx + h] / cl[idx] - 1)
            drift[c][h] = np.mean(v)
    ev = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"]; r = cl.pct_change()
            vr = b["volume"] / b["volume"].shift(1).rolling(30, min_periods=20).mean()
            sd = r.rolling(30, min_periods=20).std()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            e = pd.DataFrame({"coin": c, "window": w, "pos": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "vr": vr, "r": r, "sc": r / sd, "rc": rc,
                              "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in H_LIST:
                e[f"f{h}"] = cl.shift(-h) / cl - 1 - drift[c][h]
            ev.append(e)
    E = pd.concat(ev, ignore_index=True)
    E = E[E["rc"]].dropna(subset=["vr", "sc"])
    E["lvr"] = np.log(E["vr"])
    E["updown"] = np.where(E["r"] > 0, "up", "down")
    E["vbin"] = pd.cut(E["vr"], [0, 0.8, 1.2, 2, 100])

    def grid(G, h):
        G = G.copy(); G["cell"] = G["pos"] // h
        return G.sort_values("pos").groupby(["coin", "window", "cell"]).head(1)

    def ct(x, d):
        # day-clustered t of mean
        s = pd.DataFrame({"x": x - x.mean(), "d": d}).groupby("d")["x"].sum()
        se = np.sqrt((s ** 2).sum()) / len(x)
        return x.mean() / se if se > 0 else np.nan

    def summ(G, h):
        g = grid(G, h).dropna(subset=[f"f{h}"])
        x = g[f"f{h}"]
        return pd.Series({"n": len(x), "days": g["day"].nunique(), "mean": x.mean(),
                          "t_day": ct(x.values, g["day"].values) if len(x) > 2 else np.nan})

    for h in (5, 10):
        tab = E.groupby(["updown", "vbin"]).apply(lambda G: summ(G, h))
        out[f"grid_{h}d_by_dir_vol"] = tab
    # graded: slope of f on log volume ratio among up days, grid, day clustered
    for h in (5, 10):
        g = grid(E[E["updown"] == "up"], h).dropna(subset=[f"f{h}"])
        x = g["lvr"].values; y = g[f"f{h}"].values
        X = np.column_stack([np.ones_like(x), x]); beta = np.linalg.lstsq(X, y, rcond=None)[0]
        res = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for d, idx in pd.Series(range(len(y))).groupby(g["day"].values):
            s = (X[idx.values] * res[idx.values, None]).sum(0); meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        out[f"up_slope_logvr_{h}d"] = f"slope {beta[1]:.4f} t {beta[1]/np.sqrt(V[1,1]):.2f} n {len(y)}"
    # without ETH and by year for up days vr>=1.2 vs vr<0.8
    up = E[E["updown"] == "up"]
    out["heavy12_up_10d_by_coin"] = up[up["vr"] >= 1.2].groupby("coin").apply(lambda G: summ(G, 10))
    out["heavy12_up_10d_by_year"] = up[up["vr"] >= 1.2].groupby("year").apply(lambda G: summ(G, 10))
    out["light_up_5d_by_coin"] = up[up["vr"] < 0.8].groupby("coin").apply(lambda G: summ(G, 5))
    out["light_up_5d_by_year"] = up[up["vr"] < 0.8].groupby("year").apply(lambda G: summ(G, 5))
    out["heavy12_up_10d_noETH"] = summ(up[(up["vr"] >= 1.2) & (up["coin"] != "ETHUSD")], 10)
    out["all_rc_days_5d"] = summ(E, 5)
    # book without ETH, without 2017
    rows = []
    for c in days:
        for w, d in days[c].items():
            b = bars[c][w].copy(); b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            reg = b.groupby("day").last()[["regime_trend", "regime_agitation"]]
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.set_index("day").join(reg)
            dd["prev_reg"] = ((dd["regime_trend"] == "rising") & (dd["regime_agitation"] == "calm")).shift(1)
            dd["coin"] = c; dd["window"] = w
            rows.append(dd.reset_index())
    D = pd.concat(rows); D = D[D["prev_reg"] == True].dropna(subset=["book_return", "coin_return"])
    def sh(Dx):
        db = Dx.groupby("day")[["book_return", "coin_return"]].mean()
        return pd.Series({"days": len(db), "sharpe": db["book_return"].mean() / db["book_return"].std() * np.sqrt(365),
                          "hold_sharpe": db["coin_return"].mean() / db["coin_return"].std() * np.sqrt(365)})
    out["book_variants"] = pd.DataFrame({"all": sh(D), "noETH": sh(D[D["coin"] != "ETHUSD"]),
                                         "no2017": sh(D[pd.to_datetime(D["day"]).dt.year != 2017]),
                                         "noETH_no2017": sh(D[(D["coin"] != "ETHUSD") & (pd.to_datetime(D["day"]).dt.year != 2017)])})
    return out
