def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon over all windows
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
                              "vr": vr, "rc": rc, "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "fc": b["forecast"].astype(float)})
            for H in (1, 2, 3, 5, 10):
                d[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon on non-overlapping grid, all windows
    for H in (1, 2, 3, 5, 10):
        g = D[D["pos"] % H == 0]
        dr = g.groupby("coin")[f"f{H}"].mean()
        sd = g.groupby("coin")[f"f{H}"].std()
        D[f"u{H}"] = -(D[f"f{H}"] - D["coin"].map(dr))  # short-direction unusual
        D[f"s{H}"] = D[f"u{H}"] / D["coin"].map(sd)
    R = D[D["rc"]].copy()
    def summ(df, H):
        x = df[df["pos"] % H == 0][f"u{H}"].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean_pct": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    out["rc_all_by_horizon"] = pd.DataFrame({f"h{H}": summ(R, H) for H in (1, 2, 3, 5, 10)}).T
    R["locb"] = pd.cut(R["loc"], [-0.01, 0.2, 0.4, 0.6, 0.8, 0.9, 1.01])
    R["zrb"] = pd.qcut(R["zr"], 5)
    R["vrb"] = pd.qcut(R["vr"], 4)
    out["rc_h2_by_loc"] = R.groupby("locb").apply(lambda g: summ(g, 2))
    out["rc_h2_by_scaledrise"] = R.groupby("zrb").apply(lambda g: summ(g, 2))
    out["rc_h2_by_volratio"] = R.groupby("vrb").apply(lambda g: summ(g, 2))
    top = R[R["loc"] >= 0.9]
    out["top_h2_by_vol_light"] = top.groupby(top["vr"] < 1).apply(lambda g: summ(g, 2))
    out["top_by_horizon"] = pd.DataFrame({f"h{H}": summ(top, H) for H in (1, 2, 3, 5, 10)}).T
    sit = R[(R["loc"] >= 0.9) & (R["vr"] < 1)]
    out["sit_by_horizon"] = pd.DataFrame({f"h{H}": summ(sit, H) for H in (1, 2, 3, 5, 10)}).T
    big = R[(R["loc"] >= 0.8) & (R["zr"] > 1)]
    out["highclose_bigrise_by_horizon"] = pd.DataFrame({f"h{H}": summ(big, H) for H in (1, 2, 3, 5, 10)}).T
    out["sit_h2_by_coin"] = sit.groupby("coin").apply(lambda g: summ(g, 2))
    out["sit_h2_by_year"] = sit.groupby("year").apply(lambda g: summ(g, 2))
    out["rc_h2_by_year"] = R.groupby("year").apply(lambda g: summ(g, 2))
    # joint loc x scaled-rise
    R["zr3"] = pd.cut(R["zr"], [-99, 0, 1, 99])
    R["loc3"] = pd.cut(R["loc"], [-0.01, 0.33, 0.67, 1.01])
    out["rc_h2_loc_x_rise"] = R.groupby(["loc3", "zr3"]).apply(lambda g: summ(g, 2))
    return out
