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
            nh = (h > ph) & (l >= pl)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "newhigh": nh, "loc": loc,
                "shadow": (h - np.maximum(o, c)) / mr,
                "volr": v / v.shift(1).rolling(20).mean(),
                "ret20": c / c.shift(20) - 1,
                "rng_rel": rng / mr,
                "stretch": (c / c.rolling(20).mean() - 1) / (rng.shift(1).rolling(20).mean() / c),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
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
            return pd.Series({"n": len(sub), "mean_u%": np.nan, "t": np.nan, "days": 0, "share_down": np.nan})
        m = sub[f"u{k}"].mean()
        gs = (sub[f"u{k}"] - m).groupby(sub["day"]).sum()
        se = np.sqrt((gs ** 2).sum()) / len(sub)
        return pd.Series({"n": len(sub), "mean_u%": 100 * m, "t": m / se if se > 0 else np.nan,
                          "days": sub["day"].nunique(), "share_down": (sub[f"u{k}"] < 0).mean()})

    RA = D[D["ra"]].copy()
    nh = RA[RA["newhigh"]].copy()
    rej = nh[nh["loc"] <= 0.5].copy()
    out = {}
    t = {}
    # extremes of stretch / range among new highs and all RA days
    for nm, col in [("ret20", "ret20"), ("range", "rng_rel"), ("stretch", "stretch")]:
        q = nh[col].quantile(0.8)
        for k in [3, 5, 10]:
            t[f"NH_{nm}_top20_h{k}"] = stat(nh[nh[col] >= q], k)
        qa = RA[col].quantile(0.9)
        for k in [3, 5]:
            t[f"RA_{nm}_top10_h{k}"] = stat(RA[RA[col] >= qa], k)
    for k in [3, 5, 10]:
        t[f"rej_shadow_above_med_h{k}"] = stat(rej[rej["shadow"] >= rej["shadow"].median()], k)
    out["extremes (u + = rises)"] = pd.DataFrame(t).T
    # shadow-high rejected by coin and year (continuation check)
    r = rej[rej["shadow"] >= rej["shadow"].median()]
    t2 = {}
    for cn, g in r.groupby("coin"):
        t2[f"{cn}"] = stat(g, 3)
    for y, g in r.groupby("year"):
        t2[f"{y}"] = stat(g, 3)
    out["rejected long-shadow by coin/year h3"] = pd.DataFrame(t2).T
    nn = RA.dropna(subset=["u3", "stretch", "ret20"])
    out["spearman all RA days vs u3"] = pd.Series({
        "stretch": stats.spearmanr(nn["stretch"], nn["u3"])[0],
        "ret20": stats.spearmanr(nn["ret20"], nn["u3"])[0], "n": len(nn)})
    return out
