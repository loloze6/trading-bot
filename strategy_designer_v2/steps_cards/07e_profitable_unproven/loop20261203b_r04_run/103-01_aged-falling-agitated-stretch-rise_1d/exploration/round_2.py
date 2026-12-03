def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            run = np.zeros(len(b)); c = 0
            for i, r in enumerate(b["inreg"].values):
                c = c + 1 if r else 0
                run[i] = c
            b["runage"] = run
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["dd60"] = b["close"] / b["close"].rolling(60, min_periods=20).max() - 1
            b["r20back"] = b["close"] / b["close"].shift(20) - 1
            b["ma200gap"] = b["close"] / b["close"].rolling(200, min_periods=100).mean() - 1
            for h in [5, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["win"] = w; b["pos_i"] = np.arange(len(b))
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    m = {h: df[df["pos_i"] % h == 0][f"f{h}"].mean() for h in [5, 10]}
    reg = df[df["inreg"]].copy()
    # book by age bin
    reg["agebin"] = pd.cut(reg["runage"], [0, 10, 20, 30, 40, 70])
    reg["contrib"] = reg["pos"] * reg["ret1"]
    out["book by age"] = reg.groupby("agebin", observed=True).agg(days=("contrib", "size"),
        book_bps=("contrib", lambda x: x.mean()*1e4), hold_bps=("ret1", lambda x: x.mean()*1e4),
        pos=("pos", "mean")).round(3)
    out["regime periods"] = reg.groupby("win")["runage"].max()
    # grid slopes with every offset (each offset a separate non-overlapping grid)
    res = []
    for h in [5, 10]:
        for off in range(h):
            g = reg[((reg["pos_i"] - off) % h == 0) & reg[f"f{h}"].notna()].copy()
            g["ex"] = g[f"f{h}"] - m[h]
            if len(g) < 6: continue
            sl = stats.linregress(g["runage"], g["ex"])
            res.append({"h": h, "off": off, "n": len(g), "slope_pct_per_day": sl.slope*100, "t": sl.slope/sl.stderr})
    out["slope by grid offset"] = pd.DataFrame(res).round(3)
    # multivariate at h=10, grid offset 0, and h=5: age vs depth vs ma gap
    res = []
    for h in [5, 10]:
        g = reg[(reg["pos_i"] % h == 0) & reg[f"f{h}"].notna()].dropna(subset=["dd60", "ma200gap", "r20back"]).copy()
        g["ex"] = g[f"f{h}"] - m[h]
        X = np.column_stack([np.ones(len(g)), (g["runage"]-g["runage"].mean())/g["runage"].std(),
                             (g["dd60"]-g["dd60"].mean())/g["dd60"].std(),
                             (g["ma200gap"]-g["ma200gap"].mean())/g["ma200gap"].std()])
        y = g["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        s2 = resid @ resid / (len(y) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        for k, nm in enumerate(["const", "age", "dd60", "ma200gap"]):
            res.append({"h": h, "var": nm, "n": len(g), "coef_pct_per_sd": beta[k]*100, "t": beta[k]/se[k]})
    out["age vs depth"] = pd.DataFrame(res).round(3)
    # by window: young vs old hold return per day
    reg["old"] = reg["runage"] > 20
    out["young/old by window"] = reg.groupby(["win", "old"]).agg(days=("ret1", "size"),
        hold_bps=("ret1", lambda x: x.mean()*1e4), book_bps=("contrib", lambda x: x.mean()*1e4)).round(2)
    return out
