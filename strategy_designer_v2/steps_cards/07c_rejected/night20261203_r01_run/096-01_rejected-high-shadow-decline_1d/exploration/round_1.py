def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 30:
                continue
            o, h, l, c, v = b["open"], b["high"], b["low"], b["close"], b["volume"]
            rng = h - l
            ph = h.shift(1).rolling(20).max()
            pl = l.shift(1).rolling(20).min()
            mr = rng.shift(1).rolling(20).mean()
            loc = (c - l) / rng.replace(0, np.nan)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "newhigh": (h > ph) & (l >= pl),
                "loc": loc,
                "shadow": (h - np.maximum(o, c)) / mr,
                "volr": v / v.shift(1).rolling(20).mean(),
                "ret20": c / c.shift(20) - 1,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            for k in H:
                d[f"f{k}"] = c.shift(-k) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = {}
    for k in H:
        g = D[(D["pos"] % k == 0)].groupby("coin")[f"f{k}"].mean()
        drift[k] = g
        D[f"u{k}"] = D[f"f{k}"] - D["coin"].map(g)

    def stat(sub, k):
        sub = sub.copy()
        sub["cell"] = sub["pos"] // k
        sub = sub.dropna(subset=[f"u{k}"]).groupby(["coin", "win", "cell"]).head(1)
        if len(sub) < 3:
            return pd.Series({"n": len(sub), "mean_u%": np.nan, "t": np.nan, "days": 0})
        g = sub.groupby("day")[f"u{k}"].sum()
        m = sub[f"u{k}"].mean()
        se = np.sqrt(((g - g.mean()) ** 2).sum()) / len(sub) if len(g) > 1 else np.nan
        # cluster SE of mean: sqrt(sum over days of (sum dev)^2)/n
        dev = (sub[f"u{k}"] - m)
        gs = dev.groupby(sub["day"]).sum()
        se = np.sqrt((gs ** 2).sum()) / len(sub)
        return pd.Series({"n": len(sub), "mean_u%": 100 * m, "t": m / se if se > 0 else np.nan, "days": sub["day"].nunique()})

    RA = D[D["ra"]]
    rej = RA[RA["newhigh"] & (RA["loc"] <= 0.5)]
    strong = RA[RA["newhigh"] & (RA["loc"] > 0.5)]
    out = {}
    t1 = {}
    for k in H:
        t1[f"all_RA_h{k}"] = stat(RA, k)
        t1[f"rejected_h{k}"] = stat(rej, k)
        t1[f"newhigh_closehigh_h{k}"] = stat(strong, k)
        t1[f"allnewhigh_h{k}"] = stat(RA[RA["newhigh"]], k)
    out["by group and horizon (u = return minus drift, + = rises)"] = pd.DataFrame(t1).T
    # shadow terciles within rejected
    r = rej.copy()
    r["shq"] = pd.qcut(r["shadow"].rank(method="first"), 3, labels=["low", "mid", "high"])
    r["vq"] = pd.qcut(r["volr"].rank(method="first"), 3, labels=["low", "mid", "high"])
    t2 = {}
    for q in ["low", "mid", "high"]:
        for k in [3, 5]:
            t2[f"shadow_{q}_h{k}"] = stat(r[r["shq"] == q], k)
            t2[f"vol_{q}_h{k}"] = stat(r[r["vq"] == q], k)
    out["rejected by shadow / volume tercile"] = pd.DataFrame(t2).T
    nh = RA[RA["newhigh"]].copy()
    nh["locq"] = pd.qcut(nh["loc"].rank(method="first"), 4, labels=["q1low", "q2", "q3", "q4high"])
    nh["volq"] = pd.qcut(nh["volr"].rank(method="first"), 3, labels=["low", "mid", "high"])
    t3 = {}
    for q in ["q1low", "q2", "q3", "q4high"]:
        t3[f"loc_{q}_h3"] = stat(nh[nh["locq"] == q], 3)
    for q in ["low", "mid", "high"]:
        t3[f"allNH_vol_{q}_h3"] = stat(nh[nh["volq"] == q], 3)
    out["all new highs in RA by close location / volume"] = pd.DataFrame(t3).T
    t4 = {}
    for cn, g in rej.groupby("coin"):
        t4[f"rej_{cn}_h3"] = stat(g, 3)
    for y, g in rej.groupby("year"):
        t4[f"rej_{y}_h3"] = stat(g, 3)
    for cn, g in RA.groupby("coin"):
        t4[f"allRA_{cn}_h3"] = stat(g, 3)
    out["by coin / year"] = pd.DataFrame(t4).T
    # spearman correlations among rejected
    rr = rej.dropna(subset=["u3", "shadow", "volr"])
    out["spearman rejected: shadow vs u3, volr vs u3, n"] = pd.Series({
        "shadow_u3": stats.spearmanr(rr["shadow"], rr["u3"])[0],
        "volr_u3": stats.spearmanr(rr["volr"], rr["u3"])[0],
        "n_overlapping": len(rr)})
    nn = nh.dropna(subset=["u3", "shadow", "loc"])
    out["spearman all RA new highs: shadow, loc vs u3"] = pd.Series({
        "shadow_u3": stats.spearmanr(nn["shadow"], nn["u3"])[0],
        "loc_u3": stats.spearmanr(nn["loc"], nn["u3"])[0], "n": len(nn)})
    return out
