def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allh = {h: [] for h in (1, 2, 3, 5)}
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            for h in (1, 2, 3, 5):
                g = c.iloc[::h].values
                if len(g) > 1:
                    allh[h] += list(g[1:] / g[:-1] - 1)
            rng = (b["high"] - b["low"])
            mr30 = rng.rolling(30, min_periods=20).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "cc": c.values,
                "ret1": c.pct_change().values,
                "loc": ((c - b["low"]) / rng.replace(0, np.nan)).values,
                "rise_rng": (c.diff() / mr30).values,
                "rng_rel": (rng / mr30).values,
                "ret5": (c / c.shift(5) - 1).values,
                "ret10": (c / c.shift(10) - 1).values,
                "ret20": (c / c.shift(20) - 1).values,
                "dist_hi20": (c / b["high"].rolling(20, min_periods=10).max() - 1).values,
                "dist_lo20": (c / b["low"].rolling(20, min_periods=10).min() - 1).values,
                "vol_rel": (b["volume"] / b["volume"].rolling(30, min_periods=20).mean()).values,
                "upshadow": ((b["high"] - np.maximum(b["open"], c)) / mr30).values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                "cc_reg": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values,
                "fc": b["forecast"].values,
            })
            for h in (1, 2, 3, 5):
                d[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(d)
        drift[coin] = {h: np.mean(allh[h]) for h in allh}
    D = pd.concat(rows, ignore_index=True)
    D = D[D.cc_reg]
    out["cc coin-days by coin"] = D.groupby("coin").size()
    for h in (1, 2, 3, 5):
        D[f"u{h}"] = -(D[f"f{h}"] - D.coin.map(lambda k: drift[k][h]))  # short-side unusual move
    def summ(sub, h):
        x = sub[f"u{h}"].dropna()
        if len(x) < 5: return pd.Series({"n": len(x), "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x)))})
    # grid for 2-day
    G2 = D[D.pos % 2 == 0]
    G1 = D
    G5 = D[D.pos % 5 == 0]
    out["all cc, short-side unusual: h1,h2,h5"] = pd.DataFrame({"h1": summ(G1, 1), "h2": summ(G2, 2), "h5": summ(G5, 5)})
    feats = ["ret1", "loc", "rise_rng", "rng_rel", "ret5", "ret10", "ret20", "dist_hi20", "dist_lo20", "vol_rel", "upshadow"]
    for f in feats:
        tab = {}
        for h, G in ((1, G1), (2, G2), (5, G5)):
            q = pd.qcut(G[f], 5, labels=False, duplicates="drop")
            r = G.groupby(q).apply(lambda s: summ(s, h))
            tab[f"h{h} mean%"] = r["mean%"]; tab[f"h{h} t"] = r["t"]
            tab[f"h{h} n"] = r["n"]
        out[f"quintile {f}"] = pd.DataFrame(tab).round(3)
    out["weekday h1"] = G1.groupby("wd").apply(lambda s: summ(s, 1)).round(3)
    # the idea's situation: up close top quarter
    sit = G2[(G2.ret1 > 0) & (G2["loc"] >= 0.75)]
    out["idea sit, rise_rng tercile h2"] = sit.groupby(pd.qcut(sit.rise_rng, 3, labels=False)).apply(lambda s: summ(s, 2)).round(3)
    return out
