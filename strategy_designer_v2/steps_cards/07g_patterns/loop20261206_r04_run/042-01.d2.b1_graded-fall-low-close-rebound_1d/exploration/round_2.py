def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            rng = (h - l) / c
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "fwd1": c.shift(-1) / c - 1,
                "fwd2": c.shift(-2) / c - 1,
                "fwd3": c.shift(-3) / c - 1,
                "r1z": r1 / sd20,
                "loc": (c - l) / (h - l).replace(0, np.nan),
                "rangez": rng / sd20,
                "rangerel": rng / rng.rolling(20, min_periods=15).mean(),
                "bodyz": ((c - o) / o) / sd20,
                "sd20": sd20,
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "pos": b["postRebalance_current_allocation"],
            })
            n = len(df)
            df["pos_in_win"] = np.arange(n)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    drift = A.groupby("coin")["fwd1"].mean()
    A["ex1"] = A["fwd1"] - A["coin"].map(drift)
    for h in [2, 3]:
        # non-overlapping grid
        A["g%d" % h] = (A["pos_in_win"] % h == 0)
        dr = A[A["g%d" % h]].groupby("coin")["fwd%d" % h].mean()
        A["ex%d" % h] = A["fwd%d" % h] - A["coin"].map(dr)
    out = {}

    def ct(d, y="ex1"):
        d = d.dropna(subset=[y])
        if len(d) < 5: return pd.Series({"mean": np.nan, "tday": np.nan, "n": len(d), "days": 0})
        s = d.groupby("day")[y].sum(); k = d.groupby("day")[y].count()
        m = d[y].mean()
        dev = (d[y] - m).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(d)
        return pd.Series({"mean": m, "tday": m / se if se > 0 else np.nan, "n": len(d), "days": d["day"].nunique()})

    F = A[A["reg"] == "falling agitated"].copy()
    # graded fall, all down days (no loc filter) vs loc<0.5
    F["r1zq"] = pd.qcut(F["r1z"].rank(method="first"), 5, labels=False)
    out["FA r1z quintile x loc half"] = F.groupby(["r1zq", F["loc"] < 0.5]).apply(ct).unstack(0) if False else \
        F.dropna(subset=["loc"]).groupby([F["r1zq"], (F["loc"] < 0.5).rename("lowhalf")]).apply(ct)
    # r1z quintile in each regime (same cut points from FA)
    cuts = F["r1z"].quantile([0.2]).values[0]
    A["bigfall"] = A["r1z"] <= cuts
    out["bigfall (r1z<=FA q20) by regime"] = A[A["bigfall"]].groupby("reg").apply(ct)
    # robustness of bigfall in FA: by coin, window, and horizon
    Bf = F[F["r1z"] <= cuts]
    out["FA bigfall by coin"] = Bf.groupby("coin").apply(ct)
    out["FA bigfall by window"] = Bf.groupby("win").apply(ct)
    out["FA bigfall 2d,3d grid"] = pd.DataFrame({
        "2d": ct(Bf[Bf["g2"]], "ex2"), "3d": ct(Bf[Bf["g3"]], "ex3"), "1d": ct(Bf)})
    # graded within down days: deciles of r1z for down days in FA
    D = F[F["r1z"] < 0].copy()
    D["q"] = pd.qcut(D["r1z"].rank(method="first"), 4, labels=False)
    out["FA down days r1z quartiles"] = D.groupby("q").apply(ct).join(D.groupby("q")["r1z"].mean().rename("r1zmean"))
    # narrow range pattern
    F["rq"] = pd.qcut(F["rangez"].rank(method="first"), 5, labels=False)
    out["FA rangez quintile x down day"] = F.dropna(subset=["rangez"]).groupby([F["rq"], (F["r1z"] < 0).rename("down")]).apply(ct)
    Nr = F[F["rq"] == 0]
    out["FA narrow by coin"] = Nr.groupby("coin").apply(ct)
    out["FA narrow by window"] = Nr.groupby("win").apply(ct)
    A["rqall"] = A["rangez"] <= F["rangez"].quantile(0.2)
    out["narrow (FA q20 cut) by regime"] = A[A["rqall"]].groupby("reg").apply(ct)
    # weekday Friday robustness by window
    F["wd"] = F["ts"].dt.weekday
    out["FA Fri by window"] = F[F["wd"] == 4].groupby("win").apply(ct)
    # book: trades summary
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin, win=w))
    if tr:
        T = pd.concat(tr)
        T["dur_d"] = T["duration_minutes"] / 1440
        out["trades"] = pd.Series({"n": len(T), "mean_net": T["net_profit_loss_percent"].mean(),
                                   "mean_gross": T["profit_loss_percent"].mean(),
                                   "median_dur_d": T["dur_d"].median(), "share_win": (T["net_profit_loss_percent"] > 0).mean()})
    return out
