def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 10: continue
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l).replace(0, np.nan)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "clv": (2*c - h - l) / rng,
                "body": (c - o) / rng,
                "rngpct": (h - l) / c,
                "ret1": c / c.shift(1) - 1,
                "ret5": c / c.shift(5) - 1,
                "ret20": c / c.shift(20) - 1,
                "volr": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "rngr": (h - l) / (h - l).rolling(20, min_periods=10).mean(),
                "f1": c.shift(-1) / c - 1,
                "f2": c.shift(-2) / c - 1,
                "f3": c.shift(-3) / c - 1,
                "f5": c.shift(-5) / c - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                "alloc": b["postRebalance_current_allocation"],
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon on grid
    for hh in [1, 2, 3, 5]:
        g = A[A["pos"] % hh == 0]
        d = g.groupby("coin")[f"f{hh}"].mean()
        A[f"x{hh}"] = A[f"f{hh}"] - A["coin"].map(d)
        A[f"g{hh}"] = (A["pos"] % hh == 0)
    R = A[A["reg"] == "choppy_agitated"].copy()
    out = {}
    out["regime counts"] = A["reg"].value_counts()

    def summ(df, hh, by):
        s = df[df[f"g{hh}"]].dropna(subset=[f"x{hh}"])
        def f(x):
            v = x[f"x{hh}"]
            return pd.Series({"n": len(v), "mean%": 100*v.mean(),
                              "t": v.mean()/(v.std(ddof=1)/np.sqrt(len(v))) if len(v) > 2 else np.nan})
        return s.groupby(by).apply(f)

    R["clvq"] = pd.cut(R["clv"], [-1.01, -0.6, -0.2, 0.2, 0.6, 1.01], labels=["q1low","q2","q3","q4","q5high"])
    for hh in [1, 2, 3, 5]:
        out[f"CA clv bins x{hh}"] = summ(R, hh, "clvq")
    # same in choppy calm for comparison
    C = A[A["reg"] == "choppy_calm"].copy()
    C["clvq"] = pd.cut(C["clv"], [-1.01, -0.6, -0.2, 0.2, 0.6, 1.01], labels=["q1low","q2","q3","q4","q5high"])
    out["choppy calm clv bins x1"] = summ(C, 1, "clvq")
    # interactions within high closes
    H = R[R["clv"] > 0.2].copy()
    H["upday"] = np.where(H["ret1"] > 0, "up", "down")
    out["CA highclose by up/down day x1"] = summ(H, 1, "upday")
    out["CA highclose by up/down day x2"] = summ(H, 2, "upday")
    H["rq"] = pd.qcut(H["ret1"], 3, labels=["r_low","r_mid","r_high"])
    out["CA highclose by ret1 tercile x1"] = summ(H, 1, "rq")
    H["vq"] = pd.qcut(H["volr"], 3, labels=["v_low","v_mid","v_high"])
    out["CA highclose by volume ratio x1"] = summ(H, 1, "vq")
    H["wq"] = pd.qcut(H["rngr"], 3, labels=["w_low","w_mid","w_high"])
    out["CA highclose by range width x1"] = summ(H, 1, "wq")
    H["r20"] = pd.qcut(H["ret20"], 3, labels=["m_low","m_mid","m_high"])
    out["CA highclose by 20d ret x1"] = summ(H, 1, "r20")
    out["CA highclose by 20d ret x3"] = summ(H, 3, "r20")
    # all CA bars by ret1 terciles, ret5 terciles (general patterns)
    R["r1q"] = pd.qcut(R["ret1"], 5, labels=["a1","a2","a3","a4","a5"])
    out["CA all by ret1 quintile x1"] = summ(R, 1, "r1q")
    out["CA all by ret1 quintile x3"] = summ(R, 3, "r1q")
    R["r5q"] = pd.qcut(R["ret5"], 5, labels=["b1","b2","b3","b4","b5"])
    out["CA all by ret5 quintile x3"] = summ(R, 3, "r5q")
    R["vq"] = pd.qcut(R["volr"], 5, labels=["v1","v2","v3","v4","v5"])
    out["CA all by volume ratio x1"] = summ(R, 1, "vq")
    out["CA all by weekday x1"] = summ(R, 1, "wd")
    out["CA all by year x1"] = summ(R, 1, "yr")
    out["CA highclose by year x1"] = summ(H, 1, "yr")
    out["CA by coin x1 highclose"] = summ(H, 1, "coin")
    # book daily returns in regime
    act = R[R["alloc"] != 0]
    act = act.assign(pnl=act["alloc"] * act["f1"])
    out["book coin-day pnl by weekday (bps)"] = act.groupby("wd")["pnl"].agg(["count", lambda x: 1e4*x.mean()])
    out["book pnl by ret1 sign"] = act.groupby(np.where(act["ret1"] > 0, "up", "down"))["pnl"].agg(["count", lambda x: 1e4*x.mean()])
    return out
