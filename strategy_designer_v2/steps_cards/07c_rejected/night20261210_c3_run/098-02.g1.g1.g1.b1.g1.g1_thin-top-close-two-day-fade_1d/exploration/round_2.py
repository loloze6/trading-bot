def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            sw = r1.rolling(20).std()
            rng = (h - l).replace(0, np.nan)
            loc = (c - l) / rng
            vr = v / v.shift(1).rolling(20).mean()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "loc": loc, "zr": r1 / sw,
                              "lvr": np.log(vr), "rc": rc, "year": pd.to_datetime(b["timestamp"]).dt.year})
            for H in (1, 2, 3, 5):
                d[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for H in (1, 2, 3, 5):
        g = D[D["pos"] % H == 0]
        dr = g.groupby("coin")[f"f{H}"].mean()
        D[f"u{H}"] = -(D[f"f{H}"] - D["coin"].map(dr))
    R = D[D["rc"]].copy()
    def summ(df, H):
        x = df[df["pos"] % H == 0][f"u{H}"].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean_pct": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    up = R[(R["loc"] > 0.6) & (R["zr"] > 0)].copy()
    out["upclose_rise_by_horizon"] = pd.DataFrame({f"h{H}": summ(up, H) for H in (1, 2, 3, 5)}).T
    up["vq"] = pd.qcut(up["lvr"], 3, labels=["light", "mid", "heavy"])
    out["upclose_rise_h2_by_vol"] = up.groupby("vq").apply(lambda g: summ(g, 2))
    out["upclose_rise_h3_by_vol"] = up.groupby("vq").apply(lambda g: summ(g, 3))
    up["zq"] = pd.qcut(up["zr"], 3, labels=["small", "mid", "large"])
    out["upclose_rise_h2_by_rise"] = up.groupby("zq").apply(lambda g: summ(g, 2))
    out["upclose_rise_h2_vol_x_rise"] = up.groupby(["vq", "zq"]).apply(lambda g: summ(g, 2))
    out["upclose_rise_h2_by_coin"] = up.groupby("coin").apply(lambda g: summ(g, 2))
    out["upclose_rise_h2_by_year"] = up.groupby("year").apply(lambda g: summ(g, 2))
    lt = up[up["vq"] == "light"]
    out["upclose_light_h2_by_year"] = lt.groupby("year").apply(lambda g: summ(g, 2))
    # graded correlations on 2-bar grid in rising calm
    g2 = R[R["pos"] % 2 == 0].dropna(subset=["u2", "loc", "zr", "lvr"])
    cor = {}
    for col in ["loc", "zr", "lvr"]:
        rr, p = stats.spearmanr(g2[col], g2["u2"])
        cor[col] = pd.Series({"rho": rr, "p": p, "n": len(g2)})
    gu = up[up["pos"] % 2 == 0].dropna(subset=["u2", "lvr"])
    rr, p = stats.spearmanr(-gu["lvr"], gu["u2"]); cor["upclose_lightness"] = pd.Series({"rho": rr, "p": p, "n": len(gu)})
    out["spearman_u2"] = pd.DataFrame(cor).T
    # all rising calm light volume, by horizon
    R["vq"] = pd.qcut(R["lvr"], 3, labels=["light", "mid", "heavy"])
    out["rc_light_by_horizon"] = pd.DataFrame({f"h{H}": summ(R[R["vq"] == "light"], H) for H in (1, 2, 3, 5)}).T
    out["rc_heavy_by_horizon"] = pd.DataFrame({f"h{H}": summ(R[R["vq"] == "heavy"], H) for H in (1, 2, 3, 5)}).T
    return out
