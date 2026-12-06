def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r = c.pct_change()
            usual = r.abs().rolling(30, min_periods=20).mean()
            down = (r < 0).astype(int)
            run = np.zeros(len(b)); cnt = 0
            for i in range(len(b)):
                run[i] = cnt
                cnt = cnt + 1 if down.iloc[i] == 1 else 0
            # run = number of down days immediately before bar i
            runloss = np.zeros(len(b))
            for i in range(len(b)):
                k = int(run[i])
                if k > 0 and i - k - 1 >= 0:
                    runloss[i] = c.iloc[i-1] / c.iloc[i-k-1] - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "r0": r, "r0u": r / usual, "run": run, "runloss_u": runloss / usual,
                "ret1": c.shift(-1) / c - 1, "ret5": c.shift(-5) / c - 1, "ret3": c.shift(-3)/c-1,
                "ret5u": (c.shift(-5)/c-1)/(usual*np.sqrt(5)),
                "ret5_20": c / c.shift(5) - 1, "ret20": c / c.shift(20) - 1,
                "hi20": c / c.rolling(20).max() - 1, "lo20": c / c.rolling(20).min() - 1,
                "rng": (b["high"] - b["low"]) / c / usual,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"],
            })
            d["r5u"] = d["ret5_20"] / usual
            d["r20u"] = d["ret20"] / usual
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    fc = D[(D.tr == "falling") & (D.ag == "calm")].copy()
    out = {}
    out["regime counts"] = D.groupby(["tr", "ag"]).size()
    drift1 = D["ret1"].mean(); drift5 = D[D.pos % 5 == 0]["ret5"].mean()
    out["drift1, drift5 all"] = f"{drift1:.5f} {drift5:.5f}; fc mean1 {fc.ret1.mean():.5f} n {fc.ret1.notna().sum()}"
    def summ(g, col):
        x = g[col].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    g5 = fc[fc.pos % 5 == 0]
    def q(col, by, df, target):
        dd = df[[by, target]].dropna()
        dd["bin"] = pd.qcut(dd[by].rank(method="first"), 5, labels=False)
        return dd.groupby("bin").apply(lambda g: pd.concat([summ(g, target), pd.Series({"mid": g[by].median()})]))
    out["fc next1 by r0u quint"] = q(None, "r0u", fc, "ret1")
    out["fc ret5 by r5u quint (grid)"] = q(None, "r5u", g5, "ret5")
    out["fc ret5 by r20u quint (grid)"] = q(None, "r20u", g5, "ret5")
    out["fc ret5 by hi20 quint (grid)"] = q(None, "hi20", g5, "ret5")
    out["fc ret5 by lo20 quint (grid)"] = q(None, "lo20", g5, "ret5")
    out["fc next1 by clpos quint"] = q(None, "clpos", fc, "ret1")
    out["fc next1 by rng quint"] = q(None, "rng", fc, "ret1")
    out["fc next1 by weekday"] = fc.groupby("wd").apply(lambda g: summ(g, "ret1"))
    up = fc[fc.r0 > 0]
    out["fc up day next1 by prior run"] = up.groupby(up.run.clip(upper=4)).apply(lambda g: summ(g, "ret1"))
    out["fc up day ret5 by prior run"] = up.groupby(up.run.clip(upper=4)).apply(lambda g: summ(g, "ret5"))
    dn = fc[fc.r0 < 0]
    out["fc down day next1 by prior run"] = dn.groupby(dn.run.clip(upper=4)).apply(lambda g: summ(g, "ret1"))
    out["fc next1 by year"] = fc.groupby("yr").apply(lambda g: summ(g, "ret1"))
    return out
