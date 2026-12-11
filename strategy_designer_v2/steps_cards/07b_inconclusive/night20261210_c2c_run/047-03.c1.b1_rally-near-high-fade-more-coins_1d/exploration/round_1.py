def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        r3 = []; r1 = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 3, 3)
            r3 += list(c[idx + 3] / c[idx] - 1)
            idx1 = np.arange(0, len(c) - 1)
            r1 += list(c[idx1 + 1] / c[idx1] - 1)
        drift[coin] = (np.mean(r3), np.mean(r1), np.std(r3))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            hi30 = c.rolling(30, min_periods=30).max()
            D = (hi30 / c - 1) * 100
            prox = 1 / (1 + D)
            ret1 = c.pct_change()
            ret5 = c / c.shift(5) - 1
            ret20 = c / c.shift(20) - 1
            vol = ret1.rolling(30).std()
            f1 = c.shift(-1) / c - 1
            f3 = c.shift(-3) / c - 1
            f2_3 = c.shift(-3) / c.shift(-1) - 1
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            pos = np.arange(len(b))
            for i in range(len(b)):
                if not fa.iloc[i]:
                    continue
                rows.append(dict(coin=coin, win=w, grid3=(pos[i] % 3 == 0),
                                 year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                 day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                                 up=ret1.iloc[i] > 0, ret1=ret1.iloc[i], z1=ret1.iloc[i] / vol.iloc[i] if vol.iloc[i] > 0 else np.nan,
                                 D=D.iloc[i], prox=prox.iloc[i], ret5=ret5.iloc[i], ret20=ret20.iloc[i],
                                 x1=f1.iloc[i] - drift[coin][1], x3=f3.iloc[i] - drift[coin][0],
                                 x23=f2_3.iloc[i], fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["x3", "D", "ret1"])
    out = {}
    up = df[df.up & df.grid3]
    out["n_up_grid_cases"] = len(up)
    def tab(g, key):
        t = g.groupby(key).agg(n=("x3", "size"), x1=("x1", "mean"), x3=("x3", "mean"), x23=("x23", "mean"))
        return t
    up = up.copy()
    up["Dq"] = pd.qcut(up["D"], 5, labels=False)
    out["up_by_distance_quintile(0=near high)"] = tab(up, "Dq").join(up.groupby("Dq")["D"].mean().rename("D_mean"))
    up["r1q"] = pd.qcut(up["ret1"], 5, labels=False)
    out["up_by_dayrise_quintile"] = tab(up, "r1q").join(up.groupby("r1q")["ret1"].mean().rename("ret1_mean"))
    up["zq"] = pd.qcut(up["z1"], 5, labels=False)
    out["up_by_zrise_quintile"] = tab(up, "zq")
    out["up_by_coin"] = tab(up, "coin")
    out["up_by_year"] = tab(up, "year")
    # all grid bars (both directions) day move vs next day
    allg = df[df.grid3].copy()
    allg["r1q"] = pd.qcut(allg["ret1"], 10, labels=False)
    out["all_by_dayret_decile"] = tab(allg, "r1q").join(allg.groupby("r1q")["ret1"].mean().rename("ret1_mean"))
    # correlations
    def ct(g, x, y):
        g = g.dropna(subset=[x, y]); r, p = stats.pearsonr(g[x], g[y]); return f"r={r:.3f} n={len(g)} p={p:.3f}"
    out["corr_up_D_x3"] = ct(up, "D", "x3")
    out["corr_up_D_x1"] = ct(up, "D", "x1")
    out["corr_up_ret1_x1"] = ct(up, "ret1", "x1")
    out["corr_up_ret1_x3"] = ct(up, "ret1", "x3")
    out["corr_all_ret1_x1"] = ct(allg, "ret1", "x1")
    out["corr_up_ret5_x3"] = ct(up, "ret5", "x3")
    up["r5q"] = pd.qcut(up["ret5"], 5, labels=False)
    out["up_by_ret5_quintile"] = tab(up, "r5q").join(up.groupby("r5q")["ret5"].mean().rename("ret5_mean"))
    return out
