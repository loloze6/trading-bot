def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    daily = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rr = (h - l) / c
            short = rr.rolling(10).mean()
            longm = rr.rolling(90, min_periods=30).mean()
            wid = short / longm - 1
            rec = b.get("debug_info.components.range_widening.last_history_value")
            if rec is not None:
                wid = rec.astype(float).where(rec.notna(), wid)
            fwd = c.shift(-H) / c - 1
            past10 = c / c.shift(10) - 1
            past1 = c / c.shift(1) - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            reg = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            for i in range(0, len(b), H):
                if i + H < len(b):
                    rows.append(dict(coin=coin, w=w, reg=reg[i], fwd=fwd[i], wid=wid[i],
                                     past10=past10[i], past1=past1[i], rr=rr[i],
                                     rrz=rr[i] / longm[i] if longm[i] == longm[i] else np.nan,
                                     wd=pd.Timestamp(b["timestamp"][i]).dayofweek))
            nxt = c.shift(-1) / c - 1
            for i in range(len(b) - 1):
                daily.append(dict(coin=coin, reg=reg[i], nxt=nxt[i], p1=past1[i], rrz=rr[i] / longm[i] if longm[i] == longm[i] else np.nan,
                                  wd=pd.Timestamp(b["timestamp"][i]).dayofweek, pos=pos[i], gain=pos[i] * nxt[i],
                                  clpos=(c[i] - l[i]) / (h[i] - l[i]) if h[i] > l[i] else np.nan))
    g = pd.DataFrame(rows).dropna(subset=["fwd"])
    g["drift"] = g.groupby("coin")["fwd"].transform("mean")
    g["ex"] = g["fwd"] - g["drift"]
    d = pd.DataFrame(daily).dropna(subset=["nxt"])
    d["drift"] = d.groupby("coin")["nxt"].transform("mean")
    d["ex"] = d["nxt"] - d["drift"]
    out = {}
    def summ(df, by, col="ex"):
        r = df.groupby(by)[col].agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        return r.round(4)
    out["grid ex10 by regime"] = summ(g, "reg")
    gw = g.dropna(subset=["wid"]).copy()
    gw["widq"] = gw.groupby("reg")["wid"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False) if len(s) >= 6 else np.nan)
    out["ex10 by regime x widening tercile"] = summ(gw.dropna(subset=["widq"]), ["reg", "widq"])
    cor = []
    for r_, s in gw.groupby("reg"):
        if len(s) > 10:
            rho, p = stats.spearmanr(s["wid"], s["ex"]); cor.append(dict(reg=r_, n=len(s), rho=rho, p=p))
    out["spearman widening vs ex10"] = pd.DataFrame(cor).round(4)
    gp = g.dropna(subset=["past10"]).copy()
    gp["pq"] = pd.qcut(gp["past10"].rank(method="first"), 5, labels=False)
    out["ex10 by past10 quintile"] = summ(gp, "pq")
    cc = gp[gp.reg == "choppy_calm"].copy()
    if len(cc) > 15:
        cc["pq"] = pd.qcut(cc["past10"].rank(method="first"), 3, labels=False)
        out["choppy calm ex10 by past10 tercile"] = summ(cc, "pq")
    out["daily ex by weekday"] = summ(d, "wd")
    dd = d.dropna(subset=["p1"]).copy()
    dd["q"] = pd.qcut(dd["p1"].rank(method="first"), 5, labels=False)
    out["daily ex by prior-day return quintile"] = summ(dd, "q")
    dz = d.dropna(subset=["rrz"]).copy()
    dz["q"] = pd.qcut(dz["rrz"].rank(method="first"), 5, labels=False)
    out["daily ex by today's range vs 90d quintile"] = summ(dz, "q")
    dc = d.dropna(subset=["clpos"]).copy()
    dc["q"] = pd.qcut(dc["clpos"].rank(method="first"), 5, labels=False)
    out["daily ex by close position in day range"] = summ(dc, "q")
    act = d[d.pos != 0]
    out["book gain by regime when held"] = summ(act, "reg", "gain")
    return out
