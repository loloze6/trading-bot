def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            fall = (c.shift(3) / c.shift(6) - 1) / (sd20 * np.sqrt(3))
            ret3 = (c / c.shift(3) - 1) / (sd20 * np.sqrt(3))
            low6 = b["low"].astype(float).rolling(6).min()
            high6 = b["high"].astype(float).rolling(6).max()
            D = (c / low6 - 1) * 100
            pos6 = (c - low6) / (high6 - low6)
            # rebound fraction: recovery of fall since 3 bars ago
            rebfrac = (c - low6) / (c.shift(6) - low6)
            ret1z = r1 / sd20
            f5 = c.shift(-5) / c - 1
            sd5 = None
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fall": fall, "ret3": ret3, "D": D, "pos6": pos6, "reb": rebfrac,
                "r1z": ret1z, "sd20": sd20, "f5": f5,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "alloc": b["postRebalance_current_allocation"],
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin, 5-bar nonoverlapping
    grid = A[A["pos"] % 5 == 0].dropna(subset=["f5"])
    drift = grid.groupby("coin")["f5"].mean()
    usual = grid.groupby("coin")["f5"].std()
    grid = grid.copy()
    grid["u"] = (grid["f5"] - grid["coin"].map(drift)) / grid["coin"].map(usual)
    grid["reg"] = grid["trend"].astype(str) + " " + grid["agit"].astype(str)
    out = {}
    out["regime counts / mean unusual f5 (strength)"] = grid.groupby("reg")["u"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    def qtab(g, col, q=5):
        g = g.dropna(subset=[col, "u"])
        if len(g) < 20: return pd.DataFrame()
        g = g.copy(); g["q"] = pd.qcut(g[col].rank(method="first"), q, labels=False)
        t = g.groupby("q").agg(n=("u", "size"), lo=(col, "min"), hi=(col, "max"), mean_u=("u", "mean"))
        t["t"] = g.groupby("q")["u"].apply(lambda s: s.mean() / s.std() * np.sqrt(len(s)))
        return t
    ra = grid[grid["reg"] == "rising agitated"]
    out["RA: by 3-day return z (ret3) quintile"] = qtab(ra, "ret3")
    out["RA: by lagged fall z quintile"] = qtab(ra, "fall")
    out["RA: by pos in 6-day range"] = qtab(ra, "pos6")
    out["RA: by 1-day z"] = qtab(ra, "r1z")
    allg = grid[grid["trend"] != "unknown"]
    out["ALL: by ret3 quintile"] = qtab(allg, "ret3")
    out["ALL: by pos6"] = qtab(allg, "pos6")
    out["ALL: by sd20 quintile"] = qtab(allg, "sd20")
    sharp = allg[allg["fall"] <= -1.5]
    out["ALL sharp lagged fall (<=-1.5): by rebound frac"] = qtab(sharp, "reb", 3)
    out["ALL sharp fall by regime"] = sharp.groupby("reg")["u"].agg(["count", "mean"])
    out["by weekday (all)"] = allg.groupby("wd")["u"].agg(["count", "mean"])
    # correlations by regime
    cr = {}
    for r, g in grid.groupby("reg"):
        for col in ["ret3", "pos6", "r1z"]:
            gg = g.dropna(subset=[col, "u"])
            if len(gg) > 30:
                rho, p = stats.spearmanr(gg[col], gg["u"])
                cr[(r, col)] = (len(gg), round(rho, 3), round(p, 4))
    out["spearman by regime"] = pd.DataFrame(cr, index=["n", "rho", "p"]).T
    return out
