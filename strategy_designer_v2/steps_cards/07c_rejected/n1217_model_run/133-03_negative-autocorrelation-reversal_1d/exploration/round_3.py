def explore(data):
    import numpy as np, pandas as pd
    out = {}
    # persistence: lag-1 autocorr of first half vs second half of each window
    pr = []
    rows = []
    for coin, wins in data["bars"].items():
        allr = [b["close"].pct_change() for b in wins.values()]
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            n = len(r); h = n // 2
            a1 = r.iloc[1:h]; a2 = r.iloc[h:]
            if len(a1) > 30 and len(a2) > 30:
                pr.append({"coin": coin, "win": w, "rho1": a1.autocorr(1), "rho2": a2.autocorr(1)})
            rho = r.rolling(60).corr(r.shift(1)); sd = r.rolling(60).std()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "r": r, "z": r / sd, "rho": rho,
                              "tr": b["regime_trend"], "ag": b["regime_agitation"]})
            for hh in [1, 2, 3]:
                d[f"x{hh}"] = c.shift(-hh) / c - 1 - hh * mu
            rows.append(d)
    PR = pd.DataFrame(pr).dropna()
    out["half_window_persistence"] = pd.Series({
        "n": len(PR), "corr": PR["rho1"].corr(PR["rho2"]),
        "t_corr": PR["rho1"].corr(PR["rho2"]) * np.sqrt((len(PR) - 2) / (1 - PR["rho1"].corr(PR["rho2"]) ** 2)),
        "mean_rho2_when_rho1_neg": PR.loc[PR.rho1 < 0, "rho2"].mean(),
        "mean_rho2_when_rho1_pos": PR.loc[PR.rho1 > 0, "rho2"].mean(),
        "mean_rho1": PR["rho1"].mean()})
    D = pd.concat(rows).dropna(subset=["rho", "z", "x1"])
    D = D[D["r"] != 0]; D["rev"] = -np.sign(D["r"])

    def stat(df, h=1, w=None):
        g = df[(df["pos"] % h) == 0].dropna(subset=[f"x{h}"])
        v = g["rev"] * g[f"x{h}"]
        if w is not None: v = v * g[w]
        ds = v.groupby(g["day"]).sum()
        t = ds.mean() / (ds.std() / np.sqrt(len(ds))) if len(ds) > 2 else np.nan
        return pd.Series({"n": len(v), "days": len(ds), "mean_%": 100 * v.mean(), "t": t})
    D["az"] = D["z"].abs()
    out["by_trend_h1"] = D.groupby("tr").apply(stat)
    out["by_trend_graded_absz_h1"] = D.groupby("tr").apply(lambda g: stat(g, 1, "az"))
    F = D[D["tr"] == "falling"].copy()
    F["zq"] = pd.qcut(F["az"], 3, labels=False)
    out["falling_by_absz_tercile_h1"] = F.groupby("zq").apply(stat)
    out["falling_by_side_h1"] = F.groupby("rev").apply(stat)
    out["falling_by_window_pos_share"] = float((F.groupby("win").apply(stat)["mean_%"] > 0).mean())
    out["falling_h2_h3"] = pd.DataFrame({h: stat(F, h) for h in [2, 3]}).T
    P = D[D["rho"] > 0]
    out["pos_rho_by_rho_tercile"] = P.groupby(pd.qcut(P["rho"], 3, labels=False)).apply(stat)
    return out
