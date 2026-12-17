def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = [b["close"].pct_change() for b in wins.values()]
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            rho = r.rolling(60).corr(r.shift(1))
            fut_rho = rho.shift(-60)
            sd = r.rolling(60).std()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "r": r, "z": r / sd, "rho": rho, "frho": fut_rho,
                              "tr": b["regime_trend"], "ag": b["regime_agitation"]})
            for h in [1, 2, 3, 5]:
                d[f"x{h}"] = c.shift(-h) / c - 1 - h * mu
            rows.append(d)
    D = pd.concat(rows)
    D = D.dropna(subset=["rho", "z", "x1"])
    D = D[D["r"] != 0]
    D["rev"] = -np.sign(D["r"])

    def stat(df, h=1, w=None):
        g = df[(df["pos"] % h) == 0].dropna(subset=[f"x{h}"])
        v = g["rev"] * g[f"x{h}"]
        if w is not None:
            v = v * g[w]
        ds = v.groupby(g["day"]).sum()
        t = ds.mean() / (ds.std() / np.sqrt(len(ds))) if len(ds) > 2 else np.nan
        return pd.Series({"n": len(v), "days": len(ds), "mean_%": 100 * v.mean(), "t": t})

    out = {}
    # persistence of rho: rho now vs realised rho over next 60 days, grid every 60
    G = D[(D["pos"] % 60) == 0].dropna(subset=["frho"])
    out["rho_persistence"] = pd.Series({
        "n": len(G), "corr_rho_vs_next60_rho": G["rho"].corr(G["frho"]),
        "mean_next_rho_when_rho_neg": G.loc[G["rho"] < 0, "frho"].mean(),
        "mean_next_rho_when_rho_pos": G.loc[G["rho"] > 0, "frho"].mean(),
        "share_next_rho_neg_when_neg": (G.loc[G["rho"] < 0, "frho"] < 0).mean(),
        "share_next_rho_pos_when_pos": (G.loc[G["rho"] > 0, "frho"] > 0).mean()})
    P = D[D["rho"] > 0].copy()
    P["zq"] = pd.qcut(P["z"].abs(), 4, labels=False)
    out["pos_rho_by_absz_q_h1"] = P.groupby("zq").apply(stat)
    out["pos_rho_by_side_h1"] = P.groupby("rev").apply(stat)
    out["pos_rho_by_coin_h1"] = P.groupby("coin").apply(stat)
    wb = P.groupby("win").apply(stat)
    out["pos_rho_windows_positive_share"] = float((wb["mean_%"] > 0).mean())
    out["pos_rho_by_trend_h1"] = P.groupby("tr").apply(stat)
    out["pos_rho_by_agitation_h1"] = P.groupby("ag").apply(stat)
    # graded: weight by rho * |z| (positive rho only), reversal
    P["wt"] = P["rho"] * P["z"].abs()
    out["pos_rho_graded_rev_h1"] = stat(P, 1, "wt")
    out["pos_rho_graded_rev_h3"] = stat(P, 3, "wt")
    # all bars: reversal weighted by |z| only
    D["az"] = D["z"].abs()
    out["all_graded_absz_rev_h1"] = stat(D, 1, "az")
    out["all_graded_absz_rev_h3"] = stat(D, 3, "az")
    # negative rho continuation at h5
    N = D[D["rho"] < 0].copy()
    out["neg_rho_h5_by_side"] = N.groupby("rev").apply(lambda g: stat(g, 5))
    out["neg_rho_h5_by_trend"] = N.groupby("tr").apply(lambda g: stat(g, 5))
    return out
