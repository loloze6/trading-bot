def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            n = len(b)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            # features known at close
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(n), "rc": rc.values,
                "ret1": r1, "ret5": c / c.shift(5) - 1, "ret10": c / c.shift(10) - 1,
                "ret20": c / c.shift(20) - 1,
                "vol20": r1.rolling(20).std(),
                "vol5": r1.rolling(5).std(),
                "hi20pos": (c - c.rolling(20).min()) / (c.rolling(20).max() - c.rolling(20).min()),
                "vratio": b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean(),
                "dow": pd.to_datetime(b["timestamp"]).dt.dayofweek,
            })
            f["volratio"] = f["vol5"] / f["vol20"]
            f["ret5z"] = f["ret5"] / (f["vol20"] * np.sqrt(5))
            f["ret20z"] = f["ret20"] / (f["vol20"] * np.sqrt(20))
            # rising-calm age within the window (consecutive days)
            age = np.zeros(n); a = 0
            for i in range(n):
                a = a + 1 if rc.iloc[i] else 0
                age[i] = a
            f["rcage"] = age
            for h in (1, 5, 10, 20):
                f[f"fwd{h}"] = c.shift(-h) / c - 1
                f[f"grid{h}"] = (np.arange(n) % h) == 0
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    # coin normal drift per horizon over all windows (grid)
    for h in (1, 5, 10, 20):
        g = F[F[f"grid{h}"]].groupby("coin")[f"fwd{h}"].mean()
        F[f"ex{h}"] = F[f"fwd{h}"] - F["coin"].map(g)
    R = F[F["rc"]].copy()
    out["rc coin-days by coin"] = R.groupby("coin").size()
    out["rc coin-days by window"] = R.groupby("w").size()
    feats = ["ret1", "ret5", "ret10", "ret20", "ret5z", "ret20z", "hi20pos", "vratio", "volratio", "vol20", "rcage"]
    res = []
    for h in (5, 10):
        S = R[R[f"grid{h}"]].dropna(subset=[f"ex{h}"])
        for ft in feats:
            s = S.dropna(subset=[ft])
            if len(s) < 20: continue
            rho, p = stats.spearmanr(s[ft], s[f"ex{h}"])
            q = pd.qcut(s[ft].rank(method="first"), 3, labels=False)
            top = s[f"ex{h}"][q == 2].mean(); bot = s[f"ex{h}"][q == 0].mean()
            res.append({"h": h, "feat": ft, "n": len(s), "rho": round(rho, 3), "p": round(p, 4),
                        "ex_low3": round(bot, 4), "ex_high3": round(top, 4)})
    out["feature vs excess (rising calm, grid)"] = pd.DataFrame(res)
    S = R[R["grid5"]].dropna(subset=["ex5"])
    out["ex5 by weekday"] = S.groupby("dow")["ex5"].agg(["count", "mean"])
    D1 = R.dropna(subset=["fwd1"])
    out["fwd1 by weekday rc (all days)"] = D1.groupby("dow")["fwd1"].agg(["count", "mean", "std"])
    out["rc mean fwd1, fwd5grid, fwd20grid"] = pd.Series({
        "fwd1": D1["fwd1"].mean(), "fwd1_t": stats.ttest_1samp(D1["fwd1"], 0).statistic,
        "fwd5": S["fwd5"].mean(), "n5": len(S),
        "ex5": S["ex5"].mean(), "ex5_t": stats.ttest_1samp(S["ex5"], 0).statistic})
    # after large moves in rc: sign of ret1 tails
    D1 = D1.dropna(subset=["ret1", "vol20"])
    D1["z1"] = D1["ret1"] / D1["vol20"]
    D1["zb"] = pd.cut(D1["z1"], [-99, -1.5, -0.5, 0.5, 1.5, 99])
    out["fwd1 & ex5 after z1 bucket (rc)"] = D1.groupby("zb").agg(n=("fwd1", "size"), fwd1=("fwd1", "mean"), ex5=("ex5", "mean"))
    # book in rc by age bucket
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w; bk.append(d)
    Dd = pd.concat(bk, ignore_index=True)
    out["days rows"] = len(Dd)
    return out
