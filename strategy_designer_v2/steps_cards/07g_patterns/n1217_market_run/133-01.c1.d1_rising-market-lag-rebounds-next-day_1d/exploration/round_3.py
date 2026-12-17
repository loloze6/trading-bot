def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            gap = lr - mr
            scale = gap.abs().rolling(60, min_periods=20).mean().shift(1)
            oscale = lr.abs().rolling(60, min_periods=20).mean().shift(1)
            n = len(b)
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.strftime("%Y-%m-%d"),
                                      "trend": b["regime_trend"], "agit": b["regime_agitation"],
                                      "z": gap / scale, "oz": lr / oscale, "mr": mr, "lr": lr,
                                      "fwd1": fwd1}))
    P = pd.concat(rows, ignore_index=True)
    P["xfwd1"] = P["fwd1"] - P.groupby("coin")["fwd1"].transform("mean")
    P = P.dropna(subset=["z", "oz", "xfwd1"])

    def summ(g, col="xfwd1"):
        if len(g) < 10:
            return pd.Series({"n": len(g), "days": 0, "mean%": np.nan, "t": np.nan})
        d = g.groupby("day")[col].sum()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(d), "mean%": 100 * g[col].mean(), "t": t})

    out = {}
    A = P[P.agit == "agitated"].copy()
    A["lagbig"] = np.where(A.z <= -1, "lag>=1", np.where(A.z < 0, "lag<1", "ahead"))
    A["owndown"] = np.where(A.oz <= -1, "own fall>=1", np.where(A.oz < 0, "own fall<1", "own up"))
    out["agit_lag_x_own"] = A.groupby(["lagbig", "owndown"]).apply(summ)
    A["mktdir"] = np.where(A.mr < 0, "mkt down", "mkt up")
    out["agit_biglag_by_mktdir"] = A[A.z <= -1].groupby("mktdir").apply(summ)
    out["agit_biglag_by_coin"] = A[A.z <= -1].groupby("coin").apply(summ)
    out["calm_biglag"] = P[(P.agit == "calm") & (P.z <= -1)].groupby("trend").apply(summ)
    return out
