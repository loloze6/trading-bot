def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            o, h, l, c, v = [b[k].astype(float) for k in ("open", "high", "low", "close", "volume")]
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            rng = (h - l).replace(0, np.nan)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                               "r1": r, "sd": sd, "z1": r / sd,
                               "clv": (c - l) / rng,                      # close location 0 low .. 1 high
                               "upwick": (h - np.maximum(o, c)) / (sd * c.shift(1)),
                               "rngz": (h - l) / (sd * c.shift(1)),
                               "volz": np.log(v / v.rolling(20, min_periods=10).median()),
                               "hi_dist": (c / h.rolling(10, min_periods=5).max() - 1) / sd,
                               "z5": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                               "alloc": b["postRebalance_current_allocation"].astype(float)})
            for hh in (1, 3, 5):
                df[f"f{hh}"] = c.shift(-hh) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for hh in (1, 3, 5):
        d = A[A["pos"] % hh == 0].groupby("coin")[f"f{hh}"].mean()
        A[f"x{hh}"] = A[f"f{hh}"] - A["coin"].map(d)
    F = A[A["reg"] == "falling_agitated"].copy()
    F["upwick_up"] = np.where(F["r1"] > 0, F["upwick"], np.nan)
    F["clv_up_day"] = np.where(F["r1"] > 0, 1 - F["clv"], np.nan)   # up day closing far from its high
    F["volz_up"] = np.where(F["r1"] > 0, F["volz"], np.nan)
    res = []
    for sig in ("clv", "upwick", "upwick_up", "clv_up_day", "rngz", "volz", "volz_up", "hi_dist", "z5"):
        for hh in (1, 3, 5):
            S = F[F["pos"] % hh == 0].dropna(subset=[sig, f"x{hh}"]).copy()
            if len(S) < 25: continue
            S["q"] = pd.qcut(S[sig].rank(method="first"), 3, labels=False)
            g = S.groupby("q")[f"x{hh}"]
            m, n, s = g.mean(), g.size(), g.std()
            rho, p = stats.spearmanr(S[sig], S[f"x{hh}"])
            res.append({"sig": sig, "h": hh, "n": len(S), "rho": round(rho, 3), "p": round(p, 3),
                        "lo": round(m.iloc[0]*100, 2), "mid": round(m.iloc[1]*100, 2), "hi": round(m.iloc[2]*100, 2),
                        "t_lo": round(m.iloc[0]/(s.iloc[0]/np.sqrt(n.iloc[0])), 2),
                        "t_hi": round(m.iloc[2]/(s.iloc[2]/np.sqrt(n.iloc[2])), 2)})
    out["terciles signal vs excess fwd (pct), falling agitated"] = pd.DataFrame(res)
    S = F.dropna(subset=["x1"])
    out["share of falling agitated next-day excess > 0, mean pct, t"] = pd.Series({
        "share_up": (S["x1"] > 0).mean(), "mean": S["x1"].mean()*100,
        "t": S["x1"].mean()/(S["x1"].std()/np.sqrt(len(S))), "n": len(S)})
    out["by coin next-day excess (pct)"] = S.groupby("coin")["x1"].agg(["mean", "count"]).assign(mean=lambda d: d["mean"]*100)
    out["by year next-day excess (pct)"] = S.assign(y=S["win"]).groupby("win")["x1"].agg(["mean", "count"]).assign(mean=lambda d: d["mean"]*100)
    return out
