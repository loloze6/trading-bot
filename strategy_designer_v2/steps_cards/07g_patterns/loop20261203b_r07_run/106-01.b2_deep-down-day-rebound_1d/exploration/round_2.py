def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    allb = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["pos"] = np.arange(len(b))
            b["r1"] = c.pct_change()
            vol = b["r1"].rolling(20).std()
            b["vol"] = vol
            for L in [5, 10, 20]:
                hh = b["high"].rolling(L).max(); ll = b["low"].rolling(L).min()
                b[f"rp{L}"] = (c - ll) / (hh - ll)
                b[f"dh{L}"] = (hh / c - 1) / vol
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"])
            b["fz"] = -b["r1"] / vol
            for H in [1, 3, 5]:
                b[f"fwd{H}"] = c.shift(-H) / c - 1
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            allb.append(b)
    B = pd.concat(allb, ignore_index=True)

    def grid(H):
        g = B[(B["pos"] % H == 0) & B[f"fwd{H}"].notna()].copy()
        g["exc"] = g[f"fwd{H}"] - g.groupby("coin")[f"fwd{H}"].transform("mean")
        return g[g["inreg"]]

    def slope(d, col, y="exc"):
        d = d[[col, y, "day"]].dropna()
        if len(d) < 20: return (len(d), np.nan, np.nan, np.nan)
        s = stats.linregress(d[col], d[y])
        # day-clustered t of the high-minus-low tercile difference is heavy; give OLS t and n days
        return (len(d), s.slope, s.slope / s.stderr, d["day"].nunique())

    rows = []
    for H in [1, 3, 5]:
        R = grid(H)
        dn = R[R["r1"] < 0]; up = R[R["r1"] > 0]
        for col in ["rp5", "rp10", "rp20", "dh10", "dh20", "clv", "fz"]:
            n, s, t, nd = slope(dn, col)
            n2, s2, t2, _ = slope(up, col)
            rows.append({"H": H, "feat": col, "n_down": n, "t_down": t, "slope_down": s,
                         "n_up": n2, "t_up": t2})
    out["slopes down vs up days"] = pd.DataFrame(rows)

    R3 = grid(3); dn = R3[R3["r1"] < 0].dropna(subset=["rp10", "fz"]).copy()
    X = np.column_stack([np.ones(len(dn)), dn["rp10"], dn["fz"], dn["rp10"] * dn["fz"]])
    beta, *_ = np.linalg.lstsq(X, dn["exc"].values, rcond=None)
    res = dn["exc"].values - X @ beta
    s2 = res @ res / (len(dn) - 4)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["down days H3: exc ~ rp10 + fall + rp10*fall (coef, t)"] = pd.DataFrame(
        {"coef": beta, "t": beta / se}, index=["const", "rp10", "fall_z", "rp10xfall"])
    dn["low"] = dn["rp10"] < dn["rp10"].median()
    dn["big"] = dn["fz"] > dn["fz"].median()
    out["down days H3 by rp10 half x fall half"] = dn.groupby(["low", "big"])["exc"].agg(["size", "mean"])
    # day-clustered t for down-day rp10 grading (low half minus high half)
    d = dn.copy(); d["sgn"] = np.where(d["low"], 1, -1)
    dd = d.groupby("day").apply(lambda x: (x["exc"] * x["sgn"]).sum())
    out["down H3 low-half minus high-half, day-clustered t, days"] = f"{dd.mean()/(dd.std()/np.sqrt(len(dd))):.2f}, {len(dd)}"
    # by window/year stability of the rp10 grading on down days
    dn["year"] = dn["day"].dt.year
    out["down H3 low-minus-high rp10 by year"] = dn.groupby(["year", "low"])["exc"].mean().unstack()

    # the book: drift vs timing on regime days, and large days
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            d = d.copy().reset_index(drop=True)
            if len(bb) == len(d):
                d["inreg"] = ((bb["regime_trend"] == "choppy") & (bb["regime_agitation"] == "agitated")).values
                d["alloc"] = bb["postRebalance_current_allocation"].shift(1).values
                d["rp10"] = B[(B["coin"] == coin) & (B["win"] == w)]["rp10"].shift(1).values
                d["r1prev"] = B[(B["coin"] == coin) & (B["win"] == w)]["r1"].shift(1).values
                d["coin"] = coin
                bd.append(d)
    D = pd.concat(bd)
    D = D[D["inreg"] == True]
    out["book days in regime (equal-length match)"] = len(D)
    out["share of regime days long"] = (D["alloc"] > 0).mean()
    out["coin ret when long vs flat (bps)"] = D.groupby(D["alloc"] > 0)["coin_return"].agg(["size", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    q = D["book_return"].quantile([0.05, 0.95])
    big = D[(D["book_return"] >= q[0.95])]; worst = D[D["book_return"] <= q[0.05]]
    out["best/worst 5% book days: prior-day rp10, prior r1"] = pd.DataFrame({
        "best": [big["rp10"].mean(), big["r1prev"].mean(), len(big)],
        "worst": [worst["rp10"].mean(), worst["r1prev"].mean(), len(worst)],
        "all": [D["rp10"].mean(), D["r1prev"].mean(), len(D)]}, index=["rp10", "r1prev", "n"])
    return out
