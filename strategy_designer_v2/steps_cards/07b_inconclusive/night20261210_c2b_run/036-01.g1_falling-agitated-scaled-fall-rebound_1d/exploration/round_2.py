def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(b)
            r1 = pd.Series(c).pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            z = (r1 / sd).values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            fc = b["forecast"].astype(float).values
            for i in range(n):
                rec = {"coin": coin, "win": w, "pos": i, "year": yr[i], "fc": fc[i], "z": z[i],
                       "trend": tr[i], "agit": ag[i]}
                for h in (1, 2, 3, 5):
                    rec[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    out = {}
    # coin drift on grid offset 0 for each horizon
    for h in (1, 2, 3, 5):
        g = df[df.pos % h == 0]
        m = g.groupby("coin")[f"r{h}"].mean()
        df[f"x{h}"] = df[f"r{h}"] - df.coin.map(m)
    def reg(d, y, x):
        d = d[[x, y]].dropna()
        if len(d) < 5:
            return pd.Series({"n": len(d)})
        s = stats.linregress(d[x], d[y])
        return pd.Series({"n": len(d), "slope": s.slope, "t_slope": s.slope / s.stderr,
                          "mean_x": d[y].mean(), "t_mean": d[y].mean() / (d[y].std() / np.sqrt(len(d)))})
    # three offsets of the 3-day grid: raw fall size vs forecast, in falling agitated
    res = {}
    fa_all = df[(df.trend == "falling") & (df.agit == "agitated") & (df.z < 0)].copy()
    fa_all["fall"] = -fa_all.z
    for off in (0, 1, 2):
        g = fa_all[fa_all.pos % 3 == off]
        for h in (1, 2, 3):
            res[f"off{off}_fall_h{h}"] = reg(g, f"x{h}", "fall")
        res[f"off{off}_fc_h3"] = reg(g[g.fc > 0], "x3", "fc")
    out["falling_agitated_offsets"] = pd.DataFrame(res).T
    # strongest falls (fall above 1 usual swing) vs rest, every offset of the 3-grid pooled, per horizon
    fa_all["big"] = np.where(fa_all.fall >= 1, "big", "small")
    g = fa_all[fa_all.pos % 3 == 0]
    out["big_vs_small_off0"] = g.groupby("big").agg(n=("x3", "size"), fall=("fall", "mean"),
                                                   x1=("x1", "mean"), x2=("x2", "mean"), x3=("x3", "mean"),
                                                   x5=("x5", "mean"), up3=("r3", lambda s: (s > 0).mean()))
    # other regimes: slope of 3-day excess on fall size, grid offset 0
    oth = {}
    d0 = df[(df.z < 0) & (df.pos % 3 == 0)].copy()
    d0["fall"] = -d0.z
    for (t, a), g2 in d0.groupby(["trend", "agit"]):
        oth[f"{t}_{a}_h1"] = reg(g2, "x1", "fall")
        oth[f"{t}_{a}_h3"] = reg(g2, "x3", "fall")
    out["other_regimes_off0"] = pd.DataFrame(oth).T
    # by coin, falling agitated, all offsets pooled (note: overlaps across offsets) count only
    out["fa_falls_by_coin"] = fa_all.groupby("coin").agg(n=("x3", "size"), fall=("fall", "mean"), x3=("x3", "mean"))
    return out
