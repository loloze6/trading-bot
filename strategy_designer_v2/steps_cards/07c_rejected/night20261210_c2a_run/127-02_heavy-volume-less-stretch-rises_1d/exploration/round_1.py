def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            vr = v / v.shift(1).rolling(30).mean()
            sma = c.rolling(20).mean()
            s20 = c.pct_change().rolling(20).std()
            d = (c - sma) / sma / s20
            r20 = c / c.shift(20) - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "vr": vr.values, "d": d.values, "r20": r20.values,
                               "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values})
            for h in (1, 3, 5, 10, 20):
                df[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in (1, 3, 5, 10, 20):
        g = A[A.pos % h == 0].copy()
        mean_all = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(mean_all)
        R = g[(g.trend == "rising")].dropna(subset=["ex", "vr", "d"])
        R["heavy"] = R.vr > 1
        R["dq"] = pd.qcut(R.d, 4, labels=["q1low", "q2", "q3", "q4high"])
        for (hv, q), s in R.groupby(["heavy", "dq"], observed=True):
            t = s.ex.mean() / (s.ex.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan
            res.append({"h": h, "heavy": hv, "stretch": q, "n": len(s), "ex_mean%": 100 * s.ex.mean(), "t": t})
        H = R[R.heavy]
        sl = stats.linregress(H.d.clip(lower=0), H.ex)
        out[f"slope_ex_on_d_heavy_h{h}"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(H)}"
        sl2 = stats.linregress(np.log(H.vr), H.ex)
        out[f"slope_ex_on_logvr_heavy_h{h}"] = f"slope {sl2.slope:.5f} t {sl2.slope/sl2.stderr:.2f}"
    out["table"] = pd.DataFrame(res).round(3)
    # h=5 rising heavy by agitation and stretch half, and by coin
    g = A[A.pos % 5 == 0].copy()
    g["ex"] = g.f5 - g["coin"].map(g.groupby("coin").f5.mean())
    R = g[(g.trend == "rising")].dropna(subset=["ex", "vr", "d"])
    R["hi_d"] = R.d > R.d.median()
    R["heavy"] = R.vr > 1
    out["h5_by_agit"] = R.groupby(["agit", "heavy", "hi_d"]).ex.agg(["count", "mean"]).round(4)
    out["h5_heavy_by_coin"] = R[R.heavy].groupby(["coin", "hi_d"]).ex.agg(["count", "mean"]).unstack().round(4)
    out["h5_heavy_by_year"] = R[R.heavy].groupby(["year", "hi_d"]).ex.agg(["count", "mean"]).unstack().round(4)
    return out
