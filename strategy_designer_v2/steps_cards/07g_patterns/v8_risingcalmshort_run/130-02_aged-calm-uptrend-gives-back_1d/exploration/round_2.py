def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            n = len(b)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            f = pd.DataFrame({
                "coin": coin, "w": w, "rc": rc.values,
                "ret10": c / c.shift(10) - 1,
                "ret10z": (c / c.shift(10) - 1) / (vol20 * np.sqrt(10)),
                "hi20pos": (c - c.rolling(20).min()) / (c.rolling(20).max() - c.rolling(20).min()),
                "dd60": c / c.rolling(60).max() - 1,
                "dd60z": (c / c.rolling(60).max() - 1) / (vol20 * np.sqrt(20)),
                "ma50gap": (c / c.rolling(50).mean() - 1) / (vol20 * np.sqrt(20)),
                "ma200gap": (c / c.rolling(200).mean() - 1),
                "upwick5": ((hi - np.maximum(op, c)) / (hi - lo).replace(0, np.nan)).rolling(5).mean(),
                "closeloc5": ((c - lo) / (hi - lo).replace(0, np.nan)).rolling(5).mean(),
                "dn_share10": (r1 < 0).rolling(10).mean(),
            })
            for h in (5, 10):
                f[f"fwd{h}"] = c.shift(-h) / c - 1
                f[f"grid{h}"] = (np.arange(n) % h) == 0
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    for h in (5, 10):
        g = F[F[f"grid{h}"]].groupby("coin")[f"fwd{h}"].mean()
        F[f"ex{h}"] = F[f"fwd{h}"] - F["coin"].map(g)
    R = F[F["rc"]].copy()
    feats = ["ret10", "ret10z", "hi20pos", "dd60", "dd60z", "ma50gap", "ma200gap", "upwick5", "closeloc5", "dn_share10"]
    res = []
    for h in (5, 10):
        S = R[R[f"grid{h}"]].dropna(subset=[f"ex{h}"])
        for ft in feats:
            s = S.dropna(subset=[ft])
            if len(s) < 20: continue
            rho, p = stats.spearmanr(s[ft], s[f"ex{h}"])
            q = pd.qcut(s[ft].rank(method="first"), 3, labels=False)
            lowv = s[f"ex{h}"][q == 0]; highv = s[f"ex{h}"][q == 2]
            res.append({"h": h, "feat": ft, "n": len(s), "rho": round(rho, 3), "p": round(p, 4),
                        "ex_low3": round(lowv.mean(), 4), "t_low3": round(stats.ttest_1samp(lowv, 0).statistic, 2),
                        "ex_high3": round(highv.mean(), 4), "t_high3": round(stats.ttest_1samp(highv, 0).statistic, 2),
                        "fwd_low3": round(s[f"fwd{h}"][q == 0].mean(), 4), "fwd_high3": round(s[f"fwd{h}"][q == 2].mean(), 4)})
    out["feature terciles vs excess (rc, grid)"] = pd.DataFrame(res)
    # share of negative forward returns overall in rc
    S5 = R[R["grid5"]].dropna(subset=["fwd5"])
    out["rc grid5 share fwd5<0, mean"] = pd.Series({"n": len(S5), "share_neg": (S5["fwd5"] < 0).mean(), "mean": S5["fwd5"].mean(), "median": S5["fwd5"].median()})
    out["rc grid5 fwd5 by window"] = S5.groupby("w")["fwd5"].agg(["count", "mean"])
    out["rc grid5 fwd5 by coin"] = S5.groupby("coin")["fwd5"].agg(["count", "mean"])
    # hi20pos low tercile per window / coin consistency
    s = S5.dropna(subset=["hi20pos"]).copy()
    s["q"] = pd.qcut(s["hi20pos"].rank(method="first"), 3, labels=False)
    out["hi20pos low3 ex5 by coin"] = s[s.q == 0].groupby("coin")["ex5"].agg(["count", "mean"])
    # book's daily returns: share of loss
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; bk.append(d)
    Dd = pd.concat(bk, ignore_index=True).dropna(subset=["book_return"])
    out["book day return stats (all coin-days)"] = pd.Series({"n": len(Dd), "mean": Dd["book_return"].mean(), "coin_mean": Dd["coin_return"].mean()})
    return out
