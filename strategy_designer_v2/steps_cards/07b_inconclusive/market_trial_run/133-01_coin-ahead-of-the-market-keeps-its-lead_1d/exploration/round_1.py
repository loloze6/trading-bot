def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lc = np.log(b["close"].astype(float).values)
            mr = b["market_return"].astype(float).fillna(0).values
            cmr = np.concatenate([[0], np.cumsum(mr)])
            n = len(b)
            f = b["forecast"].astype(float).values
            raw = b["debug_info.components.lead20.last_history_value"].astype(float).values
            for t in range(n):
                r = {"coin": coin, "w": w, "t": t, "f": f[t], "raw": raw[t],
                     "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                     "day": str(b["timestamp"].iloc[t])[:10]}
                for h in (1, 5, 10, 20, 40):
                    if t + h < n:
                        r[f"rel{h}"] = (lc[t+h]-lc[t]) - (cmr[t+h+1]-cmr[t+1])
                        r[f"ret{h}"] = lc[t+h]-lc[t]
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    def slope_t(sub, y):
        s = sub.dropna(subset=["f", y])
        if len(s) < 30: return (np.nan, np.nan, len(s))
        yy = s[y] - s.groupby("coin")[y].transform("mean")
        x = s["f"]
        b_ = np.cov(x, yy)[0,1]/np.var(x, ddof=1)
        e = yy - b_*x - (yy.mean()-b_*x.mean())
        xc = x - x.mean()
        g = (xc*e).groupby(s["day"]).sum()
        se = np.sqrt((g**2).sum())/ (xc**2).sum()
        return (b_, b_/se, len(s))
    # horizons
    hz = []
    for h in (1, 5, 10, 20, 40):
        s = d[d["t"] % h == 0]
        b_, t_, n_ = slope_t(s, f"rel{h}")
        sm = (np.sign(s["f"])*(s[f"rel{h}"]-s.groupby("coin")[f"rel{h}"].transform("mean"))).mean()
        hz.append({"h": h, "slope": b_, "t": t_, "n": n_, "signmean": sm})
    out["by_horizon_rel"] = pd.DataFrame(hz)
    s5 = d[d["t"] % 5 == 0].copy()
    s5["dm"] = s5["rel5"] - s5.groupby("coin")["rel5"].transform("mean")
    s5["sd"] = s5["dm"]*np.sign(s5["f"])
    out["by_coin"] = pd.DataFrame({c: dict(zip(["slope","t","n"], slope_t(g, "rel5"))) for c, g in s5.groupby("coin")}).T
    out["by_window"] = pd.DataFrame({c: dict(zip(["slope","t","n"], slope_t(g, "rel5"))) for c, g in s5.groupby("w")}).T
    out["by_trend"] = pd.DataFrame({c: dict(zip(["slope","t","n"], slope_t(g, "rel5"))) for c, g in s5.groupby("trend")}).T
    out["by_agit"] = pd.DataFrame({c: dict(zip(["slope","t","n"], slope_t(g, "rel5"))) for c, g in s5.groupby("agit")}).T
    s5["side"] = np.where(s5["f"] > 0, "lead", "lag")
    out["by_side_mean"] = s5.groupby("side")["sd"].agg(["mean","std","count"])
    s5["q"] = pd.qcut(s5["f"], 5, labels=False, duplicates="drop")
    out["by_forecast_quintile"] = s5.groupby("q").agg(f=("f","mean"), rel5dm=("dm","mean"), n=("dm","count"))
    s20 = d[d["t"] % 20 == 0].copy()
    s20["dm"] = s20["rel20"] - s20.groupby("coin")["rel20"].transform("mean")
    s20["q"] = pd.qcut(s20["f"], 5, labels=False, duplicates="drop")
    out["q_20day"] = s20.groupby("q").agg(f=("f","mean"), rel20dm=("dm","mean"), n=("dm","count"))
    return out
