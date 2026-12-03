def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    allb = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            r1 = c.pct_change()
            std20 = r1.rolling(20).std()
            b["rangez"] = (h - l) / c / std20
            b["range_rel"] = ((h - l) / c) / ((h - l) / c).rolling(20).mean()
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["ret1z"] = r1 / std20
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["inreg"] = inreg
            grp = (inreg != inreg.shift()).cumsum()
            b["reg_age"] = inreg.groupby(grp).cumsum()
            for H in (1, 3, 5):
                b[f"fwd{H}"] = c.shift(-H) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["window"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            allb.append(b)
    A = pd.concat(allb, ignore_index=True)
    out = {}
    # drift per coin per horizon on its own grid
    res = []
    for H in (1, 3, 5):
        g0 = A[A["pos"] % H == 0]
        drift = g0.groupby("coin")[f"fwd{H}"].mean()
        for off in range(H):
            g = A[(A["pos"] % H == off) & A["inreg"]].copy()
            g["ex"] = g[f"fwd{H}"] - g["coin"].map(drift)
            for f in ("rangez", "range_rel", "reg_age"):
                d = g[[f, "ex"]].dropna()
                if len(d) < 20: continue
                sl = stats.linregress(d[f], d["ex"])
                res.append({"H": H, "off": off, "feat": f, "n": len(d), "t": round(sl.slope / sl.stderr, 2)})
    out["slope_t_by_grid_offset"] = pd.DataFrame(res)
    # H=3, all offsets pooled, quintiles of rangez by window half / coin
    H = 3
    g0 = A[A["pos"] % H == 0]
    drift = g0.groupby("coin")["fwd3"].mean()
    R = A[A["inreg"]].copy()
    R["ex"] = R["fwd3"] - R["coin"].map(drift)
    R = R.dropna(subset=["rangez", "ex"])
    R["rq"] = pd.qcut(R["rangez"].rank(method="first"), 5, labels=False)
    out["rangez_quintile_ex_pct_alloffsets"] = (R.groupby("rq")["ex"].agg(["mean", "count"]) * [100, 1]).round(2)
    out["rangez_q_bounds"] = R.groupby("rq")["rangez"].agg(["min", "max"]).round(2)
    # per window slope of rangez (grid offset 0)
    G = R[R["pos"] % 3 == 0]
    pw = []
    for w, d in G.groupby("window"):
        if len(d) < 8: continue
        sl = stats.linregress(d["rangez"], d["ex"])
        pw.append({"window": w, "n": len(d), "slope": round(sl.slope, 4), "t": round(sl.slope / sl.stderr, 2)})
    out["rangez_by_window_grid0"] = pd.DataFrame(pw)
    pc = []
    for cn, d in G.groupby("coin"):
        if len(d) < 8: continue
        sl = stats.linregress(d["rangez"], d["ex"])
        pc.append({"coin": cn, "n": len(d), "slope": round(sl.slope, 4), "t": round(sl.slope / sl.stderr, 2)})
    out["rangez_by_coin_grid0"] = pd.DataFrame(pc)
    # wide range split by close location (grid0)
    G = G.copy()
    G["wide"] = G["rangez"] > G["rangez"].median()
    G["lowclose"] = G["clv"] < 0.5
    G["up"] = G["ret1z"] > 0
    out["wide_x_lowclose"] = (G.groupby(["wide", "lowclose"])["ex"].agg(["mean", "count"]) * [100, 1]).round(2)
    out["wide_x_updown"] = (G.groupby(["wide", "up"])["ex"].agg(["mean", "count"]) * [100, 1]).round(2)
    # graded by rangez, day-clustered t (grid0)
    G["tsd"] = pd.to_datetime(G["timestamp"]).dt.floor("D")
    sl = stats.linregress(G["rangez"], G["ex"])
    out["grid0_rangez_slope"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(G)}"
    # book: daily returns on regime days, top/bottom days features
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = [x for x in allb if x["coin"].iloc[0] == coin and x["window"].iloc[0] == w][0]
            bb = b.copy(); bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            d = d.copy(); d["day"] = pd.to_datetime(d["day"])
            d = d.merge(bb[["day", "rangez", "inreg", "postRebalance_current_allocation"]], on="day", how="left")
            d["rangez_prev"] = d["rangez"].shift(1)
            d["inreg_prev"] = d["inreg"].shift(1)
            d["coin"] = coin
            D.append(d)
    D = pd.concat(D)
    Dr = D[D["inreg_prev"] == True].dropna(subset=["book_return", "rangez_prev"])
    Dr["bq"] = pd.qcut(Dr["rangez_prev"].rank(method="first"), 5, labels=False)
    out["book_ret_bps_by_prev_rangez_q"] = (Dr.groupby("bq")["book_return"].agg(["mean", "count"]) * [1e4, 1]).round(2)
    return out
