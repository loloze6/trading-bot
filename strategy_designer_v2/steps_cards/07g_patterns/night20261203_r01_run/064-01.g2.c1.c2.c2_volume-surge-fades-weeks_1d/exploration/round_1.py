def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            f = pd.DataFrame({"coin": coin, "win": w})
            f["ra"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            f["pos"] = np.arange(len(b))
            f["r1"] = c.pct_change()
            f["r5"] = c / c.shift(5) - 1
            f["r20"] = c / c.shift(20) - 1
            f["r60"] = c / c.shift(60) - 1
            rng = (h - l) / c
            f["rng_rel"] = rng / rng.rolling(20).mean()
            f["clv"] = ((c - l) / (h - l)).where(h > l)
            f["dhi20"] = c / h.rolling(20).max() - 1
            f["vol_rel5"] = v.rolling(5).mean() / v.rolling(60).mean()
            f["vol20"] = f["r1"].rolling(20).std()
            f["vol_ratio"] = f["r1"].rolling(10).std() / f["r1"].rolling(60).std()
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek.values
            for hh in (5, 10, 20):
                f[f"fw{hh}"] = c.shift(-hh) / c - 1
                f[f"g{hh}"] = (f["pos"] % hh == 0)
            f["alloc"] = b["postRebalance_current_allocation"].values
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    out["regime share"] = F["ra"].mean()
    feats = ["r5", "r20", "r60", "rng_rel", "clv", "dhi20", "vol_rel5", "vol20", "vol_ratio"]
    res = []
    for hh in (5, 10, 20):
        G = F[F[f"g{hh}"] & F[f"fw{hh}"].notna()].copy()
        drift = G.groupby("coin")[f"fw{hh}"].mean()
        G["ex"] = G[f"fw{hh}"] - G["coin"].map(drift)
        R = G[G["ra"]]
        for ft in feats:
            d = R[[ft, "ex", "day"]].dropna()
            if len(d) < 20:
                continue
            rho, p = stats.spearmanr(d[ft], d["ex"])
            q = pd.qcut(d[ft], 3, labels=False, duplicates="drop")
            top = d["ex"][q == q.max()]; bot = d["ex"][q == 0]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            res.append({"h": hh, "feat": ft, "n": len(d), "days": d["day"].nunique(), "rho": round(rho, 3), "p": round(p, 3),
                        "top3_ex%": round(100 * top.mean(), 2), "bot3_ex%": round(100 * bot.mean(), 2), "t_top-bot": round(t, 2)})
        out[f"ra mean ex h{hh}"] = pd.Series({"mean%": 100 * R["ex"].mean(), "t": R["ex"].mean() / (R["ex"].std() / np.sqrt(len(R))), "n": len(R)})
    out["features vs fwd excess, rising agitated"] = pd.DataFrame(res)
    # daily bars in regime: weekday next-day return
    D = F[F["ra"]].copy()
    D["n1"] = D.groupby(["coin", "win"])["r1"].shift(-1)
    # need next-day from full frame
    F["n1"] = F.groupby(["coin", "win"])["r1"].shift(-1)
    D = F[F["ra"] & F["n1"].notna()]
    wd = D.groupby("wd")["n1"].agg(["mean", "std", "count"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["next day ret by weekday (ra)"] = wd
    # by window: regime share and mean 20d excess
    out["ra days by coin"] = F[F["ra"]].groupby("coin").size()
    out["ra days by window"] = F[F["ra"]].groupby("win").size()
    # large one-day moves in regime: next 5d
    D = D.copy()
    D["z"] = D["r1"] / D["vol20"]
    D["fw5x"] = D["fw5"]
    zq = pd.qcut(D["z"], 5, labels=False)
    out["next 1d and 5d by today's z quintile (ra, overlapping, info)"] = D.groupby(zq).agg(n1=("n1", "mean"), fw5=("fw5", "mean"), n=("n1", "size"))
    return out
