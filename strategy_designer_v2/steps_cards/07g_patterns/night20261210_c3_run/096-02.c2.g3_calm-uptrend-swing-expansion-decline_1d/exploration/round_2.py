def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10, 15]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c, h, l, o = b["close"], b["high"], b["low"], b["open"]
            f = pd.DataFrame(index=range(len(b)))
            f["coin"] = coin
            f["win"] = w
            f["pos"] = np.arange(len(b))
            f["trend"] = b["regime_trend"].values
            f["agit"] = b["regime_agitation"].values
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["ra"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            f["fc"] = b["forecast"].values
            rng = (h - l) / c
            f["r1"] = c.pct_change().values
            f["wide"] = (rng / rng.rolling(90, min_periods=30).mean().shift(1)).values
            f["cloc"] = ((c - l) / (h - l)).replace([np.inf, -np.inf], np.nan).values
            f["r5"] = (c / c.shift(5) - 1).values
            f["r10"] = (c / c.shift(10) - 1).values
            f["r20"] = (c / c.shift(20) - 1).values
            f["dhigh"] = (c / h.rolling(20, min_periods=15).max() - 1).values
            v20 = c.pct_change().rolling(20, min_periods=15).std()
            f["vol20"] = v20.values
            f["volratio"] = (c.pct_change().rolling(5).std() / v20).values
            f["upwick"] = ((h - np.maximum(o, c)) / (h - l)).replace([np.inf, -np.inf], np.nan).values
            f["downshock"] = ((-c.pct_change()).clip(lower=0) / v20.shift(1)).values * (1 - f["cloc"].values)
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            for k in H + [1]:
                f[f"fw{k}"] = (c.shift(-k) / c - 1).values
                f[f"g{k}"] = (f["pos"] % k == 0).values
            f["bret"] = (b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1).values
            f["alloc"] = b["postRebalance_current_allocation"].values
            rows.append(f)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    for k in H + [1]:
        m = D[D[f"g{k}"]].groupby("coin")[f"fw{k}"].mean()
        D[f"ex{k}"] = D[f"fw{k}"] - D["coin"].map(m)
    out["rc share bars"] = float(D["rc"].mean())
    feats = ["r1", "wide", "cloc", "r5", "r10", "r20", "dhigh", "vol20", "volratio", "upwick", "downshock", "fc"]
    res = []
    for k in H:
        S = D[D["rc"] & D[f"g{k}"]]
        for ft in feats:
            s = S[[ft, f"ex{k}"]].dropna()
            if len(s) < 30 or s[ft].std() == 0: continue
            lr = stats.linregress(s[ft], s[f"ex{k}"])
            res.append({"h": k, "feat": ft, "n": len(s), "slope_t": lr.slope / lr.stderr, "corr": lr.rvalue})
    out["rc grid regressions"] = pd.DataFrame(res).round(3)
    q = []
    S = D[D["rc"] & D["g10"]]
    for ft in ["r5", "r20", "dhigh", "wide", "downshock", "volratio", "upwick"]:
        s = S[[ft, "ex10"]].dropna().copy()
        s["q"] = pd.qcut(s[ft].rank(method="first"), 5, labels=False)
        for qq, gg in s.groupby("q"):
            q.append({"feat": ft, "q": qq, "n": len(gg), "lo": gg[ft].min(), "mean_ex10": gg["ex10"].mean(),
                      "t": gg["ex10"].mean() / (gg["ex10"].std() / np.sqrt(len(gg)))})
    out["rc quintiles h10"] = pd.DataFrame(q).round(4)
    # brief's situation: down days closing in lower third, graded by width, rc vs ra (all bars, overlapping -> descriptive, plus grid h5)
    sit = []
    for nm, msk in [("rc", D["rc"]), ("ra", D["ra"])]:
        for k in [5, 10]:
            s = D[msk & D[f"g{k}"] & (D["r1"] < 0) & (D["cloc"] < 0.33)][["wide", f"ex{k}"]].dropna()
            if len(s) > 10:
                lr = stats.linregress(s["wide"], s[f"ex{k}"])
                sit.append({"reg": nm, "h": k, "n": len(s), "mean_ex": s[f"ex{k}"].mean(),
                            "t_mean": s[f"ex{k}"].mean() / (s[f"ex{k}"].std() / np.sqrt(len(s))),
                            "slope_wide_t": lr.slope / lr.stderr})
    out["wide low close down days"] = pd.DataFrame(sit).round(4)
    R = D[D["rc"]]
    out["rc weekday next day"] = R.groupby("wd")["ex1"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))]).round(4)
    out["rc by window ex10 grid"] = S.groupby("win")["ex10"].agg(["count", "mean"]).round(4)
    # book: largest losses / gains context
    B = D[D["rc"] & (D["alloc"] < 0)].dropna(subset=["bret"])
    B = B.assign(bq=pd.qcut(B["bret"].rank(method="first"), 10, labels=False))
    out["book deciles context"] = B.groupby("bq")[["bret", "r1", "r5", "r20", "dhigh", "wide", "fw1"]].mean().round(4)
    return out
