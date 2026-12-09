def explore(data):
    import numpy as np, pandas as pd
    out = {}
    daily = []; grid3 = []; grid10 = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(b)
            hi = b["high"].values; lo = b["low"].values; op = b["open"].values
            r1 = pd.Series(c).pct_change().values
            r3p = pd.Series(c).pct_change(3).values
            vol = pd.Series(r1).rolling(60, min_periods=20).std().values
            ts = pd.to_datetime(b["timestamp"])
            rng = (hi - lo) / c
            clpos = np.where(hi > lo, (c - lo) / np.where(hi > lo, hi - lo, 1), np.nan)
            for t in range(n - 1):
                daily.append(dict(coin=coin, w=w, trend=b["regime_trend"].iat[t], agit=b["regime_agitation"].iat[t],
                                  r=c[t+1]/c[t]-1, prev=r1[t], prevz=r1[t]/vol[t] if vol[t] > 0 else np.nan,
                                  clpos=clpos[t], day=ts.iat[t].normalize(), yr=ts.iat[t].year))
            for t in range(0, n - 3, 3):
                grid3.append(dict(coin=coin, w=w, trend=b["regime_trend"].iat[t], agit=b["regime_agitation"].iat[t],
                                  fwd=c[t+3]/c[t]-1, prevz=r1[t]/vol[t] if vol[t] > 0 else np.nan,
                                  p3z=r3p[t]/(vol[t]*np.sqrt(3)) if vol[t] > 0 else np.nan, day=ts.iat[t].normalize()))
    d = pd.DataFrame(daily)
    d["ex"] = d["r"] - d.groupby("coin")["r"].transform("mean")
    def clt(x):
        s = x.groupby("day")["ex"].sum()
        nd = len(s); 
        mu = x["ex"].mean()
        se = np.sqrt(((s - x.groupby("day").size()*mu)**2).sum()) / len(x) if len(x) > 1 else np.nan
        return pd.Series(dict(n=len(x), days=nd, mean=mu, t_day=mu/se if se > 0 else np.nan, share_up=(x["r"] > 0).mean()))
    dd = d.dropna(subset=["prevz"]).copy()
    dd["q"] = pd.qcut(dd["prevz"], 5, labels=["q1low", "q2", "q3", "q4", "q5high"])
    out["next day by prev-day z quintile x trend"] = dd.groupby(["trend", "q"]).apply(clt)
    out["next day by prev-day z quintile x falling agit"] = dd[dd.trend == "falling"].groupby(["agit", "q"]).apply(clt)
    f1 = dd[(dd.trend == "falling") & (dd.q == "q1low")]
    out["falling q1low by coin"] = f1.groupby("coin").apply(clt)
    out["falling q1low by year"] = f1.groupby("yr").apply(clt)
    out["falling q1low by window"] = f1.groupby("w").apply(clt)
    # graded: falling, prevz < 0, slope
    x = dd[(dd.trend == "falling") & (dd.prevz < 0)]
    sl = np.polyfit(x["prevz"], x["ex"], 1)
    out["falling down-days slope of next ex on prevz"] = float(sl[0])
    x["dz"] = pd.qcut(x["prevz"], 5)
    out["falling down-days by depth"] = x.groupby("dz").apply(clt)
    # close position of the fall day
    y = dd[(dd.trend == "falling") & (dd.q == "q1low")].copy()
    y["cp"] = pd.cut(y["clpos"], [-0.01, 0.2, 0.5, 1.01])
    out["falling sharp-fall day by close position"] = y.groupby("cp").apply(clt)
    g = pd.DataFrame(grid3).dropna(subset=["p3z"])
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
    g["q"] = pd.qcut(g["p3z"], 5, labels=["q1low", "q2", "q3", "q4", "q5high"])
    out["3-day grid: next 3d by past 3d z x trend"] = g.groupby(["trend", "q"]).apply(clt)
    return out
