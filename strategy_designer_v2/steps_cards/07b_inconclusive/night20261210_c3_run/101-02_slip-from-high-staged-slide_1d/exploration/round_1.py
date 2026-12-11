def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            s = pd.Series(c)
            r = s.pct_change()
            hi = s.rolling(20, min_periods=20).max()
            vol = r.rolling(30, min_periods=20).std()
            slip = (s / hi - 1) / vol
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in [5, 10, 20]:
                pass
            for t in range(0, n, 20):
                if t + 20 >= n:
                    break
                d = {"coin": coin, "win": w, "t": t, "rc": bool(rc.iloc[t]),
                     "slip": slip.iloc[t],
                     "r0_5": c[t+5]/c[t]-1, "r5_20": c[t+20]/c[t+5]-1,
                     "r0_10": c[t+10]/c[t]-1, "r0_20": c[t+20]/c[t]-1,
                     "year": pd.Timestamp(b["timestamp"].iloc[t]).year}
                rows.append(d)
    df = pd.DataFrame(rows).dropna(subset=["slip"])
    # drifts per coin over all cases (all regimes)
    for col in ["r0_5", "r5_20", "r0_10", "r0_20"]:
        df["x_" + col] = df[col] - df.groupby("coin")[col].transform("mean")
    rcd = df[df.rc].copy()
    out = {}
    def reg(d, col):
        if len(d) < 8 or d["slip"].std() == 0:
            return (len(d), np.nan, np.nan)
        res = stats.linregress(d["slip"], d[col])
        return (len(d), res.slope, res.slope / res.stderr)
    tab = []
    for col in ["x_r0_5", "x_r5_20", "x_r0_10", "x_r0_20"]:
        n, sl, t = reg(rcd, col)
        q = rcd["slip"].rank(pct=True)
        deep = rcd.loc[q <= 1/3, col].mean(); sh = rcd.loc[q > 2/3, col].mean()
        tab.append({"h": col, "n": n, "slope": sl, "t": t, "deep_minus_shallow": deep - sh,
                    "mean": rcd[col].mean()})
    out["rising_calm_by_horizon"] = pd.DataFrame(tab)
    tab = []
    for col in ["x_r5_20", "x_r0_20"]:
        n, sl, t = reg(df[~df.rc], col)
        tab.append({"h": col, "n": n, "slope": sl, "t": t})
    out["other_regimes"] = pd.DataFrame(tab)
    g = []
    for coin, d in rcd.groupby("coin"):
        n, sl, t = reg(d, "x_r5_20"); n2, sl2, t2 = reg(d, "x_r0_20")
        g.append({"coin": coin, "n": n, "slope5_20": sl, "t5_20": t, "slope0_20": sl2, "t0_20": t2})
    out["by_coin"] = pd.DataFrame(g)
    g = []
    for y, d in rcd.groupby("year"):
        n, sl, t = reg(d, "x_r5_20"); n2, sl2, t2 = reg(d, "x_r0_20")
        g.append({"year": y, "n": n, "slope5_20": sl, "t5_20": t, "slope0_20": sl2, "t0_20": t2})
    out["by_year"] = pd.DataFrame(g)
    rcd["bin"] = pd.qcut(rcd["slip"], 5, labels=False, duplicates="drop")
    out["quintiles"] = rcd.groupby("bin").agg(n=("slip", "size"), slip=("slip", "mean"),
        x0_5=("x_r0_5", "mean"), x5_20=("x_r5_20", "mean"), x0_20=("x_r0_20", "mean"),
        raw0_20=("r0_20", "mean"))
    out["share_slip_zero"] = float((rcd["slip"] == 0).mean())
    # among strictly negative slips
    neg = rcd[rcd.slip < 0]
    out["neg_only"] = pd.DataFrame([dict(zip(["n","slope","t"], reg(neg, c)), h=c) for c in ["x_r5_20","x_r0_20","x_r0_10"]])
    return out
