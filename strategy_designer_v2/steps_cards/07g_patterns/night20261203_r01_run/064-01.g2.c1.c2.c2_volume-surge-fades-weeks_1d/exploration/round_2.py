def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 30:
                continue
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); v = b["volume"].astype(float)
            f = pd.DataFrame(index=b.index)
            f["coin"] = coin; f["win"] = w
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
            f["upday_share20"] = (f["r1"] > 0).astype(float).rolling(20).mean()
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek.values
            for hh in (5, 10, 20):
                f[f"fw{hh}"] = c.shift(-hh) / c - 1
                f[f"g{hh}"] = (f["pos"] % hh == 0)
            f["n1"] = f["r1"].shift(-1)
            f["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    out["regime share"] = float(F["ra"].mean())
    out["ra days by coin"] = F[F["ra"]].groupby("coin").size()
    out["ra days by window"] = F[F["ra"]].groupby("win").size()
    feats = ["r5", "r20", "r60", "rng_rel", "clv", "dhi20", "vol_rel5", "vol20", "vol_ratio", "upday_share20"]
    res = []; means = {}
    for hh in (5, 10, 20):
        G = F[F[f"g{hh}"] & F[f"fw{hh}"].notna()].copy()
        drift = G.groupby("coin")[f"fw{hh}"].mean()
        G["ex"] = G[f"fw{hh}"] - G["coin"].map(drift)
        R = G[G["ra"]]
        if len(R) > 2:
            means[f"h{hh}"] = {"mean_ex%": 100 * R["ex"].mean(), "t": R["ex"].mean() / (R["ex"].std() / np.sqrt(len(R))), "n": len(R), "days": R["day"].nunique()}
        for ft in feats:
            d = R[[ft, "ex", "day"]].dropna()
            if len(d) < 20:
                continue
            rho, p = stats.spearmanr(d[ft], d["ex"])
            try:
                q = pd.qcut(d[ft].rank(method="first"), 3, labels=False)
            except Exception:
                continue
            top = d["ex"][q == 2]; bot = d["ex"][q == 0]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            res.append({"h": hh, "feat": ft, "n": len(d), "days": d["day"].nunique(), "rho": round(rho, 3), "p": round(p, 3),
                        "top3_ex%": round(100 * top.mean(), 2), "bot3_ex%": round(100 * bot.mean(), 2), "t_top-bot": round(t, 2)})
    out["ra mean excess by horizon"] = pd.DataFrame(means).T
    out["features vs fwd excess, rising agitated"] = pd.DataFrame(res)
    D = F[F["ra"] & F["n1"].notna()].copy()
    wd = D.groupby("wd")["n1"].agg(["mean", "std", "count"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["next day ret by weekday (ra)"] = wd
    D["z"] = D["r1"] / D["vol20"]
    D = D[D["z"].notna()]
    zq = pd.qcut(D["z"].rank(method="first"), 5, labels=False)
    g = D.groupby(zq)
    zz = g.agg(n1=("n1", "mean"), n1sd=("n1", "std"), fw5=("fw5", "mean"), n=("n1", "size"))
    zz["t_n1"] = zz["n1"] / (zz["n1sd"] / np.sqrt(zz["n"]))
    out["next 1d, 5d by today's z quintile (ra, overlapping)"] = zz
    # book in regime: positions side and pnl
    D["gain"] = D["alloc"] * D["n1"]
    D["side"] = np.sign(D["alloc"])
    sg = D.groupby("side")["gain"].agg(["mean", "std", "count"])
    sg["t"] = sg["mean"] / (sg["std"] / np.sqrt(sg["count"]))
    out["book gain by side (ra)"] = sg
    # by year of regime
    D["yr"] = pd.to_datetime(D["day"]).dt.year
    yy = D.groupby("yr").agg(n1=("n1", "mean"), gain=("gain", "mean"), n=("n1", "size"))
    out["ra by year"] = yy
    # robustness of strongest features: per-window sign of spearman at h10
    G = F[F["g10"] & F["fw10"].notna() & F["ra"]].copy()
    drift = F[F["g10"] & F["fw10"].notna()].groupby("coin")["fw10"].mean()
    G["ex"] = G["fw10"] - G["coin"].map(drift)
    rr = []
    for ft in ["r20", "r60", "dhi20", "vol_rel5", "vol20", "upday_share20", "rng_rel"]:
        for coin, gc in G.groupby("coin"):
            d = gc[[ft, "ex"]].dropna()
            if len(d) >= 8:
                rr.append({"feat": ft, "coin": coin, "n": len(d), "rho": stats.spearmanr(d[ft], d["ex"])[0]})
    if rr:
        out["h10 rho by coin"] = pd.DataFrame(rr).pivot(index="feat", columns="coin", values="rho").round(2)
    return out
