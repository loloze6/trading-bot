def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            gap = lr - mr
            z = (gap - gap.rolling(60, min_periods=20).mean()) / gap.rolling(60, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": b["timestamp"], "ret1": c.shift(-1) / c - 1,
                "own": c / c.shift(1) - 1, "mr": mr, "gap": gap, "z": z,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "prev": b["previous_allocation"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    cm = d.groupby("coin")["ret1"].mean()
    d["ex1"] = d["ret1"] - d["coin"].map(cm)

    def summ(g, col="ex1"):
        g = g.dropna(subset=[col])
        if len(g) < 5: return pd.Series({"n": len(g)})
        dn = g.groupby("day")[col].count()
        m = g[col].sum() / dn.sum()
        dev = g.groupby("day")[col].apply(lambda x: (x - m).sum())
        se = np.sqrt((dev**2).sum()) / dn.sum()
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_%": 100*m, "t": m/se, "raw_%": 100*g["ret1"].mean()})

    d["mkt"] = np.where(d["mr"] > 0, "up", "down")
    d["zb"] = pd.cut(d["z"], [-99, -1.5, -1, -0.5, 0, 0.5, 1, 99])
    out["mkt down: excess by z bin"] = d[d.mkt == "down"].groupby("zb").apply(summ)
    out["mkt up: excess by z bin"] = d[d.mkt == "up"].groupby("zb").apply(summ)
    d["mrb"] = pd.qcut(d["mr"], 5, labels=["mr q1 lowest", "q2", "q3", "q4", "q5 highest"])
    lag = d[d.gap < 0]
    out["lag days by market move quintile"] = lag.groupby("mrb").apply(summ)
    out["all days by market move quintile"] = d.groupby("mrb").apply(summ)
    out["lag z<-1 by market quintile"] = d[d.z < -1].groupby("mrb").apply(summ)
    out["rising trend: z bin"] = d[d.trend == "rising"].groupby("zb").apply(summ)
    # book gain before costs, lag days split by market sign
    d["gain"] = d["alloc"] * d["ret1"]
    d["turn"] = (d["alloc"] - d["prev"]).abs()
    out["book gain/turnover by mkt sign (bps)"] = d.groupby("mkt")[["gain", "turn"]].mean().assign(gain=lambda x: x.gain*1e4, cost_bps=lambda x: x.turn*34)
    # hypothetical daily book: alloc only on mkt down days, measure sharpe & calmar before/after costs
    res = {}
    for name, mask in [("all", np.ones(len(d), bool)), ("mkt down only", (d.mkt == "down").values),
                       ("mkt down & lag z<-0.5", ((d.mkt == "down") & (d.z < -0.5)).values)]:
        a = np.where(mask, d["alloc"], 0.0)
        tmp = d.assign(a=a)
        tmp["a_prev"] = tmp.groupby(["coin", "win"])["a"].shift(1).fillna(0)
        tmp["net"] = tmp["a"] * tmp["ret1"].fillna(0) - (tmp["a"] - tmp["a_prev"]).abs() * 0.0034
        tmp["wn"] = tmp["win"].str[1:].astype(int)
        bk = tmp.groupby(["wn", "day"])["net"].mean().reset_index().sort_values(["wn", "day"])
        r = bk["net"]
        v = (1 + r).cumprod(); dd = (v / v.cummax() - 1).min()
        yr = v.iloc[-1] ** (365 / len(r)) - 1
        res[name] = {"sharpe": r.mean()/r.std()*np.sqrt(365), "yearly_%": 100*yr, "maxdd_%": 100*dd, "calmar": yr/abs(dd), "in_pos": (a != 0).mean()}
    hold = d.copy(); hold["wn"] = hold["win"].str[1:].astype(int)
    hb = hold.groupby(["wn", "day"])["ret1"].mean().dropna()
    res["hold"] = {"sharpe": hb.mean()/hb.std()*np.sqrt(365)}
    out["sim books (net 0.34% turnover)"] = pd.DataFrame(res).T
    return out
