def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    hs = [1, 3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(20, min_periods=20).max()
            sd = c.pct_change().rolling(30, min_periods=30).std()
            slip = (hi - c) / hi / sd
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in hs:
                fwd = c.shift(-h) / c - 1
                grid = np.zeros(len(b), bool); grid[::h] = True
                df = pd.DataFrame({"coin": coin, "win": w, "h": h, "x": slip, "y": fwd,
                                   "rc": rc, "grid": grid, "fc": b["forecast"].astype(float),
                                   "pos": b["postRebalance_current_allocation"].astype(float),
                                   "trend": b["regime_trend"], "ag": b["regime_agitation"]})
                rows.append(df[df["grid"] & df["y"].notna()])
    A = pd.concat(rows)
    drift = A.groupby(["coin", "h"])["y"].mean().rename("drift")
    A = A.join(drift, on=["coin", "h"])
    A["u"] = A["y"] - A["drift"]
    out = {}
    res = []
    for h in hs:
        for reg, sub in [("rising calm", A[A.rc]), ("all", A)]:
            s = sub[(sub.h == h) & sub.x.notna()]
            if len(s) < 10: continue
            lr = stats.linregress(s.x, s.u)
            res.append([h, reg, len(s), lr.slope, lr.slope / lr.stderr, s.y.mean(), s.u.mean()])
    out["slope_u_on_slip_by_h"] = pd.DataFrame(res, columns=["h", "set", "n", "slope", "t", "mean_ret", "mean_unusual"])
    s = A[A.rc & A.x.notna()].copy()
    s["q"] = s.groupby("h")["x"].transform(lambda v: pd.qcut(v.rank(method="first"), 4, labels=False))
    out["rc_quartile_unusual_by_h"] = s.groupby(["h", "q"])["u"].agg(["mean", "count"]).unstack("q")
    out["rc_quartile_ret_by_h"] = s.groupby(["h", "q"])["y"].mean().unstack("q")
    s10 = s[s.h == 10]
    cc = []
    for coin, g in s10.groupby("coin"):
        if len(g) > 8:
            lr = stats.linregress(g.x, g.u); cc.append([coin, len(g), lr.slope, lr.slope / lr.stderr, g.u.mean()])
    out["rc_h10_by_coin"] = pd.DataFrame(cc, columns=["coin", "n", "slope", "t", "mean_u"])
    s10 = s10.copy(); s10["year_w"] = s10["win"]
    ww = []
    for w, g in s10.groupby("win"):
        if len(g) > 5:
            lr = stats.linregress(g.x, g.u); ww.append([w, len(g), lr.slope, lr.slope / lr.stderr, g.u.mean(), g.y.mean()])
    out["rc_h10_by_window"] = pd.DataFrame(ww, columns=["win", "n", "slope", "t", "mean_u", "mean_y"])
    # other regimes at h=10, slip slope
    s2 = A[(A.h == 10) & A.x.notna()]
    rr = []
    for (t_, a_), g in s2.groupby(["trend", "ag"]):
        if len(g) > 10:
            lr = stats.linregress(g.x, g.u); rr.append([t_, a_, len(g), lr.slope, lr.slope / lr.stderr, g.u.mean()])
    out["h10_slope_by_regime"] = pd.DataFrame(rr, columns=["trend", "ag", "n", "slope", "t", "mean_u"])
    return out
