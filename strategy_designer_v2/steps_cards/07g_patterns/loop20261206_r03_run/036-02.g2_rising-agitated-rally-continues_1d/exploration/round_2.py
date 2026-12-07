def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rr = ((h - l) / c).rolling(30).mean()
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "s1": r1 / rr,
                "rngz": ((h - l) / c) / rr,
                "rngz3": (((h - l) / c).rolling(3).mean()) / rr,
                "body": (c - o) / (h - l).replace(0, np.nan),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "dhi": c / h.rolling(20).max() - 1,
            })
            pos = np.arange(len(b))
            for H in (3, 5):
                f[f"fr{H}"] = c.shift(-H) / c - 1
                f[f"g{H}"] = (pos % H == 0)
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    for H in (3, 5):
        drift = d[d[f"g{H}"]].groupby("coin")[f"fr{H}"].mean()
        d[f"u{H}"] = d[f"fr{H}"] - d["coin"].map(drift)
    ra = d[d.ra]

    def ct(x, dayser):
        s = pd.DataFrame({"x": x - x.mean(), "d": dayser}).groupby("d")["x"].sum()
        D = len(s)
        se = np.sqrt((s**2).sum() * D / (D - 1)) / len(x)
        return x.mean() / se, D

    def tab(feat, H, q=5):
        g = ra[ra[f"g{H}"]].dropna(subset=[feat, f"u{H}"])
        b = pd.qcut(g[feat], q, duplicates="drop")
        res = []
        for k, gg in g.groupby(b, observed=True):
            t, D = ct(gg[f"u{H}"], gg["day"])
            res.append({"bin": str(k), "mean": gg[f"u{H}"].mean(), "n": len(gg), "days": D, "tday": t})
        r = pd.DataFrame(res).set_index("bin")
        sp = stats.spearmanr(g[feat], g[f"u{H}"])
        r.loc["spearman"] = [sp[0], len(g), np.nan, sp[1]]
        return r.round(4)

    for feat in ["rngz", "rngz3"]:
        for H in (3, 5):
            out[f"{feat} u{H}"] = tab(feat, H)
    # wide day split by direction
    for H in (3, 5):
        g = ra[ra[f"g{H}"]].dropna(subset=["rngz", f"u{H}", "s1"]).copy()
        g["wide"] = pd.qcut(g["rngz"], 3, labels=["narrow", "mid", "wide"])
        g["dir"] = np.where(g["s1"] > 0, "up", "down")
        r = g.groupby(["wide", "dir"], observed=True)[f"u{H}"].agg(["mean", "count"])
        r["t"] = g.groupby(["wide", "dir"], observed=True)[f"u{H}"].apply(lambda x: x.mean() / (x.std() / np.sqrt(len(x))))
        out[f"wide x dir u{H}"] = r.round(4)
    # by window for top tercile rngz, u5
    g = ra[ra.g5].dropna(subset=["rngz", "u5"]).copy()
    g["top"] = g["rngz"] >= g["rngz"].quantile(2/3)
    r = g.groupby(["win", "top"])["u5"].mean().unstack()
    out["window: u5 by top rngz"] = r.round(4)
    out["window sign count"] = pd.Series({"windows": int(r.dropna().shape[0]),
        "top<rest": int((r.dropna()[True] < r.dropna()[False]).sum())})
    # rngz on all regimes (comparison)
    g = d[d.g5].dropna(subset=["rngz", "u5"])
    out["all regimes rngz u5 spearman"] = pd.Series(stats.spearmanr(g["rngz"], g["u5"]), index=["rho", "p"]).round(4)
    # book largest days: what preceded
    bd = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bd.append(dd.assign(coin=coin)[["book_return", "coin_return"]])
    bd = pd.concat(bd).dropna()
    bd = bd[bd.book_return != 0]
    out["book active days"] = pd.Series({"n": len(bd), "mean": bd.book_return.mean(),
        "top5% share of sum": bd.book_return.nlargest(int(len(bd)*0.05)).sum() / bd.book_return.sum()}).round(4)
    return out
