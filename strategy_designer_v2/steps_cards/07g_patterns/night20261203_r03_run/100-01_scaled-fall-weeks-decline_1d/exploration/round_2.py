def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            sd10 = r.rolling(10, min_periods=8).std()
            sd60 = r.rolling(60, min_periods=40).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["vol_lvl"] = sd30
            f["volratio"] = sd10 / sd60
            f["stretch60"] = (c / c.rolling(60, min_periods=40).mean() - 1) / sd30
            f["ret40"] = (c / c.shift(40) - 1) / (sd30 * np.sqrt(40))
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).astype(int)
            grp = (rc != rc.shift()).cumsum()
            f["age"] = rc.groupby(grp).cumsum().where(rc == 1)
            f["rc"] = rc == 1
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in H:
                fr = c.shift(-h) / c - 1
                f[f"u{h}"] = -(fr - drift[h])
                f[f"g{h}"] = (f["pos"] % h == 0)
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df["rc"]].copy()
    out["rc mean short unusual (all bars, by coin, h10 grid)"] = rc[rc["g10"]].groupby("coin")["u10"].agg(["count", "mean"])
    feats = ["vol_lvl", "volratio", "stretch60", "ret40", "age"]
    for f_ in feats:
        rc[f_ + "_cr"] = rc.groupby("coin")[f_].rank(pct=True)
    def tab(feat):
        res = []
        for h in H:
            s = rc[rc[f"g{h}"]].dropna(subset=[feat, f"u{h}"]).copy()
            s["q"] = pd.qcut(s[feat].rank(method="first"), 3, labels=False)
            for qq, g in s.groupby("q"):
                d = g.groupby("day")[f"u{h}"].sum()
                dev = g[f"u{h}"]
                res.append({"h": h, "q": qq, "n": len(g), "days": g["day"].nunique(), "mean": dev.mean(),
                            "t_day": dev.mean() * len(g) / (d.std() * np.sqrt(len(d))) if len(d) > 2 else np.nan})
            rho, p = stats.spearmanr(s[feat], s[f"u{h}"])
            res.append({"h": h, "q": "rho", "n": len(s), "days": np.nan, "mean": rho, "t_day": p})
        return pd.DataFrame(res)
    for f_ in feats:
        out["terc within-coin " + f_] = tab(f_ + "_cr")
    # book: daily returns in rc, largest losses context
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; dd.append(d)
    D = pd.concat(dd)
    D = D.dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    out["book days nonzero by coin"] = D.groupby("coin")["book_return"].agg(["count", "mean", "std"])
    out["book by year"] = D.groupby(pd.to_datetime(D["day"]).dt.year)["book_return"].agg(["count", "mean"])
    return out
