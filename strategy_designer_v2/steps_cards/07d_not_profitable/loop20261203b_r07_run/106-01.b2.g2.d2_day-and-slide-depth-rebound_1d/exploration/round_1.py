def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            usual = r1.abs().rolling(20, min_periods=10).mean()
            dayz = (-r1 / usual)
            r10 = c.shift(1) / c.shift(11) - 1
            usual10 = usual * np.sqrt(10)
            slidez = -r10 / usual10
            hi = b["high"].astype(float).rolling(20, min_periods=10).max()
            lo = b["low"].astype(float).rolling(20, min_periods=10).min()
            rngpos = (c - lo) / (hi - lo)
            r5 = c.shift(-5) / c - 1
            r10f = c.shift(-10) / c - 1
            r20 = c / c.shift(20) - 1
            vol5 = r1.rolling(5).std() / r1.rolling(60, min_periods=20).std()
            inreg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            pos = np.arange(len(b))
            df = pd.DataFrame({"coin": coin, "w": w, "pos": pos, "r1": r1, "dayz": dayz, "slidez": slidez,
                               "rng": rngpos, "r5": r5, "r10f": r10f, "r20": r20, "vol5": vol5,
                               "fc": b["forecast"].astype(float), "alloc": b["postRebalance_current_allocation"].astype(float),
                               "inreg": inreg, "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "ma200": c / c.rolling(200, min_periods=50).mean() - 1})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin, non-overlapping 5-bar
    g5 = A[A.pos % 5 == 0]
    drift5 = g5.groupby("coin").r5.mean()
    A["x5"] = A.r5 - A.coin.map(drift5)
    g10 = A[A.pos % 10 == 0]
    drift10 = g10.groupby("coin").r10f.mean()
    A["x10"] = A.r10f - A.coin.map(drift10)
    R = A[A.inreg]
    G = R[R.pos % 5 == 0].copy()
    out["regime bars, grid5, n"] = len(G)
    def summ(df, col="x5"):
        s = df.groupby("grp")[col].agg(["count", "mean", "std"])
        s["t"] = s["mean"] / (s["std"] / np.sqrt(s["count"]))
        return s
    G["down"] = G.r1 < 0
    G["grp"] = np.where(~G.down, "up", pd.qcut(G.fc.where(G.down), 3, labels=False, duplicates="drop").astype(str))
    out["x5 by forecast tercile (down days) vs up"] = summ(G)
    D = G[G.down].copy()
    D["grp"] = pd.qcut(D.dayz, 3, labels=["small", "mid", "big"])
    out["down: x5 by day fall z"] = summ(D)
    D["grp"] = pd.qcut(D.slidez, 3, labels=["rise", "mid", "deepslide"])
    out["down: x5 by 10d slide z"] = summ(D)
    D["grp"] = pd.qcut(D.rng, 3, labels=["low", "mid", "high"])
    out["down: x5 by range position"] = summ(D)
    D["grp"] = pd.qcut(D.ma200, 3, labels=["below", "near", "above"])
    out["down: x5 by dist to 200d mean"] = summ(D)
    U = G[~G.down].copy()
    U["grp"] = pd.qcut(U.rng, 3, labels=["low", "mid", "high"])
    out["up: x5 by range position"] = summ(U)
    G10 = R[R.pos % 10 == 0].copy()
    G10["grp"] = np.where(G10.r1 >= 0, "up", pd.qcut(G10.fc.where(G10.r1 < 0), 3, labels=False, duplicates="drop").astype(str))
    out["x10 by fc tercile grid10"] = summ(G10, "x10")
    # book in regime: alloc bins and next-day coin return
    R2 = R.copy()
    R2["nxt"] = A.groupby(["coin", "w"]).r1.shift(-1).loc[R.index]
    R2["grp"] = pd.cut(R2.alloc, [-0.01, 0.01, 0.5, 1, 1.5, 3])
    s = R2.groupby("grp").nxt.agg(["count", "mean"])
    out["next-day coin ret by allocation"] = s
    out["share fc>0 regime bars"] = float((R.fc > 0).mean())
    out["share alloc>0.01 regime bars"] = float((R.alloc > 0.01).mean())
    # by year down-day x5
    D["grp"] = D.year
    out["down x5 by year"] = summ(D)
    D["grp"] = D.coin
    out["down x5 by coin"] = summ(D)
    return out
