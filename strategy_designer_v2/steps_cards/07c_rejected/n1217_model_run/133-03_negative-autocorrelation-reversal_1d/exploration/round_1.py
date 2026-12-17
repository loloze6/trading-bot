def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            rho = r.rolling(60).corr(r.shift(1))
            sd = r.rolling(60).std()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "r": r, "z": r / sd, "rho": rho,
                              "fc": b["forecast"], "tr": b["regime_trend"], "ag": b["regime_agitation"]})
            for h in [1, 2, 3, 5, 10]:
                d[f"x{h}"] = c.shift(-h) / c - 1 - h * mu
            rows.append(d)
    D = pd.concat(rows)
    D = D.dropna(subset=["rho", "z", "x1"])
    D = D[D["r"] != 0]
    D["rev"] = -np.sign(D["r"])

    def stat(df, h=1, col=None):
        g = df[(df["pos"] % h) == 0].dropna(subset=[f"x{h}"])
        v = g["rev"] * g[f"x{h}"]
        ds = v.groupby(g["day"]).sum()
        t = ds.mean() / (ds.std() / np.sqrt(len(ds))) if len(ds) > 2 else np.nan
        return pd.Series({"n": len(v), "days": len(ds), "mean_rev_%": 100 * v.mean(), "t": t})

    out = {}
    D["rho_q"] = pd.qcut(D["rho"], 5, labels=False)
    out["by_rho_quintile_h1"] = D.groupby("rho_q").apply(stat).join(D.groupby("rho_q")["rho"].mean().rename("rho_mean"))
    N = D[D["rho"] < 0].copy()
    out["share_fc_nonzero_when_rho_neg"] = float((N["fc"] != 0).mean())
    out["neg_rho_by_horizon"] = pd.DataFrame({h: stat(N, h) for h in [1, 2, 3, 5, 10]}).T
    out["pos_rho_by_horizon"] = pd.DataFrame({h: stat(D[D["rho"] > 0], h) for h in [1, 2, 3, 5, 10]}).T
    out["all_by_horizon"] = pd.DataFrame({h: stat(D, h) for h in [1, 2, 3, 5, 10]}).T
    N["zq"] = pd.qcut(N["z"].abs(), 4, labels=False)
    out["neg_rho_by_absz_quartile"] = N.groupby("zq").apply(stat)
    D["zq"] = pd.qcut(D["z"].abs(), 4, labels=False)
    out["all_by_absz_quartile"] = D.groupby("zq").apply(stat)
    out["neg_rho_by_side(rev=+1 long after down)"] = N.groupby("rev").apply(stat)
    out["all_by_side"] = D.groupby("rev").apply(stat)
    out["neg_rho_by_regime"] = N.groupby(["tr", "ag"]).apply(stat)
    out["all_by_regime"] = D.groupby(["tr", "ag"]).apply(stat)
    out["neg_rho_by_coin"] = N.groupby("coin").apply(stat)
    out["neg_rho_by_window"] = N.groupby("win").apply(stat)
    D["year"] = D["day"].dt.year
    out["all_by_year"] = D.groupby("year").apply(stat)
    return out
