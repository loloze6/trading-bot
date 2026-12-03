def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["coin"] = coin; b["win"] = w
            b["pg"] = np.arange(len(b))
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            run = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["regday"] = b.groupby(run).cumcount() + 1
            b["first_is_reg"] = bool(b["inreg"].iloc[0])
            b["runid"] = run
            b["fall_age"] = b.groupby((b["regime_trend"] != b["regime_trend"].shift()).cumsum()).cumcount() + 1
            lo = b["close"].rolling(30, min_periods=5).min()
            idx = b["close"].rolling(30, min_periods=5).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            b["since_low"] = idx
            b["dd60"] = b["close"] / b["close"].rolling(60, min_periods=20).max() - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {h: B[B["pg"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in (1, 3, 5, 10)}
    R = B[B["inreg"]].copy()
    out = {}
    # runs: length, start at window start?
    runs = R.groupby(["win", "runid"]).agg(len=("regday", "max"), start=("regday", "min"),
                                           starts_at_win_start=("pg", "min"), gross=("r1", lambda x: 0))
    out["regime runs"] = runs[["len", "starts_at_win_start"]].reset_index(drop=False).drop(columns="runid")
    # daily gross by regday bucket
    R["gross"] = R["pos"] * R["r1"]
    R["ex1"] = R["r1"] - R["coin"].map(drift[1])
    R["rb"] = pd.cut(R["regday"], [0, 10, 20, 30, 45, 400])
    out["by regday bucket (all bars)"] = R.groupby("rb").agg(n=("r1", "size"), hold_mean_bps=("r1", lambda x: x.mean()*1e4),
                                                            ex_t=("ex1", lambda x: x.mean()/x.std()*np.sqrt(len(x))),
                                                            pos=("pos", "mean"), gross_sum=("gross", "sum"))
    out["by regday bucket x window (gross sum)"] = R.pivot_table(index="rb", columns="win", values="gross", aggfunc="sum")
    out["by regday bucket x window (hold mean bps)"] = R.pivot_table(index="rb", columns="win", values="r1", aggfunc=lambda x: x.mean()*1e4)
    res = []
    for h in (1, 3, 5, 10):
        G = R[R["pg"] % h == 0].dropna(subset=[f"f{h}"]).copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift[h])
        for var in ("regday", "fall_age", "since_low", "dd60", "pos"):
            for sub, gg in (("all", G), ("no w17", G[G["win"] != "w17"])):
                g = gg.dropna(subset=[var])
                if len(g) < 8 or g[var].nunique() < 3: continue
                sl = stats.linregress(g[var], g["ex"])
                res.append({"h": h, "var": var, "sub": sub, "n": len(g), "spearman": stats.spearmanr(g[var], g["ex"])[0],
                            "slope_t": sl.slope / sl.stderr})
    out["forward vs vars"] = pd.DataFrame(res)
    # multivariate h=1 all bars (overlap-free daily): regday and dd60 together
    g = R.dropna(subset=["regday", "dd60", "ex1"])
    X = np.column_stack([np.ones(len(g)), (g["regday"]-g["regday"].mean())/g["regday"].std(), (g["dd60"]-g["dd60"].mean())/g["dd60"].std()])
    beta, *_ = np.linalg.lstsq(X, g["ex1"].values, rcond=None)
    resid = g["ex1"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=3)
    out["1d ex on regday+dd60 (z)"] = pd.Series({"b_regday": beta[1], "t_regday": beta[1]/np.sqrt(cov[1,1]),
                                                 "b_dd60": beta[2], "t_dd60": beta[2]/np.sqrt(cov[2,2]), "n": len(g)})
    # timing vs market: position correlation with r1
    out["pos vs next return"] = pd.Series({"corr pos r1": R[["pos", "r1"]].corr().iloc[0, 1],
                                           "corr pos regday": R[["pos", "regday"]].corr().iloc[0, 1],
                                           "gross w/o w17 bps": R[R.win != "w17"]["gross"].mean()*1e4,
                                           "hold w/o w17 bps": R[R.win != "w17"]["r1"].mean()*1e4})
    return out
