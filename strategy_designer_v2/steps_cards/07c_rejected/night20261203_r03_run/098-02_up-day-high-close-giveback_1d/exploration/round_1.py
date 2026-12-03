def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [1, 2, 3, 5]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            rng = hi - lo
            cl = np.where(rng > 0, (c - lo) / np.where(rng > 0, rng, 1), np.nan)
            r1 = pd.Series(c).pct_change()
            sw = r1.rolling(20, min_periods=10).std().shift(1)
            zr = (r1 / sw).values
            n = len(c)
            for t in range(n):
                if not (b.loc[t, "regime_trend"] == "rising" and b.loc[t, "regime_agitation"] == "calm"):
                    continue
                d = {"coin": coin, "w": w, "t": t, "cl": cl[t], "r1": r1.iloc[t], "z": zr[t],
                     "year": pd.Timestamp(b.loc[t, "timestamp"]).year}
                for h in H:
                    if t % h == 0 and t + h < n:
                        d[f"f{h}"] = c[t + h] / c[t] - 1 - drift[(coin, h)]
                    else:
                        d[f"f{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out["n_rising_calm_bars"] = len(df)
    up = df[df["r1"] > 0].copy()
    def summ(g, h):
        x = g[f"f{h}"].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    # close location quintiles on all days and up days, by horizon
    df["clq"] = pd.qcut(df["cl"], 5, labels=False, duplicates="drop")
    up["clq"] = pd.qcut(up["cl"], 5, labels=False, duplicates="drop")
    for h in H:
        out[f"all_days_by_closeloc_q_h{h}"] = df.groupby("clq").apply(lambda g: summ(g, h))
        out[f"up_days_by_closeloc_q_h{h}"] = up.groupby("clq").apply(lambda g: summ(g, h))
    # scaled rise quintiles (all days)
    df["zq"] = pd.qcut(df["z"], 5, labels=False, duplicates="drop")
    for h in [1, 2, 5]:
        out[f"all_days_by_scaledret_q_h{h}"] = df.groupby("zq").apply(lambda g: summ(g, h))
    # compound: stretch = cl * max(z,0) on up days
    up["stretch"] = up["cl"] * up["z"].clip(lower=0)
    up["sq"] = pd.qcut(up["stretch"], 5, labels=False, duplicates="drop")
    for h in [1, 2, 3, 5]:
        out[f"up_by_stretch_q_h{h}"] = up.groupby("sq").apply(lambda g: summ(g, h))
    # slopes
    sl = {}
    for h in H:
        for nm, g, col in [("all_cl", df, "cl"), ("up_cl", up, "cl"), ("all_z", df, "z"), ("up_stretch", up, "stretch")]:
            x = g[[col, f"f{h}"]].dropna()
            r = stats.linregress(x[col], x[f"f{h}"])
            sl[f"{nm}_h{h}"] = {"slope": r.slope, "t": r.slope / r.stderr, "n": len(x)}
    out["slopes"] = pd.DataFrame(sl).T
    # by coin and window, up days top-cl tercile minus bottom, h2
    up["clt"] = pd.qcut(up["cl"], 3, labels=["lo", "mid", "hi"])
    out["up_h2_by_coin_tercile"] = up.pivot_table(index="coin", columns="clt", values="f2", aggfunc="mean") * 100
    out["up_h2_by_year_tercile"] = up.pivot_table(index="year", columns="clt", values="f2", aggfunc="mean") * 100
    out["counts_by_coin"] = df.groupby("coin").size()
    return out
