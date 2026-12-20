def explore(data):
    import numpy as np, pandas as pd
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            d = pd.DataFrame({
                "ts": pd.to_datetime(b["timestamp"]),
                "ret1": c / c.shift(1) - 1,
                "vr": v / v.shift(1).rolling(30).mean(),
                "fwd6": c.shift(-6) / c - 1,
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            d["vol30"] = d["ret1"].rolling(30).std()
            d["pos"] = np.arange(len(d)) % 6
            d["coin"] = coin; d["win"] = w
            frames.append(d)
    A = pd.concat(frames)
    # drift / usual per coin on grid 0
    g0 = A[A["pos"] == 0]
    drift = g0.groupby("coin")["fwd6"].mean(); usual = g0.groupby("coin")["fwd6"].std()
    A["ex"] = A["fwd6"] - A["coin"].map(drift)
    A["str"] = A["ex"] / A["coin"].map(usual)
    A = A.dropna(subset=["ex", "ret1", "vr", "clv", "vol30"])
    A["day"] = A["ts"].dt.floor("D"); A["hour"] = A["ts"].dt.hour
    A["lvr"] = np.log(A["vr"]); A["up"] = A["ret1"] > 0
    A["r1z"] = A["ret1"] / A["vol30"]

    def mstat(x):
        n = len(x)
        if n < 20: return pd.Series({"n": n})
        m = x["ex"].mean(); s = x.assign(dv=x["ex"] - m).groupby("day")["dv"].sum()
        se = np.sqrt((s ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * m, "t": m / se, "days": s.size, "strength": x["str"].mean()})

    def slope(x, col):
        xx = x[col] - x[col].mean(); y = x["ex"] - x["ex"].mean()
        beta = (xx * y).sum() / (xx ** 2).sum()
        res = y - beta * xx
        s = (xx * res).to_frame("u").assign(day=x["day"].values).groupby("day")["u"].sum()
        se = np.sqrt((s ** 2).sum()) / (xx ** 2).sum()
        return beta, beta / se

    out = {}
    rows = []
    for k in range(6):
        G = A[A["pos"] == k]
        U = G[G["up"]]; H = U[U["vr"] >= 1.5]
        b1, t1 = slope(U, "lvr"); b2, t2 = slope(H, "clv"); b3, t3 = slope(G, "lvr")
        light = U[U["vr"] < U["vr"].quantile(0.25)]
        ml = mstat(light); mh = mstat(H)
        hi = H[H["clv"] >= 0.5]; mhi = mstat(hi)
        rows.append({"offset": k, "up: slope lvr t": t1, "all: slope lvr t": t3,
                     "heavy up: slope clv t": t2, "light up mean%": ml["mean%"], "light up t": ml["t"],
                     "heavy up mean%": mh["mean%"], "heavy up t": mh["t"],
                     "heavy up clv>=.5 mean%": mhi["mean%"], "heavy up clv>=.5 t": mhi["t"], "n heavy hi": mhi["n"]})
    out["by grid offset"] = pd.DataFrame(rows)
    G = A[A["pos"] == 0]
    U = G[G["up"]]
    U = U.assign(q=pd.qcut(U["vr"], 4, labels=False))
    out["grid0 up: vr quartile by window-half"] = U.groupby([U["win"].str[1:].astype(int) > 9, "q"]).apply(mstat)
    H = U[U["vr"] >= 1.5].copy()
    H["cq"] = pd.qcut(H["clv"], 3, labels=False)
    H["late"] = H["win"].str[1:].astype(int) > 9
    out["grid0 heavy up: clv tercile by half"] = H.groupby(["late", "cq"]).apply(mstat)
    # heavy-volume bars with strong close vs weak close, both up and down: close location graded
    HV = G[G["vr"] >= 1.5]
    out["grid0 heavy all: clv quintile"] = HV.groupby(pd.qcut(HV["clv"], 5, labels=False)).apply(mstat)
    out["grid0 heavy up: clv tercile by trend"] = H.groupby(["trend", "cq"]).apply(mstat)
    return out
