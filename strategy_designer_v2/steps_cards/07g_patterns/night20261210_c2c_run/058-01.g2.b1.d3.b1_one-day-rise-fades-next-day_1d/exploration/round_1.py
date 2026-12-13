def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                               "r1": r, "sd": sd,
                               "z1": r / sd,
                               "z3": (c / c.shift(3) - 1) / (sd * np.sqrt(3)),
                               "z5": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                               "z10": (c / c.shift(10) - 1) / (sd * np.sqrt(10)),
                               "dd20": c / c.rolling(20, min_periods=10).max() - 1,
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "alloc": b["postRebalance_current_allocation"].astype(float)})
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    drift = {h: A[A["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in (1, 3, 5, 10)}
    for h in (1, 3, 5, 10):
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(drift[h])
    F = A[A["reg"] == "falling_agitated"].copy()
    out["n falling agitated bars by coin"] = F.groupby("coin").size()
    res = []
    for sig in ("z1", "z3", "z5", "z10", "dd20"):
        for h in (1, 3, 5, 10):
            S = F[(F["pos"] % h == 0)].dropna(subset=[sig, f"x{h}"])
            if len(S) < 30: continue
            S = S.copy()
            S["q"] = pd.qcut(S[sig], 5, labels=False, duplicates="drop")
            g = S.groupby("q")[f"x{h}"]
            m = g.mean(); n = g.size(); s = g.std()
            rho = stats.spearmanr(S[sig], S[f"x{h}"]).correlation
            res.append({"sig": sig, "h": h, "n": len(S), "rho": round(rho, 3),
                        "q0": round(m.iloc[0]*100, 2), "q2": round(m.iloc[2]*100, 2), "q4": round(m.iloc[-1]*100, 2),
                        "t_q0": round(m.iloc[0]/(s.iloc[0]/np.sqrt(n.iloc[0])), 2),
                        "t_q4": round(m.iloc[-1]/(s.iloc[-1]/np.sqrt(n.iloc[-1])), 2)})
    out["quintiles of signal vs excess fwd return (pct), falling agitated"] = pd.DataFrame(res)
    S = F.dropna(subset=["x1"])
    out["weekday excess next-day (pct)"] = S.groupby("wd")["x1"].agg(["mean", "count"]).assign(mean=lambda d: d["mean"]*100)
    # regimes overall next 5d
    S5 = A[A["pos"] % 5 == 0].dropna(subset=["x5"])
    out["excess 5d by regime"] = S5.groupby("reg")["x5"].agg(["mean", "count", "std"]).assign(t=lambda d: d["mean"]/(d["std"]/np.sqrt(d["count"])))
    # book's gains: position vs next day return
    F["g"] = F["alloc"] * F["f1"]
    out["book gain by z1 quintile (bps)"] = F.dropna(subset=["z1", "g"]).groupby(pd.qcut(F["z1"], 5, labels=False, duplicates="drop"))["g"].mean() * 1e4
    return out
