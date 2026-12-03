def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            rng = (b["high"] - b["low"]) / c
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "rng_sd": rng / sd20, "ret1": r1, "ret1_sd": r1 / sd20,
                "clv": ((c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)),
                "ret20_past": c / c.shift(20) - 1,
                "dist_hi20": c / b["high"].rolling(20, min_periods=10).max() - 1,
                "dist_hi20_sd": (c / b["high"].rolling(20, min_periods=10).max() - 1) / sd20,
                "fwd5": c.shift(-5) / c - 1,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    g_all = d[(d.pos % 5 == 0) & d.fwd5.notna()]
    drift = g_all.groupby("coin")["fwd5"].mean()
    d["ex5"] = d["fwd5"] - d["coin"].map(drift)
    out = {}
    # robustness across grid offsets
    res = []
    for off in range(5):
        reg = d[d.reg & (d.pos % 5 == off) & d.ex5.notna()].copy()
        for col in ["dist_hi20", "dist_hi20_sd", "ret20_past", "rng_sd"]:
            x = reg.dropna(subset=[col])
            x = x.assign(b=pd.qcut(x[col].rank(method="first"), 3, labels=False))
            t = stats.ttest_ind(x[x.b == 2].ex5, x[x.b == 0].ex5, equal_var=False).statistic
            rho = stats.spearmanr(x[col], x.ex5).correlation
            res.append({"off": off, "col": col, "n": len(x), "top_m": x[x.b == 2].ex5.mean(),
                        "bot_m": x[x.b == 0].ex5.mean(), "t": t, "rho": rho})
    out["offsets"] = pd.DataFrame(res)
    reg = d[d.reg & (d.pos % 5 == 0) & d.ex5.notna()].copy()
    x = reg.dropna(subset=["rng_sd", "ret1"]).copy()
    x["signed_w"] = x.rng_sd * np.sign(x.ret1)
    x["clv_w"] = x.rng_sd * (x.clv - 0.5)
    for col in ["signed_w", "clv_w"]:
        y = x.dropna(subset=[col])
        y = y.assign(b=pd.qcut(y[col].rank(method="first"), 3, labels=False))
        out["q_" + col] = y.groupby("b").ex5.agg(["size", "mean"])
        out["t_" + col] = float(stats.ttest_ind(y[y.b == 2].ex5, y[y.b == 0].ex5, equal_var=False).statistic)
    # dist_hi20 by coin and year
    y = reg.dropna(subset=["dist_hi20"]).copy()
    y["near"] = y.dist_hi20 > y.dist_hi20.median()
    out["near_by_coin"] = y.groupby(["coin", "near"]).ex5.agg(["size", "mean"])
    out["near_by_year"] = y.groupby(["year", "near"]).ex5.agg(["size", "mean"])
    return out
