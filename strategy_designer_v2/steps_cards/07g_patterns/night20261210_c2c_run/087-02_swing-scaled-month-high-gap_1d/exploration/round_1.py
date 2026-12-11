def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean 3-day return over all windows (grid)
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr.extend(list(c[idx + H] / c[idx] - 1))
        mu = np.mean(allr) if allr else np.nan
        sd = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            hi30 = c.rolling(30).max()
            lo30 = c.rolling(30).min()
            vol30 = r1.rolling(30).std()
            vol90 = r1.rolling(90, min_periods=30).std()
            gap = (c / hi30 - 1) / vol30
            pos = (c - lo30) / (hi30 - lo30)
            ret5 = c / c.shift(5) - 1
            ret10 = c / c.shift(10) - 1
            ret20 = c / c.shift(20) - 1
            rng = (b["high"] - b["low"]) / c
            clv = (c - b["low"]) / (b["high"] - b["low"])
            fwd = c.shift(-H) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "gap": gap, "pos": pos,
                "r1s": r1 / vol30, "r5s": ret5 / (vol30 * np.sqrt(5)),
                "r10s": ret10 / (vol30 * np.sqrt(10)), "r20s": ret20 / (vol30 * np.sqrt(20)),
                "volratio": vol30 / vol90, "rng_s": rng / vol30, "clv": clv,
                "fc": b["forecast"], "ex": (fwd - mu) / sd, "exraw": fwd - mu,
                "wd": ts.dt.weekday, "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
            })
            df = df.iloc[np.arange(0, len(df), H)]
            rows.append(df)
    D = pd.concat(rows)
    D = D[D["reg"] == "falling_agitated"].dropna(subset=["ex"])
    out = {"n_cases": len(D), "mean_ex_sd": D["ex"].mean(), "mean_exraw": D["exraw"].mean()}
    feats = ["gap", "pos", "r1s", "r5s", "r10s", "r20s", "volratio", "rng_s", "clv", "fc"]
    res = []
    for f in feats:
        d = D.dropna(subset=[f])
        if len(d) < 60: continue
        q = pd.qcut(d[f].rank(method="first"), 3, labels=False)
        lo = d.loc[q == 0, "ex"]; hi = d.loc[q == 2, "ex"]
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        rho = stats.spearmanr(d[f], d["ex"]).correlation
        res.append([f, len(d), lo.mean(), d.loc[q == 1, "ex"].mean(), hi.mean(), t, rho])
    out["tercile_ex_by_feature (hi minus lo t)"] = pd.DataFrame(res, columns=["feat", "n", "lo", "mid", "hi", "t_hi_lo", "spearman"])
    # per coin gap effect
    pc = []
    for coin, d in D.dropna(subset=["gap"]).groupby("coin"):
        if len(d) < 15: continue
        pc.append([coin, len(d), stats.spearmanr(d["gap"], d["ex"]).correlation, d["ex"].mean()])
    out["per_coin_gap"] = pd.DataFrame(pc, columns=["coin", "n", "spearman_gap_ex", "mean_ex"])
    out["by_weekday"] = D.groupby("wd")["ex"].agg(["count", "mean"])
    # window-level
    out["by_win"] = D.groupby("win")["ex"].agg(["count", "mean"])
    # interaction gap x r5
    d = D.dropna(subset=["gap", "r5s"])
    d = d.assign(g=pd.qcut(d["gap"].rank(method="first"), 2, labels=["far", "near"]),
                 m=pd.qcut(d["r5s"].rank(method="first"), 2, labels=["r5lo", "r5hi"]))
    out["gap_x_r5"] = d.groupby(["g", "m"])["ex"].agg(["count", "mean", "std"])
    return out
