def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values; n = len(b)
            for H in (3, 5, 10):
                f = np.full(n, np.nan); f[:n-H] = c[H:]/c[:n-H]-1
                b["fwd%d" % H] = f
            b["pos"] = np.arange(n)
            rng = b["high"] - b["low"]
            b["rngmult"] = rng / rng.rolling(20, min_periods=20).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["ret1"] = b["close"].pct_change()
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drift per horizon on all bars, grid phase 0
    for H in (3, 5, 10):
        m = df[df["pos"] % H == 0].groupby("coin")["fwd%d" % H].mean()
        df["ex%d" % H] = df["fwd%d" % H] - df["coin"].map(m)
    reg = df[(df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")].dropna(subset=["rngmult", "clv"]).copy()
    reg["upper"] = reg["rngmult"] * (reg["clv"] - 0.5)  # wide day closing high vs low
    reg["wide_hi"] = reg["rngmult"] * reg["clv"]
    res = []
    for H in (3, 5, 10):
        for ph in range(H):
            g = reg[(reg["pos"] % H == ph)].dropna(subset=["ex%d" % H])
            for f in ["rngmult", "clv", "upper", "wide_hi", "ret1"]:
                r, p = stats.spearmanr(g[f], g["ex%d" % H])
                res.append([H, ph, f, len(g), r])
    R = pd.DataFrame(res, columns=["H", "phase", "feat", "n", "rho"])
    out["rho_by_H_feat_over_phases"] = R.groupby(["H", "feat"])["rho"].agg(["mean", "min", "max", "count"]).round(3)
    # phase-0 5-day: OLS t for each feature, pooled per day
    g = reg[reg["pos"] % 5 == 0].dropna(subset=["ex5"]).copy()
    g["day"] = pd.to_datetime(g["timestamp"]).dt.floor("D")
    gd = g.groupby("day")[["rngmult", "clv", "upper", "wide_hi", "ex5", "fwd5"]].mean()
    t = []
    for f in ["rngmult", "clv", "upper", "wide_hi"]:
        lr = stats.linregress(gd[f], gd["ex5"])
        t.append([f, len(gd), lr.slope, lr.slope/lr.stderr])
    out["ols_day_pooled_ex5"] = pd.DataFrame(t, columns=["feat", "days", "slope", "t"]).round(4)
    # two-way terciles on phase 0
    g["rt"] = pd.qcut(g["rngmult"].rank(method="first"), 3, labels=["narrow", "mid", "wide"])
    g["ct"] = pd.qcut(g["clv"].rank(method="first"), 3, labels=["lowclose", "midclose", "highclose"])
    out["tercile_ex5_mean"] = g.pivot_table(index="rt", columns="ct", values="ex5", aggfunc="mean").round(4)
    out["tercile_count"] = g.pivot_table(index="rt", columns="ct", values="ex5", aggfunc="count")
    out["tercile_fwd5_total"] = g.pivot_table(index="rt", columns="ct", values="fwd5", aggfunc="mean").round(4)
    # all overlapping bars in regime (info only): wide_hi quintiles 5-day total fwd
    a = reg.dropna(subset=["fwd5"])
    q = pd.qcut(a["wide_hi"].rank(method="first"), 5, labels=False)
    out["overlap_widehi_quint_fwd5"] = a.groupby(q)["fwd5"].agg(["count", "mean"]).round(4)
    out["phase0_by_window_upper_rho"] = g.groupby("win").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x["upper"], x["ex5"])[0] if len(x) > 4 else np.nan})).round(3)
    # book: allocation vs rngmult
    out["mean_alloc_by_rng_tercile"] = g.groupby("rt")["postRebalance_current_allocation"].mean().round(3)
    return out
