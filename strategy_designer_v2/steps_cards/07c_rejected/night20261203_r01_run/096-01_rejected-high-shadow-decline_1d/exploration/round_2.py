def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5]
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
            nh = (h > ph) & (l >= pl)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "newhigh": nh, "loc": loc,
                "shadow": (h - np.maximum(o, c)) / mr,
                "red": c < o,
                "volr": v / v.shift(1).rolling(20).mean(),
                "ret20": c / c.shift(20) - 1,
                "rng_rel": rng / mr,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                # day after a rejected new high: closes below the rejection day's low
                "followthru": (nh.shift(1, fill_value=False)) & (loc.shift(1) <= 0.5) & (c < l.shift(1)),
                "day_after_rej": (nh.shift(1, fill_value=False)) & (loc.shift(1) <= 0.5),
            })
            for k in H:
                d[f"f{k}"] = c.shift(-k) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for k in H:
        g = D[(D["pos"] % k == 0)].groupby("coin")[f"f{k}"].mean()
        D[f"u{k}"] = D[f"f{k}"] - D["coin"].map(g)

    def stat(sub, k):
        sub = sub.copy()
        sub["cell"] = sub["pos"] // k
        sub = sub.dropna(subset=[f"u{k}"]).groupby(["coin", "win", "cell"]).head(1)
        if len(sub) < 3:
            return pd.Series({"n": len(sub), "mean_u%": np.nan, "t": np.nan, "days": 0})
        m = sub[f"u{k}"].mean()
        gs = (sub[f"u{k}"] - m).groupby(sub["day"]).sum()
        se = np.sqrt((gs ** 2).sum()) / len(sub)
        return pd.Series({"n": len(sub), "mean_u%": 100 * m, "t": m / se if se > 0 else np.nan,
                          "days": sub["day"].nunique(), "share_down": (sub[f"u{k}"] < 0).mean()})

    RA = D[D["ra"]]
    rej = RA[RA["newhigh"] & (RA["loc"] <= 0.5)].copy()
    nh = RA[RA["newhigh"]].copy()
    out = {}
    t = {}
    nh["r20q"] = pd.qcut(nh["ret20"].rank(method="first"), 3, labels=["low", "mid", "high"])
    nh["rngq"] = pd.qcut(nh["rng_rel"].rank(method="first"), 3, labels=["low", "mid", "high"])
    for q in ["low", "mid", "high"]:
        t[f"NH_ret20_{q}_h3"] = stat(nh[nh["r20q"] == q], 3)
        t[f"NH_range_{q}_h3"] = stat(nh[nh["rngq"] == q], 3)
    t["rej_red_h3"] = stat(rej[rej["red"]], 3)
    t["rej_green_h3"] = stat(rej[~rej["red"]], 3)
    t["rej_loc<0.25_h3"] = stat(rej[rej["loc"] < 0.25], 3)
    for k in H:
        t[f"day_after_rej_h{k}"] = stat(RA[RA["day_after_rej"]], k)
        t[f"followthru_h{k}"] = stat(RA[RA["followthru"]], k)
    out["subsets (u + = rises)"] = pd.DataFrame(t).T
    # mean ret20 and share of new highs among RA days
    out["context"] = pd.Series({
        "RA_days": len(RA), "newhigh_share": RA["newhigh"].mean(),
        "rej_share_of_NH": (nh["loc"] <= 0.5).mean(),
        "rej_mean_ret20%": 100 * rej["ret20"].mean(), "NH_mean_ret20%": 100 * nh["ret20"].mean(),
        "RA_mean_ret20%": 100 * RA["ret20"].mean()})
    nn = nh.dropna(subset=["u3", "ret20", "rng_rel"])
    out["spearman NH: ret20, range vs u3"] = pd.Series({
        "ret20_u3": stats.spearmanr(nn["ret20"], nn["u3"])[0],
        "rng_u3": stats.spearmanr(nn["rng_rel"], nn["u3"])[0], "n": len(nn)})
    return out
